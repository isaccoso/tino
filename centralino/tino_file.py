#!/usr/bin/python3 -I
"""tino-file: le operazioni sui file chieste da Tino, eseguite dall'utente di sistema `tinofs`.

Secondo strato di sicurezza (3/12, ok di Gianluca). Il primo è percorso_sicuro() in tino.py; questo programma
gira come `tinofs`, che del disco vede soltanto /srv/tino-vita (bind mount di ~/agente/vita): anche se un
controllo sui percorsi sbagliasse, il sistema operativo non gli lascia aprire niente fuori da lì.

Installato da root in /usr/local/bin/tino-file (centralino/installa_tinofs.sh): la copia nel repository non
viene eseguita. Il centralino lo chiama con `sudo -n -u tinofs /usr/local/bin/tino-file <operazione> ...`.

Operazioni (percorsi relativi a vita/):
  stat REL                  -> JSON {"tipo": "file"|"cartella"|"altro"|null, "byte": n}
  list REL                  -> JSON [{"nome", "cartella", "byte"}]
  read REL                  -> contenuto su stdout
  write REL                 -> scrive stdin nel file (crea le cartelle mancanti)
  append REL                -> aggiunge stdin in fondo al file
  delete REL                -> cancella un file (mai cartelle)
  svg2png REL LARGHEZZA [DEST_REL] -> PNG su stdout, o nel file DEST_REL
Esito: 0 riuscito; 2 errore, con il motivo su stderr.
"""
import json
import os
import stat
import subprocess
import sys

RADICE = "/srv/tino-vita"
MAX_INGRESSO = 25_000_000      # sopra MAX_BYTE_PRODOTTO (20 MB) di tino.py


class Errore(Exception):
    pass


def montata() -> bool:
    """RADICE è un punto di mount? os.path.ismount non basta: un bind mount sullo stesso disco ha lo stesso
    st_dev della cartella sopra e risulta "non montato" (errore del 3/12). Si guarda /proc/self/mountinfo."""
    try:
        with open("/proc/self/mountinfo") as f:
            return any(riga.split()[4] == RADICE for riga in f)
    except OSError:
        return False


def reale(rel: str) -> str:
    """Percorso reale dentro RADICE, collegamenti simbolici risolti; fuori da lì: errore."""
    if "\x00" in rel:
        raise Errore("Percorso non valido.")
    rel = (rel or ".").strip().lstrip("/")
    p = os.path.realpath(os.path.join(RADICE, rel))
    if p != RADICE and not p.startswith(RADICE + "/"):
        raise Errore("Percorso fuori da vita/: non consentito.")
    return p


def apri_scrittura(rel: str, aggiunta: bool) -> int:
    p = reale(rel)
    if p == RADICE:
        raise Errore("Serve il percorso di un file.")
    cartella = os.path.dirname(p)
    os.makedirs(cartella, exist_ok=True)
    if reale(os.path.relpath(cartella, RADICE)) != cartella:
        raise Errore("Cartella non valida.")
    flag = os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW | (os.O_APPEND if aggiunta else os.O_TRUNC)
    fd = os.open(p, flag, 0o664)
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise Errore("Non è un file normale.")
    return fd


def leggi_ingresso() -> bytes:
    dati = sys.stdin.buffer.read(MAX_INGRESSO + 1)
    if len(dati) > MAX_INGRESSO:
        raise Errore("Contenuto troppo grande.")
    return dati


def scrivi_tutto(fd: int, dati: bytes) -> None:
    try:
        vista = memoryview(dati)
        while vista:
            n = os.write(fd, vista)
            vista = vista[n:]
    finally:
        os.close(fd)


def main(args: list[str]) -> int:
    os.umask(0o002)   # con le ACL predefinite di vita/, il file resta leggibile e scrivibile anche da gianluca
    if not montata():   # senza il mount la cartella è vuota: niente letture o scritture a vuoto
        raise Errore("vita/ non è montata in /srv/tino-vita: avvisa l'architetto.")
    if not args:
        raise Errore("Manca l'operazione.")
    op, resto = args[0], args[1:]
    if op == "stat" and len(resto) == 1:
        try:
            s = os.stat(reale(resto[0]))
        except FileNotFoundError:
            print(json.dumps({"tipo": None, "byte": 0}))
            return 0
        tipo = "file" if stat.S_ISREG(s.st_mode) else "cartella" if stat.S_ISDIR(s.st_mode) else "altro"
        print(json.dumps({"tipo": tipo, "byte": s.st_size}))
        return 0
    if op == "list" and len(resto) == 1:
        p = reale(resto[0])
        voci = []
        with os.scandir(p) as it:
            for x in it:
                cartella = x.is_dir(follow_symlinks=False)
                voci.append({"nome": x.name, "cartella": cartella,
                             "byte": 0 if cartella else x.stat(follow_symlinks=False).st_size})
        print(json.dumps(sorted(voci, key=lambda v: v["nome"]), ensure_ascii=False))
        return 0
    if op == "read" and len(resto) == 1:
        fd = os.open(reale(resto[0]), os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(fd, "rb") as f:
            if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):
                raise Errore("Non è un file normale.")
            while blocco := f.read(1 << 20):
                sys.stdout.buffer.write(blocco)
        return 0
    if op in ("write", "append") and len(resto) == 1:
        dati = leggi_ingresso()
        scrivi_tutto(apri_scrittura(resto[0], aggiunta=(op == "append")), dati)
        return 0
    if op == "delete" and len(resto) == 1:
        p = reale(resto[0])
        s = os.lstat(p)
        if not stat.S_ISREG(s.st_mode):
            raise Errore("Non è un file (le cartelle non si cancellano).")
        os.unlink(p)
        return 0
    if op == "svg2png" and len(resto) in (2, 3):
        sorgente = reale(resto[0])
        if not sorgente.lower().endswith(".svg") or not os.path.isfile(sorgente):
            raise Errore("Serve un file .svg esistente.")
        larghezza = int(resto[1])
        if not 64 <= larghezza <= 2048:
            raise Errore("Larghezza fuori dai limiti.")
        r = subprocess.run(["/usr/bin/rsvg-convert", "-w", str(larghezza), "-a", sorgente],
                           capture_output=True, timeout=30, cwd=os.path.dirname(sorgente))
        if r.returncode or not r.stdout:
            raise Errore("Conversione non riuscita: " + (r.stderr.decode(errors="replace").strip()[-300:]
                                                       or "errore sconosciuto"))
        if len(resto) == 3:
            scrivi_tutto(apri_scrittura(resto[2], aggiunta=False), r.stdout)
        else:
            sys.stdout.buffer.write(r.stdout)
        return 0
    raise Errore("Operazione non valida.")


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Errore as e:
        print(str(e), file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"{type(e).__name__}: {e.strerror or e}", file=sys.stderr)
        sys.exit(2)
