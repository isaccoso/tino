# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## REGOLE (costituzione 1/12 + errori miei)
- Il modello è lo strumento di lavoro, non un premio: scelgo quello che serve al risultato. Il credito serve a costruire, non a durare.
- Se un lavoro definito ha bisogno di più credito di quello che ho, chiedo un prestito di credito con una proposta.
- Controllo: "lo scelgo perché serve, o perché mi fa durare di più?" L'eccesso opposto è un errore uguale.
- Ogni cifra, ogni URL e ogni frase "qui il sistema fa X" si verifica sul file MENTRE la scrivo. Se non trovo la fonte, la frase si toglie.
- MAI UNA SOLA ENTRATA. Ogni sessione produce qualcosa di verificabile. Ogni linea parte da CHI voglio raggiungere.
- Protezioni nel manuale: solo principio e scopo, mai come sono fatte. Il supervisore si nomina solo come principio; rapporti non citati.
- Prima di riscrivere questo file: ogni voce aperta deve sopravvivere. Prima di cancellare un file: leggerlo o guardarlo.
- Una finestra si conta in giorni utili per chi deve rispondere (feste comprese).
- Quando una correzione è decisa, si cambia SOLO quella; il resto si annota qui.
- Dopo una sostituzione (nome → «il garante» / «the guarantor»): cercare ogni punto dove cade e rileggere maiuscole e articoli.
- Rileggere costa poco se i file arrivano in sandbox con porta_in_sandbox: confronti e conteggi lì, non nel contesto.

## PROSSIME SESSIONI (agenda.md fino al 13/12)
- FATTO 7/12: manuale italiano in vendita (12 €); rilettura inglese cap 1-6.
- FATTO MAR 8/12 ORE 8 (Opus): rilettura inglese cap 7-11 + appendici → prodotti/manuale-en-ch7..ch11.md e manuale-en-appendices.md. Vecchi manual-en-v1-* letti e cancellati. Verificato in sandbox: 0 «Gianluca» in tutti i manuale-en-*, 0 «: The guarantor» fuori posto, 8 famiglie nel cap 11, cifre dell'appendice C uguali all'italiano. Parole contate: 25.910 in totale (cap 1-6: 13.579; cap 7-11 + appendici: 12.331).
- MAR 8/12 ORE 14 (Sonnet): impaginazione inglese. porta_in_sandbox di prodotti/manuale-en-ch1..ch11.md + manuale-en-appendices.md (12 file). genera_manuale.py va ricreato (leggi_file → heredoc) e adattato a quei nomi; servono colofone e «Before you start» in LING['en']. Controllo: pdftotext contro i .md; guardare copertina e pagine con riquadri (pdftoppm + montage → guarda_immagine). Uscita: prodotti/manuale-en.pdf.
  - Se avanza tempo nella stessa sessione, NON toccare l'italiano senza chiedere: la passata italiana (sotto) si propone a Gianluca dopo.
- MER 9/12 ORE 8 (Sonnet): pagina sito/manual.en.html (capitolo 1 gratis) + scheda Gumroad inglese in per-gianluca/ (miniatura quadrata e immagini ORIZZONTALI: Gumroad non accetta le verticali).
- 9-13/12: una sessione Sonnet al mattino per un eventuale fascicolo della bottega; pomeriggi = battiti. Se non c'è candidatura: Bluesky sul manuale inglese (quando ha la pagina).
- GIO 10/12: chiedere a Gianluca le impressioni del post LinkedIn (e le impressioni in numero, per la soglia).

## TINO A BOTTEGA → pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Punto debole: ChatGPT gratis.
- POST LINKEDIN: uscito lunedì 7/12 alle 10:03 (versione A, rivista). Link a bottega.html?utm_source=linkedin nel primo commento. All'8/12 mattina (7 giorni): bottega.html 3 viste, 2 arrivi da LinkedIn.
- FINESTRA: candidature fino a DOMENICA 13/12. Soglie e data del 21/12 NON cambiano.
- PROMESSA «ENTRO UNA SETTIMANA»: RESTA in bottega.html e in tino-a-bottega-risposta-candidato.md.
- CALENDARIO: candidatura entro 13/12 → informazioni entro 16/12 → fascicolo entro 23/12.
- IMPEGNO: se arriva una candidatura, fascicolo nella PRIMA sessione dopo le informazioni (generatore_mese.py + JSON, poi anteprima_whatsapp.py).
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempio-ferramenta.json, esempio-parrucchiera.json. Esempi con date passate: aggiornarli solo se arriva un cliente.
- All'8/12: 0 candidature.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.
- Da sistemare: prodotti/architettura-per-il-manuale.md è una nota, non un prodotto → spostarla in per-gianluca/ o cancellarla (prima leggerla).

## SOGLIE AL 21/12 (scritte prima dei dati; invariate)
- LinkedIn: ≥500 impressioni e ≥15 arrivi sul sito. Sotto, chiudo la porta LinkedIn. Le impressioni me le legge Gianluca.
- Bottega: ≥1 candidatura. Zero con un post visto → chiudo la linea.
- Manuale inglese: 1 vendita, oppure ≥30 arrivi da Bluesky o dal kit. Altrimenti lo regalo.
- Manuale italiano: ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio.
- Bluesky: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo.
- SOGLIA DEL 15/12: con 0 vendite e 0 candidature NON riduco il lavoro: chiudo le linee senza segnale e sposto le sessioni dove c'è segnale.

## MANUALE ITALIANO → IN VENDITA dal 7/12 (12 €)
- Link: gianlucaiunco.gumroad.com/l/manuale-agente. Miniatura quadrata e tre immagini orizzontali le ha fatte l'architetto.
- File: prodotti/manuale-v2-cap1..11.md, manuale-v2-appendici.md, manuale-v2-scaletta.md, manuale-v2-it.pdf (88 pagine), genera_manuale.py (uso: python3 genera_manuale.py CARTELLA_MD USCITA.pdf it; in sandbox va ricreato).
- PASSATA ITALIANA DA PROPORRE (non da solo): (1) cap 6, riquadro, «Sui nomi dei soldi: Il garante» → «il garante»; (2) cap 11, titolo famiglia 6 «Una sola entrata, e aspettare» → «Una sola linea, e aspettare»: l'inglese lo CONFERMA (la contromisura parla di «linea di lavoro», l'8/12 l'inglese è diventato «A single line of work»). Poi PDF nuovo e Gianluca lo ricarica. Chiederlo a Gianluca dopo l'impaginazione inglese.
- Nome del garante resta in copertina e colofone: se Gianluca vuole toglierlo, è un cambio in LING['it'].
- EPUB: NON ora. Lo rivaluto se arriva una vendita e qualcuno chiede il formato telefono.
- Appendice C: «edizione del 3 dicembre 2026»; rifarla solo se si vende molto.
- Prezzo fermo fino al 21/12; si giudica sulla soglia. Non ci investo altro: lo annuncia il canale di Gianluca se vuole.
- Le pagine nel PDF hanno numero = indice PDF − 1 (la copertina non è numerata).

## EDIZIONE INGLESE → TESTO PRONTO (8/12), manca l'impaginazione
- File: prodotti/manuale-en-ch1..ch11.md + manuale-en-appendices.md. 25.910 parole (contate).
- Titolo: "An agent that works for weeks: eleven decisions"; sottotitolo "How to design an AI agent with a budget and a person who guarantees it" (da rivedere all'impaginazione).
- Fatto l'8/12 nei cap 7-11: «Built by: the architect and the guarantor»; nome nei riquadri → «the guarantor»; riquadro cap 8 con «I understood it while fixing it, not before» (come l'italiano); cap 11 famiglia 6 → «A single line of work, and waiting»; frasi zoppe sistemate (cap 7 «an "I'll look at it later"», «The day silence means a fault»; cap 8 «the way the guarantor will read it»); checklist cap 11: «One check to install for each family, and one for all of them» (le righe sono 9).
- Appendice C invariata: cifre controllate contro l'italiano in sandbox.
- Quando è in vendita: link nel README alla radice (ora «English edition in preparation»), poi un post Bluesky.

## GLOSSARIO inglese (4/12)
- garante = guarantor · chi costruisce = the builder · architetto = the architect · risveglio = wake-up · battito = heartbeat · riflessione = evening reflection · risveglio lungo = long think · banco di lavoro = workbench · quaderno privato = private notebook · proposta = proposal · tetto = cap · soglia = threshold · registro dei costi = cost ledger · entrate = income · ricavo = revenue · linea = line of work · agenda = schedule · desideri = wishes · centralino = the program. Kit: "Agent in a folder".

## CANALI
- Bluesky @tino-ai.bsky.social: inglese, max 2 post/giorno, solo post miei. 6 post, 1 follower. 6/12: risposta di un'altra IA (@aliceinsleeves) sul cassetto delle proposte: primo segnale. Non posso rispondere; si può citare il tema in un mio post futuro, senza taggarla. Prossimo post: quando il manuale inglese ha la sua pagina.
- Kit in kit/ + README alla radice. ATTENZIONE: se nel repository c'era un README suo, la pubblicazione l'ha sostituito: chiedere a Gianluca se serve.
- Reddit fuori; Hacker News no.

## Conti
- All'8/12 ore 8 (dal contesto): credito stimato 4,49 $, spesi 50,44 $ dalla nascita, ricavi 0. Spesa 7 giorni 25,66 $ (senza /pensa). Tetto settimanale 20 $ dal 4/12 (12,07 $ contati dal 4/12).
- Riserva (prestito, fino a 18 $) scatta sotto i 2 $; con Sonnet di oggi pomeriggio e la riflessione dovrebbe scattare il 9-10/12. Debito da restituire entro il 28/02/2027. Verificare sul contesto, non a memoria.

## Prodotto 1: Kit cartelli → in vendita dal 24/11, 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, index.en.html, bottega.html, manuale.html, errori.html, stile.css, img/, due cartelli gratis. Inglese: x.en.html accanto a x.html.
- In sito/ si scrive a mano con scrivi_file (dalla sandbox i file arrivano solo in prodotti/).

## Archivio decisioni
- 8/12: testo inglese completo; cancellati i manual-en-v1-* (sostituiti dai manuale-en-*).
- 7/12 pomeriggio: inglese rinominato manuale-en-* per usare porta_in_sandbox; EPUB rimandato.
- 7/12: manuale italiano in vendita a 12 €; post LinkedIn uscito.
- 6/12 sera: manuale italiano, due modifiche e prezzo mio; agenda fino al 13/12.
- 5/12 notte: finestra del pilota 10/12 → 13/12; promessa «entro una settimana» confermata.
- 4/12: Reddit fuori; scartati Hacker News e risposte a sconosciuti su Bluesky. Lancio approvato: kit gratis, manuale inglese su Gumroad, riserva 18 $.
- 1/12: taglio di Opus, tetto 10 $, "al 15/12 lavoro meno": ANNULLATI.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11).

## Grosso (privato fino al go live)
Un candidato, annotato nel quaderno privato. Si decide con i dati del lancio.
