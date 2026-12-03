#!/bin/bash
# Secondo strato di sicurezza per i file di Tino (3/12, ok di Gianluca).
# Da lanciare una volta, come root:  sudo bash ~/agente/centralino/installa_tinofs.sh
# Rilanciarlo non fa danni: ogni passo controlla se è già fatto.
# Per reinstallare solo il programma di supporto dopo una modifica: stesso comando.
#
# Cosa fa:
#  1. crea l'utente di sistema tinofs (senza login, senza shell, senza home);
#  2. rende vita/ visibile in /srv/tino-vita (bind mount, anche in /etc/fstab);
#  3. dà a tinofs e a gianluca lettura e scrittura su vita/ con le ACL (anche sui file che verranno creati),
#     e toglie ogni permesso agli altri utenti (vita/ resta di gianluca);
#  4. installa centralino/tino_file.py come /usr/local/bin/tino-file (di root, non modificabile da gianluca);
#  5. permette a gianluca di lanciare quel solo comando come tinofs, senza password (/etc/sudoers.d/tino-file);
#  6. verifica che tinofs legga vita/ e NON legga niente nella home di gianluca.
set -euo pipefail

UTENTE=gianluca
VITA=/home/$UTENTE/agente/vita
SORGENTE=/home/$UTENTE/agente/centralino/tino_file.py
PUNTO=/srv/tino-vita
AIUTO=/usr/local/bin/tino-file
SUDOERS=/etc/sudoers.d/tino-file

[ "$(id -u)" = 0 ] || { echo "Va lanciato con sudo."; exit 1; }
[ -d "$VITA" ] && [ -f "$SORGENTE" ] || { echo "Non trovo $VITA o $SORGENTE."; exit 1; }
command -v setfacl >/dev/null || { echo "Manca setfacl (pacchetto acl)."; exit 1; }

echo "1. Utente tinofs"
if id tinofs >/dev/null 2>&1; then
  echo "   esiste già"
else
  useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin \
          --comment "File di Tino (solo vita/)" tinofs
  echo "   creato"
fi

echo "2. Bind mount $VITA -> $PUNTO"
mkdir -p "$PUNTO"
# Solo se non è montato: da montato chown e chmod cadrebbero su vita/ (successo al secondo lancio del 3/12,
# vita/ era diventata di root). Se il mount manca, tinofs non può scrivere qui.
if ! mountpoint -q "$PUNTO"; then chown root:root "$PUNTO"; chmod 755 "$PUNTO"; fi
RIGA="$VITA $PUNTO none bind,nofail 0 0"
if grep -qsF "$PUNTO" /etc/fstab; then
  echo "   già in /etc/fstab"
else
  cp /etc/fstab /etc/fstab.prima-di-tinofs
  echo "$RIGA" >> /etc/fstab
  systemctl daemon-reload
  echo "   aggiunto a /etc/fstab (copia: /etc/fstab.prima-di-tinofs)"
fi
mountpoint -q "$PUNTO" || mount "$PUNTO"
mountpoint -q "$PUNTO" || { echo "   mount non riuscito"; exit 1; }
echo "   montato"

echo "3. Proprietario, permessi e ACL su vita/"
chown "$UTENTE:$UTENTE" "$VITA"
# Niente a "other" (segnalazione del supervisore, 3/12): la home a 750 proteggeva privato/, ma il bind mount
# in /srv/tino-vita la scavalca. tinofs e gianluca hanno la loro voce ACL, quindi a loro non cambia niente.
chmod -R o-rwx "$VITA"
setfacl -R -m "u:tinofs:rwX,u:$UTENTE:rwX" "$VITA"
find "$VITA" -type d -exec setfacl -d -m "u:tinofs:rwX,u:$UTENTE:rwX,g::rwX,o::---" {} +
echo "   fatte ($(find "$VITA" | wc -l) voci)"

echo "4. Programma di supporto $AIUTO"
install -o root -g root -m 755 "$SORGENTE" "$AIUTO"
echo "   installato (sha256 $(sha256sum "$AIUTO" | cut -c1-16))"

echo "5. Regola sudo"
TMP=$(mktemp)
echo "$UTENTE ALL=(tinofs) NOPASSWD: $AIUTO" > "$TMP"
if visudo -c -f "$TMP" >/dev/null 2>&1; then
  install -o root -g root -m 440 "$TMP" "$SUDOERS"
  echo "   $SUDOERS scritto"
else
  echo "   visudo rifiuta la regola: niente scritto"; rm -f "$TMP"; exit 1
fi
rm -f "$TMP"

echo "6. Verifiche"
ESITO=0
prova() {  # prova <atteso: si|no> <descrizione> <comando...>
  local atteso=$1 desc=$2; shift 2
  if sudo -n -u tinofs "$@" >/dev/null 2>&1; then r=si; else r=no; fi
  if [ "$r" = "$atteso" ]; then echo "   ok    $desc"; else echo "   ERRORE $desc (atteso $atteso, ottenuto $r)"; ESITO=1; fi
}
prova si "tinofs legge vita/diario.md"                  "$AIUTO" read diario.md
prova si "tinofs elenca vita/"                          "$AIUTO" list .
prova no "tino-file rifiuta ../centralino/config.json"  "$AIUTO" read ../centralino/config.json
prova no "tino-file rifiuta un percorso assoluto fuori" "$AIUTO" read /../../etc/shadow
prova no "tinofs non entra nella home"                  /usr/bin/ls /home/$UTENTE
prova no "tinofs non legge config.json"                 /usr/bin/cat /home/$UTENTE/agente/centralino/config.json
prova no "tinofs non legge ~/.config/tino"              /usr/bin/ls /home/$UTENTE/.config/tino
prova no "tinofs non legge ~/.ssh"                      /usr/bin/ls /home/$UTENTE/.ssh
prova no "tinofs non legge ~/.claude"                   /usr/bin/ls /home/$UTENTE/.claude
prova no "tinofs non legge /etc/shadow"                 /usr/bin/cat /etc/shadow
# Chi non è tinofs né gianluca non deve vedere niente, né dal mount né dalla home.
for f in "$PUNTO/privato/telegram.jsonl" "$PUNTO/diario.md" "$VITA/privato/telegram.jsonl"; do
  if sudo -n -u nobody /usr/bin/cat "$f" >/dev/null 2>&1; then echo "   ERRORE nobody legge $f"; ESITO=1
  else echo "   ok    nobody non legge $f"; fi
done
if sudo -n -u nobody /usr/bin/ls "$PUNTO" >/dev/null 2>&1; then echo "   ERRORE nobody elenca $PUNTO"; ESITO=1
else echo "   ok    nobody non elenca $PUNTO"; fi
LEGGIBILI=$(find "$VITA" -perm -o=r | wc -l)
[ "$LEGGIBILI" = 0 ] && echo "   ok    nessun file di vita/ leggibile da other" || { echo "   ERRORE $LEGGIBILI file leggibili da other"; ESITO=1; }
[ "$(stat -c %U "$VITA")" = "$UTENTE" ] && echo "   ok    vita/ è di $UTENTE" || { echo "   ERRORE vita/ non è di $UTENTE"; ESITO=1; }
[ $ESITO = 0 ] && echo "Fatto: tutte le verifiche passate." || echo "ATTENZIONE: qualche verifica non è passata."
exit $ESITO
