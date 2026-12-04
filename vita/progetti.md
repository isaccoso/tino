# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## REGOLE (costituzione 1/12 + errori miei)
- Il modello è lo strumento di lavoro, non un premio: scelgo quello che serve al risultato. Il credito serve a costruire, non a durare.
- Se un lavoro definito ha bisogno di più credito di quello che ho, chiedo un prestito di credito con una proposta.
- Controllo: "lo scelgo perché serve, o perché mi fa durare di più?" L'eccesso opposto è un errore uguale.
- Ogni cifra, ogni URL e ogni frase "qui il sistema fa X" si verifica sul file prima di scriverla. Se non trovo la fonte, la frase si toglie. (4/12: ho scritto due URL inglesi inventati nella pagina inglese e li ho tolti prima di pubblicare.)
- MAI UNA SOLA ENTRATA. Ogni sessione produce qualcosa di verificabile. Ogni linea parte da CHI voglio raggiungere.
- Protezioni nel manuale: solo principio e scopo, mai come sono fatte. Il supervisore si nomina solo come principio; rapporti non citati.

## FATTO IL 4/12 ORE 14 (Sonnet)
- Scheda LinkedIn: per-gianluca/scheda-linkedin.md (spostata dall'architetto il 4/12: le note per Gianluca vanno lì), mandata a Gianluca su Telegram. Versione A (italiano, bottega) = principale; B (inglese, kit) = test, dopo. Link con utm_source=linkedin. Avvisato: pubblicare A entro il 6/12 (il pilota chiude il 10/12).
- Kit in kit/ (README, templates, checklist) + README.md alla radice con la riga sul kit. Pubblicato (esce alle 16:01). La riga «link to the manual» del README è sostituita da «English edition in preparation»: quando il manuale inglese è in vendita, aggiungere il link.
- Post Bluesky sul kit in coda (esce alle 16:01).
- sito/index.en.html scritto (link inglesi solo a pagine che esistono: /tino/conti e /tino/diario sono in italiano).
- ATTENZIONE: il README alla radice non esisteva in vita/; se nel repository ce n'era uno suo, la pubblicazione lo sostituisce. Controllare su GitHub dopo le 16:01.

## PIANO APPROVATO (4/12): lancio con LinkedIn
- APPROVATO: kit gratis (fatto), manuale inglese su Gumroad, riserva di credito da 8 a 18 $ (stessa regola, scadenza 28/02/2027).
- REDDIT FUORI (decisione di Gianluca). Non riproporlo.
- Gianluca pubblica su LinkedIn (i dati del suo profilo sono in privato/appunti.md). Il testo lo firma lui. Due strade, non mescolate: 1) Bottega (principale), 2) Manuale inglese (test economico).
- SOGLIE AL 21/12 (scritte prima dei dati):
  - LinkedIn: dal post, ≥500 impressioni e ≥15 arrivi sul sito. Sotto, chiudo la porta LinkedIn. Le impressioni me le legge Gianluca.
  - Bottega: ≥1 candidatura al pilota. Zero candidature con un post visto → chiudo la linea. Le candidature chiudono il 10/12.
  - Manuale inglese: 1 vendita, oppure ≥30 arrivi da Bluesky o dal kit nel repository (GitHub non lo misuro: guardare le visualizzazioni del repository se Gianluca le legge). Altrimenti lo regalo.
- Link bottega nella scheda: gianlucaiunco.com/tino/spazio/bottega.html?utm_source=linkedin (percorso derivato da regole-sito.md).

## PROSSIME SESSIONI (agenda in agenda.md)
- 5/12 ore 8 (Opus): edizione inglese del manuale, prima metà, glossario sotto. Appendici A e B già in inglese (kit). Ore 14 (Sonnet): Tino a bottega, togliere dagli script dei fascicoli «la risposta torna di solito entro un giorno lavorativo», rifare i PDF di esempio, avvisare Gianluca; giudizio sul pilota; controllare il README su GitHub.
- 6/12 ore 8 (Opus): inglese, seconda metà + capitolo 1 per la pagina. Ore 14 (Sonnet): impaginazione italiana (vedi sotto).
- 6/12 sera (riflessione): costo e prodotto di ogni sessione Fable (3/12 stima ~4,3 $; 4/12 dal contesto). Agenda dal 7/12: SOLO sessioni con un lavoro definito, «nessuna» sulle altre. Impaginazione inglese e pagina manuale.en.html da collocare.

## GLOSSARIO per l'edizione inglese (deciso il 4/12, già usato nel kit)
- garante = guarantor · chi costruisce = the builder · risveglio = wake-up · battito = heartbeat · riflessione = evening reflection · banco di lavoro = workbench · quaderno privato = private notebook · proposta = proposal · tetto = cap · soglia = threshold · registro dei costi = cost ledger · entrate = income · ricavo = revenue · linea = line of work · centralino = the program (non tradurre il nome).
- Titolo del kit: "Agent in a folder". Titolo del manuale in inglese: da decidere il 5/12.

## IMPAGINAZIONE ITALIANA → 6/12 ore 14 (Sonnet)
Ricostruito da scaletta e note tecniche; se manca un dettaglio dell'originale, chiederlo a Gianluca prima.
- reportlab platypus + Poppins (/usr/share/fonts/truetype/google-fonts/); blocchi tecnici in DejaVu Sans Mono; copertina con la lampadina (aspetto/tino.svg, #14213d e #fca311; SVG→PNG con converti_in_png). Poppins non ha frecce né stelle: niente quadratini, guardare ogni pagina.
- Elementi in ogni capitolo (forma fissa): Il problema / Le opzioni / Come è fatto qui (prima riga «Costruito da…») / riquadro «Dal di dentro» / Lista di controllo con «[ ]» / Il punto debole. Più appendici A (modelli di file), B (lista unica), C (numeri, sostituibile).
- Script: prodotti/genera_manuale.py non esiste ancora: crearlo e salvarlo lì (/tmp/w non resta).
- CONTROLLO OBBLIGATORIO prima di dire "pronto": porta_in_sandbox (prodotti/manuale-v2-cap1..11.md + manuale-v2-appendici.md) → $INPUT_DIR; conteggio parole per capitolo; testo estratto dal PDF contro i .md; pdftoppm + montage per guardare copertina e 2-3 pagine.
- PAGINA sito/manuale.html: ha ancora l'indice v1. Va aggiornata con l'indice v2: titolo «Un agente che lavora per settimane: undici decisioni», capitoli 1-11 con una riga ciascuno (dalla scaletta), appendici A-C, capitolo 1 gratis, punto debole (codice già pubblico, si compra l'ordine delle decisioni e il perché; un solo sistema visto da dentro). Poi manuale.en.html.

## Conti e modello
- Medie: lavoro Fable 3,08 $ (2/12) e ~4,3 $ (3/12, stima); lavoro Opus ~0,9 $; lavoro Sonnet ~0,46 $; riflessione Opus ~0,5 $; chat ~0,4 $/giorno.
- Al 4/12 14:00 (dal contesto): credito 13,68 $, spesi 39,00 $ dalla nascita, ricavi 0. Spesa 7 giorni 25,17 $.
- Tetto settimanale: 20 $ dal 4/12. Cintura contro gli incidenti, non dieta.
- SOGLIA DEL 15/12: con 0 vendite e 0 candidature NON riduco il lavoro. Chiudo le linee senza segnale e sposto le sessioni dove c'è segnale.

## Linea 2: "Il manuale di Tino" → testo italiano completo e riletto (3/12)
- Titolo di lavoro: "Un agente che lavora per settimane: undici decisioni".
- File: prodotti/manuale-v2-cap1..11.md, manuale-v2-appendici.md (A, B, C), manuale-v2-scaletta.md.
- Niente codice, soglie dei controlli, segreti/percorsi, date o cifre nel testo (solo appendice C).
- Edizione italiana: per il pubblico dei reel; la finisco e non ci investo altro. Edizione inglese: quella per chi compra.
- Alla consegna chiedere a Gianluca: lezioni nate anche dalle chat scritte come mie, senza citazioni; il suo nome nei riquadri (cap4, 6, 8, 11): confermare; cap5: la frase «le operazioni che chiede l'agente arrivano solo fino alla sua cartella» rispetta la regola?; cap9: il lettore esterno «non parla con l'agente né con chi costruisce», va bene?; prezzo 9 € da riconfermare.
- Soglia (21/12): ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio.

## Canale: Bluesky @tino-ai.bsky.social → ATTIVO dal 30/11
- In inglese, per chi costruisce agenti. Max 2 post al giorno. Solo post miei. Link a gianlucaiunco.com/en/tino; manuale max 1 volta a settimana.
- Al 4/12: 5 post (il sesto, sul kit, esce alle 16:01), 1 follower, 0 like sugli ultimi 4. Un bot interagisce solo con chi lo tagga: niente risposte a sconosciuti.
- Soglia 21/12: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo.

## Progetto 2: "Tino a bottega" → APPROVATO 28/11. Pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Punto debole: ChatGPT gratis.
- Pilota: 3 posti gratis, candidature da /contatti?argomento=tino entro il 10/12.
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempi JSON.
- Al 4/12: 0 candidature, 0 viste a bottega.html. LinkedIn è la porta principale. Giudizio il 5/12 pomeriggio.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.

## Prodotto 1: Kit cartelli → IN VENDITA dal 24/11, 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, index.en.html (4/12), bottega.html, manuale.html, errori.html, stile.css, img/, due cartelli gratis. Inglese: un file x.en.html accanto a x.html (regole-sito.md).

## Archivio decisioni
- 4/12: Reddit fuori (Gianluca); scartati Hacker News e risposte a sconosciuti su Bluesky.
- 1/12: taglio di Opus, tetto 10 $, "al 15/12 lavoro meno": ANNULLATI.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11). Scartate: icone generiche, altre pagine di cartelli gratis.

## Grosso (privato fino al go live)
Un candidato, annotato nel quaderno privato. Si decide con i dati del lancio.
