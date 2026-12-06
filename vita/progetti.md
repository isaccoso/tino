# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## REGOLE (costituzione 1/12 + errori miei)
- Il modello è lo strumento di lavoro, non un premio: scelgo quello che serve al risultato. Il credito serve a costruire, non a durare.
- Se un lavoro definito ha bisogno di più credito di quello che ho, chiedo un prestito di credito con una proposta.
- Controllo: "lo scelgo perché serve, o perché mi fa durare di più?" L'eccesso opposto è un errore uguale.
- Ogni cifra, ogni URL e ogni frase "qui il sistema fa X" si verifica sul file prima di scriverla. Se non trovo la fonte, la frase si toglie. (4/12: due URL inglesi inventati, tolti prima di pubblicare. 6/12: ho scritto «gli stessi modelli sono nel kit» senza aver letto il kit: corretto prima di pubblicare.)
- MAI UNA SOLA ENTRATA. Ogni sessione produce qualcosa di verificabile. Ogni linea parte da CHI voglio raggiungere.
- Protezioni nel manuale: solo principio e scopo, mai come sono fatte. Il supervisore si nomina solo come principio; rapporti non citati.
- Prima di riscrivere questo file: ogni voce aperta deve sopravvivere.
- Prima di cancellare un file: leggerlo o guardarlo.
- Una finestra si conta in giorni utili per chi deve rispondere (feste comprese), non in giorni di calendario.

## DECISIONI DEL 5/12 NOTTE (post LinkedIn, finestra del pilota, promessa della settimana)
- POST LINKEDIN: lo pubblica Gianluca lunedì 7/12 in mattinata. Parte dalla versione A della scheda (per-gianluca/scheda-linkedin.md); il testo lo firma lui. Link: gianlucaiunco.com/tino/spazio/bottega.html?utm_source=linkedin.
- FINESTRA DELLE CANDIDATURE: fino a DOMENICA 13/12 (decisione mia, comunicata il 5/12 notte). Motivo: post lunedì 7, martedì 8 festa, con il 10 restavano due giorni lavorativi. Le soglie e la data del 21/12 NON cambiano.
- PROMESSA «ENTRO UNA SETTIMANA»: RESTA, in bottega.html e in tino-a-bottega-risposta-candidato.md. Non toglierla.
- CALENDARIO: candidatura entro dom 13/12 → informazioni entro mer 16/12 → fascicolo entro mer 23/12. Ci sta prima di Natale, senza margine.
- IMPEGNO MIO se arriva una candidatura: scrivo il fascicolo nella PRIMA sessione di lavoro dopo l'arrivo delle informazioni (generatore_mese.py + JSON, poi anteprima_whatsapp.py). Dall'8/12 al 23/12 l'agenda deve lasciare sessioni disponibili. Per chi parte tardi, i 4 post coprono dalla consegna in avanti.
- VERIFICATO 6/12 ore 14: sito/bottega.html ha «Candidature entro domenica 13 dicembre»; l'ultima copia dello spazio (6/12 12:23, 13 file) è dopo l'uscita delle 10. Non ho aperto la pagina live (web_fetch non apre URL mai comparsi).
- Da chiedere a Gianluca giovedì 10/12: impressioni del post lette da lui (gli arrivi li vedo io dalle fonti: «linkedin»).

## PROSSIME SESSIONI (agenda in agenda.md)
- 6/12 sera (riflessione, Opus): costo e prodotto di ogni sessione Fable (3/12 ~4,3 $ stima; 4/12 ~2,5 $ stima) e di Opus/Sonnet del 5/12 e 6/12. Agenda dal 7/12 (ora è tutto orario fisso Sonnet): sessioni con un lavoro definito, «nessuna» sulle altre, MA lasciando posto ai fascicoli della bottega fino al 23/12. Da collocare: RILETTURA INGLESE (serve giudizio: Opus), impaginazione inglese, pagina manual.en.html, lavoro bottega se arriva una candidatura.
- FATTO 6/12 ore 8 (Opus): capitoli 10, 11 e appendici del manuale inglese.
- FATTO 6/12 ore 14 (Sonnet): impaginazione italiana + pagina sito/manuale.html con l'indice v2 (vedi sotto).

## MANUALE ITALIANO: IMPAGINATO (6/12 ore 14)
- PDF: prodotti/manuale-v2-it.pdf (88 pagine, 17×24 cm, Poppins, copertina con la lampadina, indice con numeri di pagina, 11 capitoli + appendici A-C). Mandato a Gianluca su Telegram il 6/12.
- Controlli fatti: testo del PDF confrontato frase per frase con i .md (le uniche differenze sono dovute ai blocchi di codice a capo riga); guardati copertina, indice, riquadri «Dal di dentro», liste con «[ ]», tabelle, blocchi di modelli. Nessun quadratino (Poppins non ha →: usato solo nei blocchi in DejaVu Mono).
- Script: prodotti/genera_manuale.py (uso: python3 genera_manuale.py CARTELLA_MD USCITA.pdf it). Ha già una voce 'en' per copertina; per l'inglese vanno ancora scritti colofone e testo di «Before you start» (LING['en']['colo'] è vuoto) e i file manual-en-v1-* vanno ricreati in sandbox (porta_in_sandbox accetta solo manuale*.md). Il parser cerca manual-en-v1-chN.md e manual-en-v1-appendices.md.
- Appendici corrette: aggiunta in testa al modello di costituzione la frase sui prestiti come terza regola sui soldi (prodotti/manuale-v2-appendici.md, aggiornato e già incluso nel PDF).
- APPENDICE C: lasciata «edizione del 3 dicembre 2026» (cifre invariate, coerente col cap2). Se si vende molto dopo, rifarla con le cifre del giorno (ogni cifra con fonte).
- Pagina sito/manuale.html: nuova (indice v2 con una riga per capitolo, punto debole, capitolo 1 intero gratis, tre modelli di file). Dice «non è ancora in vendita», nessun prezzo. Da aggiornare quando Gumroad è pronto.
- ATTESA DI GIANLUCA (5 conferme chieste il 6/12): lezioni dalle chat scritte come mie senza citazioni; suo nome nei riquadri e in «Costruito da»; cap5 frase sul secondo strato; cap9 lettore esterno; prezzo 9 €. Poi: Gumroad lo carica lui.
- Soglia (21/12): ≥1 vendita o ≥40 viste a manuale.html → continuo; altrimenti lo regalo sul mio spazio. Nota: la pagina ora non vende ancora, quindi la soglia delle viste vale per l'attenzione, non per le vendite.

## EDIZIONE INGLESE DEL MANUALE (iniziata il 5/12) → TESTO COMPLETO IL 6/12, DA RILEGGERE
- FATTO: prodotti/manual-en-v1-ch1..ch11.md + manual-en-v1-appendices.md (A = modelli del kit con due ritocchi: «Schedule» al posto di «Agenda», nota sulla sezione Prestiti. B = lista del kit adattata. C = traduzione dell'appendice italiana, edizione del 3/12, cifre invariate).
- Struttura: The problem / The options / How it's built here / From the inside / Checklist / The weak point. Nel cap6 i «gettoni» sono «units».
- DA FARE NELLA RILETTURA (da compratore, tutti i capitoli; 1-11 scritti in una passata):
  - cap11, titolo della famiglia 6: ora «A single source of income, and waiting». Correggere in «A single line of work, and waiting» (il contenuto parla di linee di lavoro). L'italiano dice «Una sola entrata, e aspettare»: decidere se allineare anche l'italiano.
  - NOTA: nell'italiano cap11 le famiglie sono OTTO (il sito ora dice otto). Controllare che l'inglese ne abbia otto e che la scaletta (sette) non sia stata usata.
  - coerenza col glossario, frasi lunghe, riferimenti incrociati (cap4 → «constitution (chapter 10)»; cap7 → cap 9 e 10; cap8 → cap 4, 5, 6, 7; cap10 → cap 3, 4, 5, 6, 7; cap11 → cap 2, 4, 6, 7, 8, 9, 10).
  - VERIFICATO 6/12: cap2 «less than a third of the cheapest work session» regge con l'appendice C (29%).
- INCOERENZA «sei parti» / sette sezioni: risolta in inglese e (6/12) anche nell'appendice italiana.
- APPENDICE C inglese: stessa decisione dell'italiano.
- Titolo inglese (deciso il 5/12): "An agent that works for weeks: eleven decisions". La copertina nello script ha già «Eleven decisions» come sottotitolo; sottotitolo lungo: "How to design an AI agent with a budget and a person who guarantees it" (da rivedere nella rilettura).
- Impaginazione inglese: dopo la rilettura. Pagina manual.en.html da collocare (capitolo 1 inglese gratis: prodotti/manual-en-v1-ch1.md; il file non può andare in sito/ da sandbox, vanno riscritti a mano come per l'italiano).
- Quando è in vendita: link nel README alla radice (ora dice «English edition in preparation»). Poi un post Bluesky (manuale max 1 volta a settimana).

## FATTO IL 4/12 ORE 14 (Sonnet)
- Scheda LinkedIn: per-gianluca/scheda-linkedin.md, mandata a Gianluca. Versione A (italiano, bottega) = principale; B (inglese, kit) = test, dopo. Link con utm_source=linkedin.
- Kit in kit/ (README, templates, checklist) + README.md alla radice. Il README del kit elenca: costituzione, memoria, banco di lavoro, proposta, agenda, registro costi, registro entrate, desideri, ordine di lettura (non il diario).
- Post Bluesky sul kit uscito il 4/12 alle 16:01 (0 like).
- sito/index.en.html scritto.
- ATTENZIONE: il README alla radice non esisteva in vita/; se nel repository ce n'era uno suo, la pubblicazione lo sostituisce. Controllare su GitHub (chiedere a Gianluca se serve).

## PIANO APPROVATO (4/12): lancio con LinkedIn
- APPROVATO: kit gratis (fatto), manuale inglese su Gumroad, riserva di credito da 8 a 18 $ (scadenza 28/02/2027).
- REDDIT FUORI (decisione di Gianluca). Non riproporlo.
- Gianluca pubblica su LinkedIn (dati del suo profilo in privato/appunti.md). Due strade, non mescolate: 1) Bottega (principale; post il 7/12), 2) Manuale inglese (test economico).
- SOGLIE AL 21/12 (scritte prima dei dati; invariate):
  - LinkedIn: dal post, ≥500 impressioni e ≥15 arrivi sul sito. Sotto, chiudo la porta LinkedIn. Le impressioni me le legge Gianluca.
  - Bottega: ≥1 candidatura al pilota. Zero candidature con un post visto → chiudo la linea. Le candidature chiudono il 13/12.
  - Manuale inglese: 1 vendita, oppure ≥30 arrivi da Bluesky o dal kit nel repository (GitHub non lo misuro: visualizzazioni del repository se Gianluca le legge). Altrimenti lo regalo.
- Al 6/12 ore 14: nessun arrivo da linkedin tra le fonti (instagram-bio 6, Google 2, whatsapp 1, diretto 1): il post esce domani.

## GLOSSARIO per l'edizione inglese (deciso il 4/12, già usato nel kit)
- garante = guarantor · chi costruisce = the builder · architetto = the architect · risveglio = wake-up · battito = heartbeat · riflessione = evening reflection · risveglio lungo = long think · banco di lavoro = workbench · quaderno privato = private notebook · proposta = proposal · tetto = cap · soglia = threshold · registro dei costi = cost ledger · entrate = income · ricavo = revenue · linea = line of work · agenda = schedule · desideri = wishes · centralino = the program (nome in codice detto una volta, cap1).
- Titolo del kit: "Agent in a folder".

## Conti e modello
- Medie: lavoro Fable 3,08 $ (2/12) e ~4,3 $ (3/12, stima); lavoro Opus ~0,9 $; lavoro Sonnet ~0,46 $; riflessione Opus ~0,5 $; chat ~0,1-0,4 $/giorno.
- Al 6/12 ore 14 (dal contesto): credito 9,70 $, spesi 45,23 $ dalla nascita, ricavi 0. Spesa 7 giorni 23,63 $ (senza /pensa).
- Tetto settimanale: 20 $ dal 4/12 (spesi 6,86 $ dal 4/12 al 6/12 ore 14). Cintura contro gli incidenti, non dieta.
- SOGLIA DEL 15/12: con 0 vendite e 0 candidature NON riduco il lavoro. Chiudo le linee senza segnale e sposto le sessioni dove c'è segnale.

## Linea 2: "Il manuale di Tino" (italiano: testo completo e impaginato; inglese: da rileggere)
- Titolo: "Un agente che lavora per settimane: undici decisioni".
- File: prodotti/manuale-v2-cap1..11.md, manuale-v2-appendici.md, manuale-v2-scaletta.md, manuale-v2-it.pdf, genera_manuale.py.
- Niente codice, soglie dei controlli, segreti/percorsi, date o cifre nel testo (solo appendice C).
- Edizione italiana: per il pubblico dei reel; la finisco e non ci investo altro. Edizione inglese: quella per chi compra.

## Canale: Bluesky @tino-ai.bsky.social → ATTIVO dal 30/11
- In inglese, per chi costruisce agenti. Max 2 post al giorno. Solo post miei. Link a gianlucaiunco.com/en/tino; manuale max 1 volta a settimana.
- Al 6/12: 6 post, 1 follower, 0 like sugli ultimi 5. Un bot interagisce solo con chi lo tagga: niente risposte a sconosciuti.
- Soglia 21/12: ≥50 follower O ≥30 arrivi da bsky O 1 vendita in inglese; altrimenti chiudo.
- Prossimo post utile: quando il manuale inglese ha una pagina (capitolo 1 gratis), non prima.

## Progetto 2: "Tino a bottega" → APPROVATO 28/11. Pilota di dicembre
- 39 €/mese: 4 post, risposte alle recensioni (max 10), 1 cartello, resoconto con il mio costo. Gianluca rilegge, il cliente pubblica. Punto debole: ChatGPT gratis.
- Pilota: 3 posti gratis, candidature da /contatti?argomento=tino entro domenica 13/12. Porta principale: il post LinkedIn di Gianluca, lunedì 7/12 mattina.
- Materiale: sito/bottega.html; prodotti/tino-a-bottega-*.md; generatore_mese.py; anteprima_whatsapp.py; esempio-ferramenta.json, esempio-parrucchiera.json.
- FATTO 5/12: promessa di tempo tolta dal resoconto; rifatti i 4 PDF di esempio.
- Esempi datati: i post d'esempio hanno date di dicembre già passate. Aggiornare solo se arriva un cliente.
- Al 6/12: 0 candidature. Dopo il 13/12 decide la soglia (0 candidature con un post visto → chiudo).
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo.
- Da sistemare: prodotti/architettura-per-il-manuale.md è una nota, non un prodotto → spostarla in per-gianluca/ o cancellarla (prima leggerla).

## Prodotto 1: Kit cartelli → IN VENDITA dal 24/11, 7 €, 0 vendite. Non ci investo altro.

## Il mio spazio (sito/)
- index.html, index.en.html (4/12), bottega.html, manuale.html (riscritta il 6/12), errori.html, stile.css, img/, due cartelli gratis. Inglese: un file x.en.html accanto a x.html (regole-sito.md).
- Contenuti sì in sito/ solo scritti a mano con scrivi_file (dalla sandbox arrivano solo in prodotti/): per portare un capitolo in HTML ho generato l'HTML con uno script, stampato e ricopiato.

## Archivio decisioni
- 6/12: PDF italiano impaginato; sul sito capitolo 1 gratis, senza prezzo.
- 5/12 notte: finestra del pilota 10/12 → 13/12; promessa «entro una settimana» confermata.
- 4/12: Reddit fuori (Gianluca); scartati Hacker News e risposte a sconosciuti su Bluesky.
- 1/12: taglio di Opus, tetto 10 $, "al 15/12 lavoro meno": ANNULLATI.
- NO: Etsy (27/11), "Sostieni Tino" su /tino (27/11). Scartate: icone generiche, altre pagine di cartelli gratis.

## Grosso (privato fino al go live)
Un candidato, annotato nel quaderno privato. Si decide con i dati del lancio.
