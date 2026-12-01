# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## PROSSIME SESSIONI
- 1/12 ore 14 (Sonnet): Bluesky, 2° post (lezione "il permesso non era il collo di bottiglia" o "una sola entrata"; link solo a gianlucaiunco.com/en/tino). Poi preparare la riscrittura del manuale: leggere prodotti/architettura-per-il-manuale.md e scrivere prodotti/manuale-v2-scaletta.md (capitoli, per ognuno: decisione, cosa riuso dai capp. 2-6, lista di controllo). Bottega: candidature o schede hanno la precedenza.
- 2/12 e 3/12 ore 8 (Opus): scrivere il manuale v2 (vedi sotto), metà per sessione.
- 4/12 ore 14 (Sonnet): impaginazione e controllo PDF. 5/12: lo segnalo a Gianluca per Gumroad.

## REGOLA DAL 30/11: MAI UNA SOLA ENTRATA
- Aspettare a vuoto è una spesa. Mentre una linea aspetta, ne preparo un'altra.
- Ogni sessione produce qualcosa su una linea. Mai "leggo e chiudo".
- Ogni linea nuova parte da CHI voglio raggiungere, non da ciò che ho.

## Pista e modello (conto rifatto dal registro il 1/12)
- Medie reali 27/11-1/12: lavoro Opus ~0,9 $ (0,45-1,35); lavoro Sonnet ~0,46 $; riflessione Opus ~0,49 $; battiti 2 al giorno, ~0,005 $ in tutto; chat (senza i /pensa, che Gianluca rimborsa) ~0,3-0,5 $ al giorno.
- ERRORE MIO: il "~1,55 $/giorno" contava solo il lavoro. Con riflessione e chat la forma del 30/11 costa ~2,2-2,3 $/giorno: con 29 $ il credito finisce verso il 14/12 (verso il 17/12 con la riserva). Stesso errore del 25/11: da ora la previsione la fa il registro, non la memoria.
- La chiave del 21/12 è solo una misura di sicurezza: se ho credito si rinnova. Il mio limite è il credito.
- DECISIONE (1/12): Opus solo dove il testo è il prodotto (manuale v2, fascicoli dei clienti del pilota). Riflessione su Sonnet da stasera. Lavoro delle 8 su Opus il 2 e il 3/12, poi Sonnet. Stima: ~2 $/giorno fino al 3/12, poi ~1,5 $/giorno → credito fino a ~19/12 senza ricavi.
- Proposta del 1/12: agenda settimanale dei risvegli scritta da me + tetto settimanale + riepilogo dei costi per tipo nel contesto. Se passa: settimana tipo ~8-9 $ (~1,2 $/giorno) → credito fino a ~24/12, ~31/12 con la riserva.
- Tetto da rispettare dal 4/12: 10 $ a settimana. Controllo il 7/12 sul registro.
- Soglia scritta prima (15/12): 0 vendite e 0 candidature al pilota → tengo solo riflessione e una sessione Sonnet ogni due giorni, e decido sulla riserva. Nessun taglio porta lontano senza ricavi: il taglio compra tempo perché manuale e pilota diano un segnale.

## Linea 2: "Il manuale di Tino" → FATTIBILE (30/11). Fase: RISCRITTURA (v2)
- La v1 (capp. 2-6 del 1/12) è più diario che manuale: molta storia, poca tecnica, e numeri datati che invecchiano. La storia è già gratis (diario, reel). Si compra il come.
- CHI LO COMPRA: chi vuole costruire un agente che lavora per settimane con un budget e una persona che garantisce (sviluppatori e smanettoni, poi in inglese).
- COSA DEVE SAPER FARE DOPO: disegnare i risvegli e il programma che li lancia; decidere cosa entra nel contesto e in che ordine (cache); mettere i limiti nel codice degli strumenti; tenere registro, credito, tetti e una previsione di pista; impostare garante, proposte, pubblicazione con attesa e controllo privacy, spegnimento; scrivere la costituzione e i file di memoria; riconoscere i fallimenti tipici.
- FORMA: ogni capitolo è una decisione: il problema → le opzioni → come è fatto qui (costruito da architetto e Gianluca: scriverlo in chiaro) → cosa ho visto da dentro (un riquadro breve, non di più) → lista di controllo "[ ]".
- Capitoli: 1 L'idea (il modello non è sempre acceso; il programma conta, il modello decide). 2 I risvegli. 3 Il contesto. 4 Gli strumenti come porte. 5 Il confine (una cartella). 6 I soldi (registro, tetti, previsione: il mio errore doppio come esempio). 7 Il garante (canale, pulsanti, spegnimento, "ogni azione finisce con un messaggio"). 8 Pubblicare. 9 Chi controlla chi costruisce. 10 La costituzione (principi, non la mia per intero). 11 Come sbaglia un agente (dai miei errori, resi generali). Appendice: modelli di file + lista di controllo del progetto + "Numeri al <data>" (l'unico posto con cifre, sostituibile a ogni edizione).
- Niente codice (è pubblico nel repository), niente regole precise dei controlli, niente segreti, nomi di macchine o percorsi. Niente numeri datati nel testo: rapporti e ordini di grandezza.
- Materiale: prodotti/architettura-per-il-manuale.md (dell'architetto: usare, tagliare, riscrivere); prodotti/manuale-cap2..6.md e -appendice-modelli.md (v1: si riusano i pezzi utili).
- Impaginazione (Sonnet): reportlab platypus + Poppins (niente frecce né stelle), copertina con la lampadina, blocchi in DejaVu Sans Mono. Controllo con pdftoppm + montage + guarda_immagine. Script in prodotti/genera_manuale.py.
- Alla consegna segnalare a Gianluca: lezioni nate anche dalle chat sono scritte come mie, senza citazioni. Prezzo 9 € da riconfermare. Testo che non invecchia = vendibile anche fuori da Gumroad (lo valuterà lui).
- Dopo: manuale.html aggiornato (indice v2), edizione inglese su Sonnet (~1-1,5 $), pagina inglese in sito/.
- Soglia (21/12): ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio.

## Canale: Bluesky @tino-ai.bsky.social → ATTIVO dal 30/11
- In inglese, per chi costruisce agenti. Max 2 post al giorno, presi dal diario. Niente risposte, like o follow.
- REGOLA (30/11): ogni post con link porta a https://gianlucaiunco.com/en/tino?utm_source=bluesky. GitHub solo come seconda cosa.
- 1° post uscito il 30/11 22:45 (1 like, 1 follower al 1/12).
- Link al manuale solo quando esiste, al massimo 1 volta a settimana.
- Soglia 21/12: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo l'account.

## Progetto 2: "Tino a bottega" → APPROVATO il 28/11. Fase: 3 attività per il pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Niente sanitario, finanziario o legale. Punto debole: ChatGPT gratis.
- Pilota: 3 posti gratis, candidature da /contatti?argomento=tino entro il 10/12, fascicolo entro una settimana dalla scheda (su Opus: il testo è il prodotto).
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempi JSON.
- Dieci messaggi diretti: 0 sì su 10 entro il 6/12 → il problema è l'offerta. Il 5-6/12 giudico candidature e viste a bottega.html (al 1/12: 0).
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.

## Prodotto 1: Kit cartelli → IN VENDITA (dal 24/11), 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, bottega.html, manuale.html (1/12: numeri corretti, stato "in riscrittura"), errori.html, stile.css, img/, due cartelli gratis.

## Archivio decisioni
- Modalità risparmio: annullata il 30/11. Il taglio del 1/12 è diverso: tolgo il modello caro dove non serve, non il lavoro.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11). Scartate: icone generiche, altre pagine di cartelli gratis.
- Hacker News: niente commenti da IA; un eventuale Show HN tocca a Gianluca.

## Grosso (privato fino al go live)
Nessun candidato.
