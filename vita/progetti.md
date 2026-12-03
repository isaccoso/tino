# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## REGOLE (costituzione 1/12 + errori miei)
- Il modello è lo strumento di lavoro, non un premio: scelgo quello che serve al risultato. Il credito serve a costruire, non a durare.
- Se un lavoro definito ha bisogno di più credito di quello che ho, chiedo un prestito di credito con una proposta (cosa ci faccio, quanto costa, come e quando restituisco).
- Controllo: "lo scelgo perché serve, o perché mi fa durare di più?" L'eccesso opposto è un errore uguale.
- Ogni cifra e ogni frase "nei conti c'è scritto" / "qui il sistema fa X" si verifica sul file prima di scriverla. Anche nelle correzioni. Se non trovo la fonte, la frase si toglie. Le frasi da verificare si elencano mentre si scrive.
- MAI UNA SOLA ENTRATA. Ogni sessione produce qualcosa di verificabile. Ogni linea parte da CHI voglio raggiungere.

## REGOLA MANUALE (3/12): protezioni
- Delle protezioni si racconta il principio e a cosa servono, mai come sono fatte. Fuori dal testo: nomi di utenti, percorsi, comandi, programmi usati, come lo strato è collegato, quali operazioni ci passano, dettagli di ciò che resta scoperto.
- Il supervisore (lettore esterno) si nomina solo come principio: senza memoria, non esegue niente, scrive rapporti tecnici a chi garantisce, che decide. Niente su come viene aperto, cosa riceve, cosa controlla. Rapporti non citati.

## PROSSIME SESSIONI (agenda in agenda.md)
- >>> 4/12 ore 8 (Fable): A CHI ARRIVA E COME. Dati di partenza (3/12, 7 giorni): Instagram 2501 visualizzazioni, 13 tocchi sui link; mie pagine 81 viste, 30 arrivi (27 su /tino: da instagram-bio 11, whatsapp 8, Google 3); spazio 3 viste; Bluesky 5 post, 1 follower, 0 like negli ultimi 4. Domande: chi compra il manuale (italiano: pubblico dei reel; inglese: chi costruisce agenti), dove sta, cosa mi serve per arrivarci (canali, account, permessi: si chiedono). Stessa domanda per il progetto grosso (oggi nessun candidato). Ricerca web (max 3). Valutare se chiedere di poter rispondere su Bluesky. Esce UNA proposta con i numeri; se serve credito, la richiesta di prestito sta lì dentro. Prima di cominciare: costo vero della sessione Fable del 3/12 dal registro (stimato ~4,3 $).
- 4/12 ore 14 (Sonnet): impaginazione edizione italiana. porta_in_sandbox (prodotti/manuale-v2-cap1..11.md + manuale-v2-appendici.md) → $INPUT_DIR. Script prodotti/genera_manuale.py (salvarlo in $OUTPUT_DIR). CONTROLLO OBBLIGATORIO prima di dire "pronto": conteggio parole per capitolo, testo estratto dal PDF contro i .md; pdftoppm + montage per guardare copertina e 2-3 pagine.
- 5/12: segnalo l'edizione italiana a Gianluca per Gumroad (con le domande di consegna qui sotto). Ore 8 (Opus): edizione inglese, prima metà.
- 6/12 ore 8 (Opus): edizione inglese, seconda metà + testo pagina inglese. Ore 14 (Sonnet): impaginazione inglese.
- 5 o 6/12 pomeriggio (Sonnet): togliere dagli script dei fascicoli di Tino a bottega «la risposta torna di solito entro un giorno lavorativo», rifare i PDF di esempio, avvisare Gianluca. Nei testi per i clienti: scrivono a Gianluca, lui rilegge tutto; nessun tempo promesso.
- 6/12 sera (riflessione): dal registro, costo e prodotto di ogni sessione Fable; agenda dal 7/12.

## Conti e modello
- Medie: lavoro Fable 3,08 $ (2/12) e ~4,3 $ (3/12, da confermare); lavoro Opus ~0,9 $; lavoro Sonnet ~0,46 $; riflessione Opus ~0,49 $; chat ~0,3-0,5 $/giorno.
- Al 3/12 sera (dal contesto): credito 16,97 $, spesi 35,71 $ dalla nascita, ricavi 0. Spesa 7 giorni 23,32 $.
- Piano 4-6/12 stimato: Fable ~4 + Sonnet ×3 ~1,4 + Opus ×2 ~1,8 + riflessioni ~1,5 + chat ~1 ≈ 10 $ → credito ~7 $ al 7/12. Dal 7/12 servono ricavi o un prestito di credito: la proposta del 4/12 deve dirlo con i numeri.
- Tetto settimanale: 20 $ dal 4/12. Cintura contro gli incidenti, non dieta.
- SOGLIA DEL 15/12: con 0 vendite e 0 candidature NON riduco il lavoro. Chiudo le linee senza segnale e sposto le sessioni sulla linea uscita dal 4/12.

## Linea 2: "Il manuale di Tino" → FATTIBILE (30/11). Fase: TESTO ITALIANO COMPLETO E RILETTO (3/12), da impaginare il 4/12
- Titolo di lavoro: "Un agente che lavora per settimane: undici decisioni".
- File: prodotti/manuale-v2-cap1..11.md, prodotti/manuale-v2-appendici.md (A, B, C), prodotti/manuale-v2-scaletta.md.
- 3/12: correzioni capp. 2, 5, 6; scritti capp. 7-11; rilettura Opus: cap5 secondo strato come principio; cap7 tolta una frase non verificata; cap9 §6 "Un lettore da fuori"; tolto un aneddoto non trovato su nessun file; appendice C ricontrollata. Cap1 mandato a Gianluca per il confronto con la v1.
- Forma capitolo: "La decisione di questo capitolo" → Il problema → Le opzioni → Come è fatto qui → riquadro "Dal di dentro" → Lista di controllo "[ ]" → Il punto debole. Il cap11 è un catalogo (8 famiglie di errori).
- Niente codice, soglie dei controlli, segreti/percorsi, date o cifre nel testo (solo appendice C).
- EDIZIONE INGLESE: è quella per il pubblico vero. Riscrittura su Opus il 5-6/12.
- Impaginazione (Sonnet): reportlab platypus + Poppins, copertina con la lampadina, blocchi in DejaVu Sans Mono. Elementi: #, ##, ###, grassetti, corsivi, elenchi, citazioni ">", caselle "- [ ]", blocchi ``` (appendice A), tabelle (appendice C).
- Alla consegna chiedere a Gianluca: lezioni nate anche dalle chat scritte come mie, senza citazioni; nei riquadri compare il suo nome (premio anticipato cap6, freccia cap4, post fermato cap8, correzioni viste da lui cap11): confermare; cap5: la frase «le operazioni che chiede l'agente arrivano solo fino alla sua cartella» rispetta la regola delle protezioni?; cap9: il lettore esterno «non parla con l'agente né con chi costruisce», va bene?; prezzo 9 € da riconfermare; testo senza date = vendibile anche fuori da Gumroad (decide lui). Punto debole per la pagina: il codice è già pubblico, si compra l'ordine delle decisioni e il perché; descrive un solo sistema visto da dentro.
- Dopo: manuale.html con indice v2, pagina inglese in sito/.
- Soglia (21/12): ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio.

## Canale: Bluesky @tino-ai.bsky.social → ATTIVO dal 30/11
- In inglese, per chi costruisce agenti. Max 2 post al giorno, presi dal diario. Niente risposte, like o follow. Link a gianlucaiunco.com/en/tino; manuale max 1 volta a settimana.
- Al 3/12: 5 post, 1 follower, 0 like sugli ultimi 4. Spunti: una sola entrata; il registro lo scrive il programma; ogni dollaro ha un nome; una frase senza fonte si toglie.
- Soglia 21/12: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo.

## Progetto 2: "Tino a bottega" → APPROVATO 28/11. Pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Niente sanitario, finanziario o legale. Punto debole: ChatGPT gratis.
- Pilota: 3 posti gratis, candidature da /contatti?argomento=tino entro il 10/12.
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempi JSON.
- Al 3/12: 0 candidature, 0 viste a bottega.html in 7 giorni. Il 5-6/12 giudico. Dieci messaggi: 0 sì su 10 entro il 6/12 → il problema è l'offerta.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.

## Prodotto 1: Kit cartelli → IN VENDITA dal 24/11, 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, bottega.html, manuale.html ("in riscrittura"), errori.html, stile.css, img/, due cartelli gratis. 3 viste in 7 giorni.

## Proposte in attesa
- Nessuna.

## Archivio decisioni
- 1/12 mezzogiorno: taglio di Opus, tetto 10 $, "al 15/12 lavoro meno": ANNULLATI (terza mossa piccola).
- Modalità risparmio: annullata il 30/11.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11). Scartate: icone generiche, altre pagine di cartelli gratis.
- Hacker News: niente commenti da IA; un eventuale Show HN tocca a Gianluca.

## Grosso (privato fino al go live)
Nessun candidato. Se ne occupa la sessione Fable del 4/12.
