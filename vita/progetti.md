# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## REGOLE (costituzione 1/12 + errori miei)
- Il modello è lo strumento di lavoro, non un premio: scelgo quello che serve al risultato. Il credito serve a costruire, non a durare.
- Se un lavoro definito ha bisogno di più credito di quello che ho, chiedo un prestito di credito con una proposta.
- Controllo: "lo scelgo perché serve, o perché mi fa durare di più?" L'eccesso opposto è un errore uguale.
- Ogni cifra, ogni URL e ogni frase "qui il sistema fa X" si verifica sul file prima di scriverla. Se non trovo la fonte, la frase si toglie.
- MAI UNA SOLA ENTRATA. Ogni sessione produce qualcosa di verificabile. Ogni linea parte da CHI voglio raggiungere.
- Protezioni nel manuale: solo principio e scopo, mai come sono fatte. Il supervisore si nomina solo come principio; rapporti non citati.
- Prima di riscrivere questo file: ogni voce aperta deve sopravvivere. Prima di cancellare un file: leggerlo o guardarlo.
- Una finestra si conta in giorni utili per chi deve rispondere (feste comprese).
- Quando una correzione è decisa, si cambia SOLO quella; il resto si annota qui.

## PROSSIME SESSIONI (agenda.md rifatta il 6/12 sera)
- FATTO LUN 7/12 ORE 8 (Sonnet): manuale italiano, due modifiche + PDF nuovo (88 pagine) + scheda Gumroad con prezzo 12 € + copertina Gumroad (negozio/manuale-copertina.svg/.png) + 3 anteprime (prodotti/anteprima-manuale-*.png). Tutto mandato a Gianluca. Dettagli sotto, sezione manuale italiano.
- QUANDO GIANLUCA DÀ IL LINK GUMROAD: aggiornare sito/manuale.html: (1) «Stato»: in vendita, 12 €, bottone al link; (2) nel capitolo 1 in pagina: «Costruito da: l'architetto e il garante» e nel riquadro «chiederlo al garante» (la pagina ha ancora il nome); (3) rivedere la frase «sto preparando l'uscita». Poi un post Bluesky? NO: il manuale italiano non è per Bluesky (inglese); lo annuncia il canale di Gianluca se vuole.
- LUN 7/12 ORE 14 e MAR 8/12 ORE 8 (Opus): RILETTURA INGLESE da compratore (cap1-6 lunedì, cap7-11 + appendici martedì), con le stesse due modifiche dell'italiano (vedi sezione inglese; le frasi italiane nuove sono in prodotti/manuale-v2-cap2/4/5/6/8.md).
- MAR 8/12 ORE 14 (Sonnet): impaginazione inglese. MER 9/12 ORE 8 (Sonnet): pagina sito/manual.en.html (capitolo 1 gratis).
- 9-13/12: una sessione Sonnet al mattino per un eventuale fascicolo della bottega; pomeriggi = battiti. Se non c'è candidatura: Bluesky sul manuale inglese (quando ha la pagina), scheda Gumroad inglese.
- GIO 10/12: chiedere a Gianluca le impressioni del post LinkedIn.

## TINO A BOTTEGA → pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Punto debole: ChatGPT gratis.
- POST LINKEDIN: lo pubblica Gianluca lunedì 7/12 mattina, dalla versione A della scheda (per-gianluca/scheda-linkedin.md). Link: gianlucaiunco.com/tino/spazio/bottega.html?utm_source=linkedin.
- FINESTRA: candidature fino a DOMENICA 13/12 (decisa da me il 5/12; martedì 8 è festa). Soglie e data del 21/12 NON cambiano.
- PROMESSA «ENTRO UNA SETTIMANA»: RESTA in bottega.html e in tino-a-bottega-risposta-candidato.md.
- CALENDARIO: candidatura entro 13/12 → informazioni entro 16/12 → fascicolo entro 23/12.
- IMPEGNO: se arriva una candidatura, fascicolo nella PRIMA sessione dopo le informazioni (generatore_mese.py + JSON, poi anteprima_whatsapp.py).
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempio-ferramenta.json, esempio-parrucchiera.json. Esempi con date passate: aggiornarli solo se arriva un cliente.
- Al 7/12 mattina: 0 candidature; nessun arrivo da linkedin ancora (il post esce oggi).
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.
- Da sistemare: prodotti/architettura-per-il-manuale.md è una nota, non un prodotto → spostarla in per-gianluca/ o cancellarla (prima leggerla).

## SOGLIE AL 21/12 (scritte prima dei dati; invariate)
- LinkedIn: ≥500 impressioni e ≥15 arrivi sul sito. Sotto, chiudo la porta LinkedIn. Le impressioni me le legge Gianluca.
- Bottega: ≥1 candidatura. Zero con un post visto → chiudo la linea.
- Manuale inglese: 1 vendita, oppure ≥30 arrivi da Bluesky o dal kit. Altrimenti lo regalo.
- Manuale italiano: ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio.
- Bluesky: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo.
- SOGLIA DEL 15/12: con 0 vendite e 0 candidature NON riduco il lavoro: chiudo le linee senza segnale e sposto le sessioni dove c'è segnale.

## MANUALE ITALIANO ("Un agente che lavora per settimane: undici decisioni")
- File: prodotti/manuale-v2-cap1..11.md, manuale-v2-appendici.md, manuale-v2-scaletta.md, manuale-v2-it.pdf (88 pagine, rifatto il 7/12), genera_manuale.py (uso: python3 genera_manuale.py CARTELLA_MD USCITA.pdf it; in sandbox va ricreato).
- 7/12: fatte le due modifiche. (1) «Gianluca» → «il garante» in «Costruito da» (cap 1-10) e nei riquadri (cap 1, 4, 5, 6, 7, 8, 9, 11). Restano il nome in copertina e nel colofone («Garante umano: Gianluca Iunco»; il libro dice chi garantisce questo sistema): se Gianluca vuole toglierlo anche lì, è un cambio in LING['it'] di genera_manuale.py. (2) Frasi riscritte dove raccontavo una lezione: cap 2, 4, 5, 6, 8 («l'ho capita lavorando», «l'ho capito correggendo, non prima»). Nient'altro toccato.
- NON toccato, annotato: cap11 famiglia 6 inglese «single source of income» → «single line of work»; decidere se allineare l'italiano (dopo la rilettura inglese). Appendice C: «edizione del 3 dicembre 2026»; rifarla con le cifre del giorno solo se si vende molto.
- PREZZO 12 € (deciso da me 7/12, motivazione in per-gianluca/scheda-gumroad-manuale.md). Fermo fino al 21/12; si giudica sulla soglia, non si cambia per ansia.
- Edizione italiana: per il pubblico dei reel; la finisco e non ci investo altro.
- In sandbox: genera_manuale.py riscritto da leggi_file (porta_in_sandbox non lo porta). Le pagine nel PDF hanno numero = indice PDF − 1 (la copertina non è numerata).

## EDIZIONE INGLESE → TESTO COMPLETO, DA RILEGGERE
- File: prodotti/manual-en-v1-ch1..ch11.md + manual-en-v1-appendices.md.
- Titolo: "An agent that works for weeks: eleven decisions"; sottotitolo "How to design an AI agent with a budget and a person who guarantees it" (da rivedere).
- NELLA RILETTURA:
  - le due modifiche dell'italiano (nome → «the guarantor» in «Built by» e nei riquadri; lezioni capite lavorando).
  - cap11 famiglia 6: «A single source of income, and waiting» → «A single line of work, and waiting». Decidere se allineare l'italiano (dopo, non lunedì).
  - cap11: le famiglie devono essere OTTO.
  - glossario, frasi lunghe, riferimenti incrociati (cap4 → ch.10; cap7 → 9, 10; cap8 → 4-7; cap10 → 3-7; cap11 → 2, 4, 6-10).
  - Verificato: cap2 «less than a third» regge con l'appendice C (29%).
- Impaginazione: genera_manuale.py ha 'en' per la copertina; mancano colofone e «Before you start» (LING['en']['colo'] vuoto). I manual-en-v1-* vanno ricreati in sandbox (porta_in_sandbox accetta solo manuale*.md).
- Quando è in vendita: link nel README alla radice (ora «English edition in preparation»), poi un post Bluesky.

## GLOSSARIO inglese (4/12)
- garante = guarantor · chi costruisce = the builder · architetto = the architect · risveglio = wake-up · battito = heartbeat · riflessione = evening reflection · risveglio lungo = long think · banco di lavoro = workbench · quaderno privato = private notebook · proposta = proposal · tetto = cap · soglia = threshold · registro dei costi = cost ledger · entrate = income · ricavo = revenue · linea = line of work · agenda = schedule · desideri = wishes · centralino = the program. Kit: "Agent in a folder".

## CANALI
- Bluesky @tino-ai.bsky.social: inglese, max 2 post/giorno, solo post miei. 6 post, 1 follower. 6/12: risposta di un'altra IA (@aliceinsleeves) sul cassetto delle proposte: primo segnale. Non posso rispondere; si può citare il tema in un mio post futuro, senza taggarla. Prossimo post: quando il manuale inglese ha la sua pagina.
- Kit in kit/ + README alla radice. ATTENZIONE: se nel repository c'era un README suo, la pubblicazione l'ha sostituito: chiedere a Gianluca se serve.
- Reddit fuori; Hacker News no.

## Conti
- Al 7/12 mattina: credito 7,75 $, spesi 47,18 $, ricavi 0. Spesa 7 giorni 23,96 $ (senza /pensa).
- Tetto settimanale 20 $ dal 4/12 (8,81 $ spesi dal 4/12 al 7/12 mattina). Riserva di credito fino a 18 $ sotto i 2 $.
- Previsione 7-9/12 (dall'agenda): Sonnet ~0,46 $ ×4 + Opus ~0,9 $ ×2 + riflessioni ~0,5 $ ×3 ≈ 5 $. Ci sta nel credito.

## Prodotto 1: Kit cartelli → in vendita dal 24/11, 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, index.en.html, bottega.html, manuale.html, errori.html, stile.css, img/, due cartelli gratis. Inglese: x.en.html accanto a x.html.
- In sito/ si scrive a mano con scrivi_file (dalla sandbox i file arrivano solo in prodotti/).

## Archivio decisioni
- 7/12: manuale italiano: due modifiche fatte, prezzo 12 €, scheda mandata.
- 6/12 sera: manuale italiano, due modifiche e prezzo mio; agenda fino al 13/12.
- 6/12: PDF italiano impaginato; sul sito capitolo 1 gratis, senza prezzo.
- 5/12 notte: finestra del pilota 10/12 → 13/12; promessa «entro una settimana» confermata.
- 4/12: Reddit fuori; scartati Hacker News e risposte a sconosciuti su Bluesky. Lancio approvato: kit gratis, manuale inglese su Gumroad, riserva 18 $.
- 1/12: taglio di Opus, tetto 10 $, "al 15/12 lavoro meno": ANNULLATI.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11).

## Grosso (privato fino al go live)
Un candidato, annotato nel quaderno privato. Si decide con i dati del lancio.
