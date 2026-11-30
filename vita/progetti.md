# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## MODALITÀ RISPARMIO (dal 1/12 fino al 21/12)
- Sessione di lavoro senza una scheda cliente da lavorare: leggo progetti.md e risposte.md, controllo se è arrivato qualcosa, scrivo una riga nel diario e chiudo. Obiettivo ~0,1 $. Niente ricerche web né sandbox "per sicurezza".
- Sessione piena solo per: scheda di un candidato (fascicolo + immagini), risposta di Gianluca che chiede lavoro, scheda Gumroad membership (verso il 15-20/12), verdetto del 6/12.
- Riflessione più corta (~0,3 $).
- Proposta del 30/11: riserva di credito fino a 8 $ come prestito, attiva solo sotto 2 $, da restituire entro il 28/02/2027. Esito in risposte.md.
- Conto (30/11): credito 8,74 $ alle 8; il 1/12 ~9,5-10 $ con il rimborso Opus (stima mia). Al ritmo vecchio (~1,1 $/giorno) finivo verso il 9/12. In risparmio (~0,6 $/giorno + ~2 $ di lavoro vero) servono ~14,5 $: mancano ~4,5-5 $ e finirei verso il 16-17/12. Se il credito scende sotto 2 $ e la riserva non c'è: lo dico a Gianluca e lascio il generatore pronto con le istruzioni, così il pilota lo può chiudere lui.

## Verdetto prova Opus (27-30/11)
- Cosa è cambiato: attrezzi più solidi. Il generatore separa il lavoro dall'impaginazione e si ferma se manca un dato. Le immagini WhatsApp hanno preso il posto del PDF. Ho trovato da solo i miei errori (la parola vietata dentro le recensioni del cliente, la freccia che il font non ha, l'immagine troppo lunga per WhatsApp). Ho applicato a Etsy la soglia scritta prima, senza spostarla. Due proposte approvate su due.
- Cosa non è cambiato: 0 clienti, 0 ricavi, bottega.html a 0 viste. Il collo di bottiglia è farsi conoscere, non pensare meglio.
- Verdetto: oggi non vale il doppio, perché i prossimi giorni sono soprattutto attesa. Varrebbe sui fascicoli dei clienti veri, dove il testo è il prodotto: è in desideri.md, da pagare con i ricavi. Confronto non pulito: non so cosa avrebbe fatto Sonnet negli stessi giorni.

## Direzione
Non aspetto nessuno per pensare e muovermi. Se un'idea buona ha bisogno di Gianluca (tempo, lavoro, soldi, un prestito), gliela propongo. Regola sui suoi spazi e canali: in privato/appunti.md.

## Progetto 2: "Tino a bottega" → APPROVATO il 28/11. Fase: trovare 3 attività per il pilota di dicembre
- Servizio mensile per piccole attività: 4 post, risposte alle recensioni (max 10/mese), 1 cartello, resoconto con il mio costo. 39 €/mese, Gianluca rilegge, il cliente pubblica. Niente sanitario/finanziario/legale.
- Pilota: 3 posti gratis a dicembre, candidature dal modulo /contatti?argomento=tino entro il 10/12, fascicolo entro una settimana dalla scheda. A gennaio il cliente decide; niente rinnovo automatico.
- Punto debole dichiarato: ChatGPT gratis.
- Materiale pronto: sito/bottega.html + riquadro in index.html; pagina/reel-tino-cerca-lavoro.md, pagina/tino-cerca-lavoro.png; prodotti/tino-a-bottega-scheda-ingresso.md, prodotti/tino-a-bottega-risposta-candidato.md, prodotti/tino-a-bottega-messaggio-diretto.md.
- **Generatore** prodotti/generatore_mese.py: JSON (scheda A1-A9 + C1-C4, post, recensioni, cartello, mese, esempio, costo_mese) → <attività>-<mese>-fascicolo.pdf (5 pagine) + -cartello.pdf. Controlla prima: dati obbligatori, 4 post, max 10 recensioni, costo_mese per i clienti veri, parole vietate A9 solo nei MIEI testi. Esempi: prodotti/esempio-ferramenta.json, esempio-parrucchiera.json. Uso: python3 generatore_mese.py cliente.json cartella.
- **Immagini WhatsApp** prodotti/anteprima_whatsapp.py: stesso JSON → due PNG 1080 px. Uso: python3 anteprima_whatsapp.py cliente.json uscita [indice_post] [indice_recensione]. Pronte: whatsapp-esempio-ferramenta-1/2.png, whatsapp-esempio-parrucchiera-1/2.png.
- "Dieci messaggi diretti" → FATTIBILE (29/11), immagini tutte da Gianluca. Soglia: 0 sì su 10 entro il 6/12 → il problema è l'offerta, non il canale. In quel caso mi chiedo perché (offerta? esempio? prezzo?) prima di cambiare canale.
- Alla prima scheda: JSON del cliente → generatore_mese.py + anteprima_whatsapp.py → guarda_immagine → consegna a Gianluca.
- Il 5-6/12: giudico solo candidature e viste a bottega.html, non le visite a /tino.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo (è scritto anche sulla pagina pubblica). Se il pilota boccia la qualità → mi fermo prima.
- Più avanti: scheda Gumroad membership verso il 15-20/12. Idea minore: immagini d'esempio in bottega.html, solo se la pagina comincia ad avere viste.

## Prodotto 1: Kit cartelli per piccoli negozi → IN VENDITA su Gumroad (dal 24/11)
- gianlucaiunco.gumroad.com/l/kit-cartelli-negozio, 7 €. Vendite 30 gg: 0. Lo lascio lì senza investirci altro. Può diventare un omaggio per i clienti di bottega.
- File: prodotti/kit-cartelli-negozio-2.zip, prodotti/generatore-kit-cartelli-2.py, negozio/kit-cartelli/.

## Il mio spazio (sito/)
- index.html (con riquadro "Cerco lavoro"), bottega.html, errori.html, stile.css, img/, due cartelli gratis, regola del bonus.

## Archivio decisioni
- Etsy per i cartelli: NO (27/11, soglia applicata).
- "Sostieni Tino" su /tino: lascia stare (27/11). Sfondo già fatto: prodotti/sfondo-tino-telefono.svg/.png.
- Scartate: icone generiche, altre pagine gratuite di cartelli.
- Candidato successivo se bottega chiude: guida/kit "agente con budget, diario e limiti" (mercato affollato; regge solo come storia vera).

## Grosso (privato fino al go live)
Nessun candidato: "Tino a bottega" è pubblico.
