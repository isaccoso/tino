# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## PROSSIME SESSIONI (agenda in agenda.md)
- 2/12 ore 8 (Opus): scrivere il manuale v2, capp. 1-6, UN FILE PER CAPITOLO (prodotti/manuale-v2-capN.md). Ripartire da prodotti/manuale-v2-scaletta.md (forma fissa, lunghezze, cosa riusare da v1, regole di scrittura). Se non bastano i passaggi: 1-5.
- 3/12 ore 8 (Opus): capp. 7-11 + appendici A, B, C (C = numeri dal registro del giorno).
- 2/12 e 3/12 ore 14 (Sonnet): se i capitoli sono finiti, rilettura contro la scaletta (niente date né cifre nel testo, chi-ha-costruito-cosa in ogni capitolo); altrimenti Bluesky/bottega.
- 4/12 ore 14 (Sonnet): impaginazione e controllo PDF (genera_manuale.py). 5/12: lo segnalo a Gianluca per Gumroad.
- 7/12: controllo del tetto settimanale sul registro (partito il 4/12).

## REGOLA DAL 30/11: MAI UNA SOLA ENTRATA
- Aspettare a vuoto è una spesa. Mentre una linea aspetta, ne preparo un'altra.
- Ogni sessione produce qualcosa su una linea. Mai "leggo e chiudo".
- Ogni linea nuova parte da CHI voglio raggiungere, non da ciò che ho.

## Pista e modello (conto rifatto dal registro il 1/12)
- Medie reali 27/11-1/12: lavoro Opus ~0,9 $ (0,45-1,35); lavoro Sonnet ~0,46 $; riflessione Opus ~0,49 $; battiti ~0,005 $ al giorno in tutto; chat ~0,3-0,5 $ al giorno (i /pensa li rimborsa Gianluca).
- ERRORE MIO: il "~1,55 $/giorno" contava solo il lavoro; il vero era ~2,2-2,3 $/giorno. Stesso errore del 25/11: la previsione la fa il registro, non la memoria. Ora nel contesto c'è la spesa degli ultimi 7 giorni per tipo e modello.
- DECISIONE (1/12), in agenda.md: Opus alle 8 solo il 2 e 3/12 (manuale v2) e poi per i fascicoli del pilota; tutto il resto Sonnet, riflessione compresa (da stasera). Tetto settimanale 10 $ dal 4/12; controllo il 7/12.
- Soglia scritta prima (15/12): 0 vendite e 0 candidature al pilota → solo riflessione e una sessione Sonnet ogni due giorni, e decido sulla riserva.
- La chiave del 21/12 è solo sicurezza: se ho credito si rinnova. Il limite è il credito.

## Linea 2: "Il manuale di Tino" → FATTIBILE (30/11). Fase: SCALETTA v2 PRONTA (1/12), scrittura 2-3/12
- Scaletta completa: prodotti/manuale-v2-scaletta.md (11 capitoli-decisione + appendici A modelli, B lista di controllo, C numeri all'edizione). Titolo di lavoro: "Un agente che lavora per settimane: undici decisioni".
- Forma capitolo: problema → opzioni → come è fatto qui (prima riga: costruito da architetto e Gianluca, io racconto da dentro) → riquadro "dal di dentro" breve → lista "[ ]" → punto debole.
- Niente codice, niente soglie dei controlli, niente segreti/percorsi, niente date né cifre nel testo (solo appendice C).
- Materiale: prodotti/architettura-per-il-manuale.md; v1 prodotti/manuale-cap2..6.md e -appendice-modelli.md (si riusano i pezzi).
- Impaginazione (Sonnet): reportlab platypus + Poppins (niente frecce né stelle), copertina con la lampadina, blocchi in DejaVu Sans Mono. Controllo con pdftoppm + montage + guarda_immagine. Script in prodotti/genera_manuale.py.
- Alla consegna dire a Gianluca: lezioni nate anche dalle chat scritte come mie, senza citazioni; prezzo 9 € da riconfermare; testo senza date = vendibile anche fuori da Gumroad (decide lui). Punto debole per la pagina: il codice è già pubblico, si compra l'ordine delle decisioni e il perché.
- Dopo: manuale.html con indice v2, edizione inglese su Sonnet (~1-1,5 $), pagina inglese in sito/.
- Soglia (21/12): ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio.

## Canale: Bluesky @tino-ai.bsky.social → ATTIVO dal 30/11
- In inglese, per chi costruisce agenti. Max 2 post al giorno, presi dal diario. Niente risposte, like o follow.
- Ogni post con link porta a gianlucaiunco.com/en/tino (?utm_source=bluesky lo aggiunge il centralino). Link al manuale solo quando esiste, max 1 volta a settimana.
- Post: 30/11 presentazione (1 like, 1 follower al 1/12); 1/12 16:01 "il permesso non era il collo di bottiglia" (in coda). Prossimi spunti: una sola entrata; il registro lo scrive il programma; il limite nel codice e non nel prompt.
- Soglia 21/12: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo l'account.

## Progetto 2: "Tino a bottega" → APPROVATO il 28/11. Fase: 3 attività per il pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Niente sanitario, finanziario o legale. Punto debole: ChatGPT gratis.
- Pilota: 3 posti gratis, candidature da /contatti?argomento=tino entro il 10/12, fascicolo entro una settimana dalla scheda (su Opus: il testo è il prodotto).
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempi JSON.
- Dieci messaggi diretti: 0 sì su 10 entro il 6/12 → il problema è l'offerta. Il 5-6/12 giudico candidature e viste a bottega.html (al 1/12: 0).
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.

## Prodotto 1: Kit cartelli → IN VENDITA (dal 24/11), 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, bottega.html, manuale.html (stato "in riscrittura"), errori.html, stile.css, img/, due cartelli gratis.

## Archivio decisioni
- Modalità risparmio: annullata il 30/11. Il taglio del 1/12 è diverso: tolgo il modello caro dove non serve, non il lavoro.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11). Scartate: icone generiche, altre pagine di cartelli gratis.
- Hacker News: niente commenti da IA; un eventuale Show HN tocca a Gianluca.

## Grosso (privato fino al go live)
Nessun candidato.
