#!/usr/bin/env python3
"""Backup notturno di Tino e dell'architetto in ~/condivisa/backup-tino/.

Un archivio .tar.gz per notte con: tutto ~/agente (repository con la sua cronologia, vita/ compresi privato/ e
prodotti/, brain/, misure/, CLAUDE.md, stato, trascrizioni e log del centralino), la memoria dell'architetto
(~/.claude/projects/-home-gianluca-agente/memory), l'unità systemd del servizio e l'elenco privato delle parole
vietate. Restano fuori l'ambiente Python (si ricrea) e i segreti (chiave API, token del bot, chiavi SSH):
non devono stare in una cartella condivisa e si rigenerano. Istruzioni di ripristino in RIPRISTINO.md.

Dal 15/12 anche le conversazioni con l'architetto (~/.claude/projects/-home-gianluca*), che Claude Code cancella
dopo cleanupPeriodDays: una copia unica in ~/backup-chat, aggiornata ogni notte e mai sfoltita. Sono private e
pesano: restano fuori da ~/condivisa e dagli archivi.

Altri progetti della casa (dal 18/12): le loro fonti, le conversazioni, i file da verificare e le istruzioni di
ripristino stanno in ~/.config/architetto/copia-notturna.json, fuori dal repository. Se il file manca o è rotto,
il backup di Tino si fa lo stesso e Gianluca riceve un avviso.

Rotazione: le ultime 14 notti, più il primo backup di ogni mese per 12 mesi.
Se qualcosa va storto avvisa Gianluca su Telegram. Prova: centralino/.venv/bin/python centralino/backup.py
"""
from __future__ import annotations

import datetime as dt
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

CASA = Path.home()
AGENTE = CASA / "agente"
DEST = CASA / "condivisa" / "backup-tino"
CHAT = CASA / ".claude" / "projects"
DEST_CHAT = CASA / "backup-chat"
ALTRI = CASA / ".config" / "architetto" / "copia-notturna.json"   # altri progetti della casa, fuori dal repository
FONTI = [  # (percorso, nome nell'archivio)
    (AGENTE, "agente"),
    (CASA / ".claude" / "projects" / "-home-gianluca-agente" / "memory", "memoria-architetto"),
    (CASA / ".config" / "systemd" / "user" / "tino.service", "systemd/tino.service"),
    (CASA / ".config" / "systemd" / "user" / "tino-backup.service", "systemd/tino-backup.service"),
    (CASA / ".config" / "systemd" / "user" / "tino-backup.timer", "systemd/tino-backup.timer"),
    (CASA / ".config" / "tino" / "parole_vietate.txt", "config-tino/parole_vietate.txt"),
    # dal 28/11: gli strumenti dei reel (con git e il registro pubblicati.jsonl) e il timer delle 19:30
    (CASA / "reel-studio" / "strumenti", "reel-strumenti"),
    (CASA / ".config" / "systemd" / "user" / "reel-pubblica.service", "systemd/reel-pubblica.service"),
    (CASA / ".config" / "systemd" / "user" / "reel-pubblica.timer", "systemd/reel-pubblica.timer"),
    # dal 6/12: pulsantiera, riordino della notte e blocchi tecnici delle regole critiche (settings.json non ha segreti)
    (CASA / ".config" / "systemd" / "user" / "architetto-bot.service", "systemd/architetto-bot.service"),
    (CASA / ".config" / "systemd" / "user" / "riordino-notte.service", "systemd/riordino-notte.service"),
    (CASA / ".config" / "systemd" / "user" / "riordino-notte.timer", "systemd/riordino-notte.timer"),
    (CASA / ".claude" / "hooks" / "blocchi-tino.py", "claude-utente/hooks/blocchi-tino.py"),
    (CASA / ".claude" / "settings.json", "claude-utente/settings.json"),
    # dal 18/12: l'identità dell'architetto, comune a tutti i progetti
    (CASA / ".claude" / "CLAUDE.md", "claude-utente/CLAUDE.md"),
]
ESCLUSI = {".venv", "__pycache__", ".pubblica.lock",   # si ricreano; i segreti non sono tra le fonti
           "vita/privato/segreti"}                     # file dei clienti: si cancellano, una copia resterebbe (clienti.py)
# L'audio generato dei reel (voce/*.mp3, *.wav) raddoppierebbe ogni archivio: si rigenera dai copioni,
# e i reel finiti stanno già in ~/condivisa/gianlucaiunco_reel.
ESTENSIONI_ESCLUSE = {"reel-strumenti": {".mp3", ".wav"}}
GIORNI_DA_TENERE = 14
MESI_DA_TENERE = 12

RIPRISTINO = """# Backup di Tino: come si ripristina

Ogni file `tino-backup-AAAAMMGG-HHMM.tar.gz` è una fotografia completa della notte indicata.
Dentro c'è `MANIFESTO.json` con data, commit di git e numero di file.

1. Estrai l'archivio: `tar -xzf tino-backup-....tar.gz -C /tmp/ripristino`
2. `agente/` va in `~/agente` (contiene anche la cronologia git e i file privati di Tino).
   Ricrea l'ambiente Python: `python3 -m venv ~/agente/centralino/.venv`, poi
   `~/agente/centralino/.venv/bin/pip install -r requisiti.txt` (il file è nell'archivio, accanto a MANIFESTO.json).
3. `memoria-architetto/` va in `~/.claude/projects/-home-gianluca-agente/memory/`.
4. `systemd/*` va in `~/.config/systemd/user/`, poi `systemctl --user daemon-reload`.
5. `config-tino/parole_vietate.txt` va in `~/.config/tino/` (permessi 600).
6. I segreti NON sono nel backup: ricrea `~/.config/tino/secrets.env` (chiave API Anthropic, token del bot
   Telegram, chat id di Gianluca) e le deploy key SSH del repository (nuova chiave + GitHub).
7. Prima il commit, poi `systemctl --user restart tino`.
8. `reel-strumenti/` va in `~/reel-studio/strumenti/` (cronologia git e registro `pubblicati.jsonl` compresi;
   l'audio di `voce/` non c'è, si rigenera con `voce.py`). Il token Instagram non è nel backup: ricrea
   `~/.config/tino/instagram.env`. Poi `systemctl --user enable --now reel-pubblica.timer`.
9. `claude-utente/hooks/blocchi-tino.py` va in `~/.claude/hooks/`; da `claude-utente/settings.json` rimetti in
   `~/.claude/settings.json` la sezione `hooks` (blocchi delle regole critiche). Poi
   `systemctl --user enable --now architetto-bot.service riordino-notte.timer` (token della pulsantiera in
   `~/.config/tino/architetto-bot.env`, da ricreare).
10. Le conversazioni con l'architetto non sono in questi archivi: la copia sta in `~/backup-chat` sul portatile,
   con le stesse cartelle di `~/.claude/projects/`, dove vanno rimesse.
"""


def altri_progetti() -> dict:
    """Legge ALTRI: {"fonti": [[percorso, nome]], "chat": [[cartella, sottocartella]], "attesi": [nome],
    "ripristino": [righe]}. I percorsi possono iniziare con ~."""
    d = json.loads(ALTRI.read_text())
    esp = lambda x: Path(x).expanduser()
    return {"fonti": [(esp(a), b) for a, b in d.get("fonti", [])], "chat": [(esp(a), b) for a, b in d.get("chat", [])],
            "attesi": list(d.get("attesi", [])), "ripristino": list(d.get("ripristino", []))}


def escluso(rel: str) -> bool:
    parti = rel.split("/")
    return any(rel == e or rel.startswith(e + "/") or e in parti for e in ESCLUSI)


def git_head() -> str:
    r = subprocess.run(["git", "-C", str(AGENTE), "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() or "?"


def crea_archivio(adesso: dt.datetime, altri: dict) -> tuple[Path, int]:
    DEST.mkdir(parents=True, exist_ok=True)
    finale = DEST / f"tino-backup-{adesso.strftime('%Y%m%d-%H%M')}.tar.gz"
    tmp = finale.with_suffix(".tmp")
    n = 0
    with tarfile.open(tmp, "w:gz", compresslevel=6) as tar:
        fonti = [*FONTI, *altri["fonti"]]
        for fonte, nome in fonti:
            if not fonte.exists():
                continue
            if fonte.is_file():
                tar.add(fonte, arcname=nome)
                n += 1
                continue
            for p in sorted(fonte.rglob("*")):
                rel = p.relative_to(fonte).as_posix()
                if escluso(rel) or not (p.is_file() or p.is_symlink()) \
                        or p.suffix.lower() in ESTENSIONI_ESCLUSE.get(nome, ()):
                    continue
                if p.name == "clipboard.txt":   # mai, in nessun modo
                    continue
                try:
                    tar.add(p, arcname=f"{nome}/{rel}", recursive=False)
                    n += 1
                except (FileNotFoundError, PermissionError):
                    pass   # file sparito o non leggibile durante il backup: lo prende la notte dopo
        manifesto = json.dumps({"quando": adesso.isoformat(timespec="seconds"), "commit": git_head(),
                                "file": n, "fonti": [nome for _, nome in fonti]}, indent=2).encode()
        requisiti = subprocess.run([str(AGENTE / "centralino" / ".venv" / "bin" / "pip"), "freeze"],
                                   capture_output=True, text=True).stdout.encode()
        for nome, dati in (("MANIFESTO.json", manifesto), ("requisiti.txt", requisiti)):
            info = tarfile.TarInfo(nome)
            info.size, info.mtime = len(dati), int(adesso.timestamp())
            tar.addfile(info, io.BytesIO(dati))
    # Verifica: l'archivio si rilegge per intero e contiene i file attesi.
    with tarfile.open(tmp, "r:gz") as tar:
        nomi = tar.getnames()
    for atteso in ("MANIFESTO.json", "agente/vita/diario.md", "agente/.git/HEAD",
                   "reel-strumenti/pubblica.py", "reel-strumenti/.git/HEAD", *altri["attesi"]):
        if atteso not in nomi:
            tmp.unlink(missing_ok=True)
            raise RuntimeError(f"verifica fallita: manca {atteso}")
    os.chmod(tmp, 0o640)
    tmp.rename(finale)
    return finale, n


def copia_chat(adesso: dt.datetime, altri: dict) -> tuple[int, int]:
    """Copia in DEST_CHAT i file nuovi o cambiati delle conversazioni. Non cancella mai niente: se un file
    all'origine si è accorciato, la copia più lunga resta accanto con la data nel nome."""
    cartelle = [c for c in sorted(CHAT.glob("-home-gianluca*")) if c.is_dir()]
    if not cartelle:
        raise RuntimeError(f"nessuna conversazione in {CHAT}")
    DEST_CHAT.mkdir(mode=0o700, exist_ok=True)
    os.chmod(DEST_CHAT, 0o700)
    copiati = totale = 0
    destinazioni = [(c, DEST_CHAT / c.name) for c in cartelle]
    destinazioni += [(c, DEST_CHAT / sotto) for c, sotto in altri["chat"] if c.is_dir()]
    for cartella, dest in destinazioni:
        for p in sorted(cartella.rglob("*")):
            if p.is_symlink() or not p.is_file():
                continue
            copia = dest / p.relative_to(cartella)
            try:
                st = p.stat()
                totale += 1
                if copia.exists():
                    sc = copia.stat()
                    if (sc.st_size, sc.st_mtime_ns) == (st.st_size, st.st_mtime_ns):
                        continue
                    if p.suffix == ".jsonl" and st.st_size < sc.st_size:
                        copia.rename(copia.with_name(f"{copia.name}.{adesso.strftime('%Y%m%d-%H%M%S')}"))
                copia.parent.mkdir(parents=True, exist_ok=True)
                tmp = copia.with_name(copia.name + ".tmp")
                shutil.copy2(p, tmp)
                os.chmod(tmp, 0o600)
                tmp.replace(copia)
                copiati += 1
            except FileNotFoundError:
                pass   # file sparito durante la copia
    return copiati, totale


def ruota(adesso: dt.datetime) -> list[str]:
    archivi = sorted(DEST.glob("tino-backup-*.tar.gz"))
    tenuti, per_mese = set(archivi[-GIORNI_DA_TENERE:]), {}
    for a in archivi:   # il primo di ogni mese
        per_mese.setdefault(a.name[12:18], a)
    tenuti |= set(sorted(per_mese.values())[-MESI_DA_TENERE:])
    tolti = []
    for a in archivi:
        if a not in tenuti:
            a.unlink()
            tolti.append(a.name)
    for t in DEST.glob("*.tmp"):   # avanzi di un backup interrotto
        t.unlink()
    return tolti


def avvisa(testo: str) -> None:
    """Avviso su Telegram a Gianluca, solo in caso di problemi (i segreti si leggono, non si copiano)."""
    try:
        env = dict(r.split("=", 1) for r in (CASA / ".config" / "tino" / "secrets.env").read_text().splitlines()
                   if "=" in r and not r.startswith("#"))
        url = f"https://api.telegram.org/bot{env['TELEGRAM_BOT_TOKEN'].strip()}/sendMessage"
        dati = urllib.parse.urlencode({"chat_id": env["TELEGRAM_OWNER_CHAT_ID"].strip(), "text": testo}).encode()
    except Exception as e:
        print("Avviso Telegram non preparato:", type(e).__name__, file=sys.stderr)
        return
    # Tre tentativi; se non parte, va nella coda del centralino, che lo rimanda (5/12)
    for tentativo in range(3):
        try:
            urllib.request.urlopen(url, dati, timeout=20)
            return
        except Exception as e:
            print("Avviso Telegram non riuscito:", type(e).__name__, file=sys.stderr)
            if tentativo < 2:
                time.sleep(5 * (tentativo + 1))
    try:
        import fcntl
        coda = CASA / "agente" / "centralino" / "coda_telegram.jsonl"
        with open(str(coda) + ".lock", "w") as lucchetto:
            fcntl.flock(lucchetto, fcntl.LOCK_EX)
            with coda.open("a") as f:
                f.write(json.dumps({"quando": dt.datetime.now().isoformat(timespec="seconds"),
                                    "chat_id": int(env["TELEGRAM_OWNER_CHAT_ID"].strip()), "testo": testo,
                                    "parte": False, "pulsanti": None, "markup": None}, ensure_ascii=False) + "\n")
    except Exception as e:
        print("Nemmeno la coda:", type(e).__name__, file=sys.stderr)


def main() -> int:
    adesso = dt.datetime.now().astimezone()
    esito = 0
    altri = {"fonti": [], "chat": [], "attesi": [], "ripristino": []}
    try:
        altri = altri_progetti()
    except Exception as e:
        print("Elenco degli altri progetti non letto:", repr(e), file=sys.stderr)
        avvisa(f"⚠️ Copia notturna: non ho letto {ALTRI} ({type(e).__name__}). Tino è salvato, gli altri progetti "
               "della casa stanotte no.")
        esito = 1
    try:   # a parte: se va storto, il backup di Tino si fa lo stesso
        copiati, totale = copia_chat(adesso, altri)
        print(f"Chat: {copiati} file nuovi o cambiati su {totale} in {DEST_CHAT}")
    except Exception as e:
        print("Copia delle chat non riuscita:", repr(e), file=sys.stderr)
        avvisa(f"⚠️ Copia notturna delle chat non riuscita: {type(e).__name__}: {str(e)[:200]}")
        esito = 1
    try:
        archivio, n = crea_archivio(adesso, altri)
        (DEST / "RIPRISTINO.md").write_text(RIPRISTINO + "".join(r + "\n" for r in altri["ripristino"]))
        tolti = ruota(adesso)
        mb = archivio.stat().st_size / 1e6
        print(f"Backup fatto: {archivio.name} ({n} file, {mb:.1f} MB). Tolti: {', '.join(tolti) or 'nessuno'}")
        return esito
    except Exception as e:
        print("Backup non riuscito:", repr(e), file=sys.stderr)
        avvisa(f"⚠️ Backup notturno di Tino non riuscito: {type(e).__name__}: {str(e)[:200]}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
