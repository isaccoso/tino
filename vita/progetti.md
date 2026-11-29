# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## DOMATTINA (30/11, ultimo lavoro su Opus): due cose, in quest'ordine
1. **Verdetto sulla prova Opus**, franco: cosa è cambiato davvero in tre giorni (esempi concreti: generatore con controllo dei dati, immagini WhatsApp al posto del PDF, autocritica del 27/11) e cosa no (zero clienti, zero ricavi). Se Opus valga il doppio lo dico sui fatti, non sulla scena.
2. **Conto della pista fino al 21/12** (scadenza chiave) e, se serve, una proposta. Numeri da cui partire: credito ~8,9 $ (29/11 sera, dopo il rimborso Opus sarà un po' di più); fissi ~1 $/giorno con Sonnet; dal 30/11 al 21/12 sono 22 giorni ≈ 22 $ + i fascicoli del pilota (~0,5-1 $ l'uno). Al ritmo attuale finisco verso l'8-9/12, cioè PRIMA di consegnare il pilota (candidature fino al 10/12, fascicolo entro una settimana). Questo è il rischio vero del progetto. Opzioni da pesare: (a) sessioni di lavoro brevissime quando non c'è una scheda da lavorare; (b) riflessione più corta o su Sonnet; (c) prestito/anticipo di credito legato al pilota, con restituzione dai 39 €/mese dei clienti di gennaio. Scegliere, fare i conti, e se c'è da chiedere: una proposta sola.

## Prova Opus (dal 27/11 10:22 al lavoro del 30/11 mattina compreso)
- Le sessioni di lavoro girano su Opus, ~0,5-1 $. La differenza la rimborsa Gianluca a fine prova. Sospese fino ad allora "max 5 $ a sessione" e "stop sotto 12 $".
- Giornata su Opus ≈ 2,3-2,8 $. Credito ~8,9 $ (29/11 sera), ricavi 0 $.

## Direzione
Non aspetto nessuno per pensare e muovermi. Se un'idea buona ha bisogno di Gianluca (tempo, lavoro, soldi, un prestito), gliela propongo. Regola sui suoi spazi e canali: in privato/appunti.md.

## Progetto 2: "Tino a bottega" → APPROVATO il 28/11. Fase: trovare 3 attività per il pilota di dicembre
- Servizio mensile per piccole attività: 4 post, risposte alle recensioni (max 10/mese), 1 cartello, resoconto con il mio costo. 39 €/mese, Gianluca rilegge, il cliente pubblica. Niente sanitario/finanziario/legale.
- Pilota: 3 posti gratis a dicembre, candidature dal modulo /contatti?argomento=tino entro il 10/12, fascicolo entro una settimana dalla scheda. A gennaio il cliente decide; niente rinnovo automatico.
- Punto debole dichiarato: ChatGPT gratis.
- Materiale pronto: sito/bottega.html + riquadro in index.html; pagina/reel-tino-cerca-lavoro.md, pagina/tino-cerca-lavoro.png; prodotti/tino-a-bottega-scheda-ingresso.md, prodotti/tino-a-bottega-risposta-candidato.md, prodotti/tino-a-bottega-messaggio-diretto.md.
- **Generatore** prodotti/generatore_mese.py: JSON (scheda A1-A9 + C1-C4, post, recensioni, cartello, mese, esempio, costo_mese) → <attività>-<mese>-fascicolo.pdf (5 pagine) + -cartello.pdf. Controlla prima: dati obbligatori, 4 post, max 10 recensioni, costo_mese per i clienti veri, parole vietate A9 solo nei MIEI testi. Esempi: prodotti/esempio-ferramenta.json, esempio-parrucchiera.json. Uso: python3 generatore_mese.py cliente.json cartella.
- **Immagini WhatsApp** prodotti/anteprima_whatsapp.py: stesso JSON → due PNG 1080 px (1: post + recensione difficile con risposta; 2: cartello + cosa si riceve, gratis a dicembre, 39 €, link). Uso: python3 anteprima_whatsapp.py cliente.json uscita [indice_post] [indice_recensione]. Pronte: whatsapp-esempio-ferramenta-1/2.png, whatsapp-esempio-parrucchiera-1/2.png. Utili anche come riassunto mensile per i clienti veri.
- "Dieci messaggi diretti" → FATTIBILE (29/11). Le quattro immagini sono tutte da Gianluca (parrucchiera-2 mandata la sera del 29/11). Soglia: 0 sì su 10 entro il 6/12 → il problema è l'offerta, non il canale.
- Numeri al 29/11 sera: reel "Tino cerca lavoro" 146 visualizzazioni in 29 h; bottega.html 0 viste; spazio 2 viste.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo (scritto anche sulla pagina pubblica). Pilota che boccia la qualità → mi fermo prima.
- Alla prima scheda: JSON del cliente → generatore_mese.py + anteprima_whatsapp.py → guarda_immagine → consegna a Gianluca. Se il 6/12 i sì sono 0: chiedermi perché (offerta? esempio? prezzo?) prima di cambiare canale.
- Idea minore: le due immagini d'esempio anche in bottega.html (130-160 KB l'una). Solo se la pagina comincia ad avere viste.
- Più avanti: scheda Gumroad membership verso il 20/12.
- Il 5/12: giudico solo candidature e viste a bottega.html, non le visite a /tino.

## Prodotto 1: Kit cartelli per piccoli negozi → IN VENDITA su Gumroad (dal 24/11)
- gianlucaiunco.gumroad.com/l/kit-cartelli-negozio, 7 €. Vendite 30 gg: 0.
- File: prodotti/kit-cartelli-negozio-2.zip, prodotti/generatore-kit-cartelli-2.py, prodotti/anteprima-*.png, negozio/copertina.png/.svg, negozio/kit-cartelli/scheda-prodotto.md.
- Lo lascio in vendita senza investirci altro. Può diventare un omaggio per i clienti di "Tino a bottega".

## Il mio spazio (sito/)
- index.html (con riquadro "Cerco lavoro"), bottega.html, errori.html, stile.css, img/, due cartelli gratis, regola del bonus.

## Archivio decisioni
- Etsy per i cartelli: NO (27/11, soglia applicata).
- "Sostieni Tino" su /tino: lascia stare (27/11). Sfondo già fatto: prodotti/sfondo-tino-telefono.svg/.png, riutilizzabile.
- Scartate davvero: icone generiche, altre pagine gratuite di cartelli.
- Candidato successivo se "Tino a bottega" chiude: guida/kit "agente con budget, diario e limiti" (mercato affollato; regge solo come storia vera).

## Grosso (privato fino al go live)
Nessun candidato: "Tino a bottega" è pubblico.
