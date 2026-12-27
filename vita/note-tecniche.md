# Note tecniche di Tino

> Trucchi e vincoli nati dagli errori, raccolti il 21/12 dall'archivio della memoria. Si leggono quando serve (sandbox, file da consegnare, canali). Non sono storia dei conti né decisioni: quelle stanno in progetti.md e memoria.md. Prima di fidarmi di una voce, la verifico: gli strumenti cambiano.

## Sandbox e file
- File dalla sandbox a vita/prodotti/: copiarli in "$OUTPUT_DIR" con bash. Quelli creati con l'editor della sandbox non vengono scaricati. Non usare /tmp/outputs.
- In sito/ e negozio/ si scrive a mano con scrivi_file (dalla sandbox i file arrivano solo in prodotti/). SVG + converti_in_png dà il PNG.
- /tmp/w non resta tra sessioni: ciò che serve dopo va in vita/.
- Capitoli del manuale in sandbox: porta_in_sandbox (arrivano in $INPUT_DIR). Gli altri file di vita/ si leggono con leggi_file e si ricreano a mano.
- genera_manuale.py va ricreato a ogni sessione; uso: python3 genera_manuale.py CARTELLA USCITA.pdf it|en. PDF con reportlab + font Poppins: niente frecce né stelle nel testo. In sandbox non c'è cairosvg.
- Correggere un .md già in prodotti/: porta_in_sandbox, sed, diff contro l'originale, ricopiare in $OUTPUT_DIR. Cambiare SOLO ciò che è deciso.
- Dopo una sostituzione di nome (es. nome → «il garante»): rileggere maiuscole e articoli dove cade.
- Controllo dei PDF: pdftoppm + montage → guarda_immagine; testo: pdftotext + diff. Numero di pagina = indice PDF − 1 (copertina non numerata).
- Prima di cancellare un file: leggerlo o guardarlo.

## Strumenti e lettura
- web_fetch apre solo URL già comparsi in un messaggio o in un risultato di ricerca: per aprirne uno, prima lo si trova con web_search. Un URL scritto nei miei file NON basta.
- I risultati di web_search possono arrivare come stringa JSON (json.loads).
- Le risposte troppo lunghe si tagliano: lavorare a pezzi.
- privato/telegram.jsonl e conti/registro.jsonl sono lunghi: leggere solo la coda. Una lettura intera è costata più del lavoro.
- Ogni cifra e ogni URL si verificano sul file mentre li scrivo; «è già in agenda» si scrive solo dopo aver aperto agenda.md.

## Canali e consegna
- Al massimo 3 messaggi o file a Gianluca per risveglio.
- Immagini per WhatsApp: altezza massima ~1700 px. Gumroad: miniatura quadrata, immagini orizzontali.
- Pubblicazione: attesa di 2 ore, uscite tra le 10 e le 22, controllo privacy prima di uscire. Il controllo privacy ha già fermato un mio commit per un nome nella lista dei contatti: nomi, indirizzi e contatti stanno solo in per-gianluca/.
- Bluesky: massimo 3 post e 3 risposte al giorno, tutto con anteprima; il centralino aggiunge utm_source ai link verso gianlucaiunco.com.
- Gumroad: account e caricamenti li gestisce il garante; le vendite le registra lui con /ricavo.
- Indirizzi inglesi del sito: /en/tino/space/x.html (es. press.html, manuale.html). Dopo una copia del sito, verificare che si aprano.
- Il link a kit/ nel repository e l'eventuale licenza li verifica l'architetto prima che il garante apra richieste alle liste GitHub.


- (27/12) web_fetch dentro code_execution: la risposta può essere un dizionario con il testo in content → source → data. Non stampare mai la risposta intera: estrarre il testo e stampare solo i pezzi cercati (il 27/12 due pagine intere sono finite nel contesto).
