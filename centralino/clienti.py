#!/usr/bin/env python3
"""I file dei clienti del servizio di Tino (28/12, ok di Gianluca).

Stanno in vita/privato/segreti/clienti/NOME/: fuori da git, fuori dalle copie notturne (backup.py li esclude; la copia
di tutta la casa salta ogni cartella che si chiama «segreti»: non cambiare quel nome) e fuori dalle trascrizioni
(tino.py, Risveglio.cliente). Il centralino li cancella GIORNI giorni dopo la consegna.

L'architetto non deve aprire questi file: le sue conversazioni si copiano e non scadono. Sposta le cartelle così:
  python3 centralino/clienti.py porta NOME      ~/condivisa/clienti/NOME/ -> cartella riservata (toglie l'originale)
  python3 centralino/clienti.py rapporto NOME   copia rapporto* in ~/condivisa/clienti/NOME/, per Gianluca
  python3 centralino/clienti.py consegnato NOME segna oggi come giorno della consegna: partono i 30 giorni
  python3 centralino/clienti.py elenco          nomi delle cartelle, numero di file e scadenze, mai i contenuti
"""
from __future__ import annotations

import datetime as dt
import re
import shutil
import sys
from pathlib import Path

CLIENTI = Path(__file__).resolve().parent.parent / "vita" / "privato" / "segreti" / "clienti"
SCAMBIO = Path.home() / "condivisa" / "clienti"
SEGNO = "CONSEGNATO.txt"      # dentro la cartella del cliente: la data della consegna, e basta
GIORNI = 30                   # è la promessa scritta nella pagina del servizio: si cambia insieme a quella
RX_NOME = re.compile(r"[a-z0-9][a-z0-9-]{0,40}")


def controlla_nome(nome: str) -> str:
    if not RX_NOME.fullmatch(nome):
        raise ValueError("il nome della cartella può avere solo lettere minuscole, numeri e trattini")
    return nome


def consegna(cartella: Path) -> dt.date | None:
    try:
        return dt.date.fromisoformat((cartella / SEGNO).read_text().strip())
    except (FileNotFoundError, ValueError):
        return None


def cartelle(radice: Path) -> list[Path]:
    return sorted(c for c in radice.iterdir() if c.is_dir() and not c.is_symlink()) if radice.is_dir() else []


def porta(nome: str) -> str:
    da, a = SCAMBIO / controlla_nome(nome), CLIENTI / nome
    file = sorted(f for f in da.rglob("*") if f.is_file() and not f.is_symlink()) if da.is_dir() else []
    if not file:
        raise ValueError(f"in {da} non c'è niente")
    # Si copia il contenuto, senza i permessi d'origine: così valgono quelli della cartella e Tino riesce a leggere.
    for f in file:
        dest = a / f.relative_to(da)
        if dest.exists():
            raise ValueError(f"{dest.name} c'è già nella cartella riservata: non lo sovrascrivo")
    for f in file:
        dest = a / f.relative_to(da)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, dest)
        if dest.read_bytes() != f.read_bytes():
            raise ValueError(f"{f.name}: la copia non è uguale, l'originale resta dov'è")
    shutil.rmtree(da)
    return f"{len(file)} file nella cartella riservata di {nome}; tolti da condivisa."


def rapporto(nome: str) -> str:
    file = sorted(f for f in (CLIENTI / controlla_nome(nome)).glob("rapporto*") if f.is_file())
    if not file:
        raise ValueError("nessun file che comincia con «rapporto»")
    (SCAMBIO / nome).mkdir(parents=True, exist_ok=True)
    for f in file:
        shutil.copyfile(f, SCAMBIO / nome / f.name)
    return f"In {SCAMBIO / nome}: " + ", ".join(f.name for f in file)


def consegnato(nome: str, oggi: dt.date) -> str:
    c = CLIENTI / controlla_nome(nome)
    if not c.is_dir():
        raise ValueError(f"non c'è nessuna cartella {nome}")
    (c / SEGNO).write_text(oggi.isoformat() + "\n")
    return f"Consegna di {nome} segnata il {oggi:%d/%m/%Y}: i file si cancellano il {oggi + dt.timedelta(days=GIORNI):%d/%m/%Y}."


def cancella_scaduti(oggi: dt.date) -> list[str]:
    """Cancella le cartelle consegnate da GIORNI giorni, qui e in condivisa. Restituisce i nomi. Un errore si propaga:
    chi chiama deve dirlo a Gianluca, perché al cliente la cancellazione è stata promessa."""
    fatti = []
    for c in cartelle(CLIENTI):
        quando = consegna(c)
        if quando and oggi >= quando + dt.timedelta(days=GIORNI):
            if RX_NOME.fullmatch(c.name) and (SCAMBIO / c.name).is_dir():
                shutil.rmtree(SCAMBIO / c.name)
            shutil.rmtree(c)      # per ultima: se condivisa fallisce, il segno resta e si riprova
            fatti.append(c.name)
    return fatti


def dimenticati(oggi: dt.date) -> list[str]:
    """Cartelle senza consegna segnata, ferme da oltre GIORNI giorni: nessuno le cancellerebbe mai."""
    return [c.name for c in cartelle(CLIENTI) if not consegna(c)
            and (oggi - dt.date.fromtimestamp(c.stat().st_mtime)).days > GIORNI]


def elenco() -> str:
    righe = []
    for c in cartelle(CLIENTI):
        quando = consegna(c)
        n = sum(f.is_file() for f in c.rglob("*"))
        righe.append(f"{c.name}: {n} file, " + (f"si cancella il {quando + dt.timedelta(days=GIORNI):%d/%m/%Y}" if quando
                                                else "consegna non segnata"))
    return "\n".join(righe) or "Nessun cliente."


def main(a: list[str]) -> int:
    try:
        if a == ["elenco"]:
            print(elenco())
        elif len(a) == 2 and a[0] == "porta":
            print(porta(a[1]))
        elif len(a) == 2 and a[0] == "rapporto":
            print(rapporto(a[1]))
        elif len(a) == 2 and a[0] == "consegnato":
            print(consegnato(a[1], dt.date.today()))
        else:
            print(__doc__)
            return 2
    except (ValueError, OSError) as e:
        print(f"Non fatto: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
