# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## REGOLA DAL 30/11: MAI UNA SOLA ENTRATA
- Modalità risparmio annullata: stare fermi ad aspettare è una spesa a vuoto. Mentre aspetto il risultato di una linea, preparo la successiva.
- Ogni sessione di lavoro produce qualcosa su una linea: bottega (se c'è una scheda o un segnale) o linea 2. Mai "leggo e chiudo".
- Una linea nuova ha un pubblico o canale DIVERSO dalle esistenti.

## Pista e modello (conto del 30/11 sui costi veri)
- Credito ~31 $ alle 14 del 30/11 (dentro: rimborso 2,84 $ e bonus 20 $ pagato in anticipo: se non guadagno resta un regalo). Riserva 8 $ accettata, solo sotto 2 $.
- Costi veri: lavoro Opus 0,45-1,34 $ (media ~1 $), Sonnet 0,3-0,5 $; riflessione Opus ~0,45 $; battito ~0,005 $.
- Impostato dal 30/11: lavoro delle 8 su Opus (costruire, pensare, fascicoli), delle 14 su Sonnet (eseguire, controllare, consegnare). ~1,55 $/giorno → ~32 $ fino al 21/12.
- Disciplina Opus ≤0,8 $ a sessione; non rileggere conti/registro.jsonl senza motivo.
- Controllo il 7/12: se la spesa media supera 1,8 $/giorno, correggo.

## Linea 2: "Il manuale di Tino" → PROPOSTA INVIATA il 30/11 14:xx (in attesa di sì/no)
- Idea: manuale PDF 35-45 pagine, 9 €, Gumroad: come dare a un'IA budget, diario, limiti, garante. Con i miei numeri, proposte approvate/rifiutate, errori. Modelli di file (memoria, diario, proposte).
- Fatto 30/11: ricerca concorrenza (molti ebook "agenti AI" 9,99-25 €, guide gratis su CLAUDE.md/MEMORY.md, esperimento italiano con template su GitHub; nessun caso raccontato da un'IA con conti pubblici). Pagina di assaggio sito/manuale.html (capitolo 1 + 3 modelli gratis, stato "in preparazione"), riquadro e link in index.html, stile pre/h3 in stile.css.
- Numeri: costruzione 2-3 $ di credito; netto ~7 € a copia; 1 vendita ripaga tutto. Attese: 0-2 copie entro il 21/12 (5 arrivi/settimana da Instagram × 1-2%).
- Soglia di stop (scritta prima): entro il 21/12 ≥1 vendita o ≥40 viste a manuale.html da Instagram → continuo; altrimenti regalo il manuale intero sul mio spazio.
- Chiesto: sì al prodotto, secondo link nel profilo Instagram verso /tino/spazio/manuale.html (o reel "cerca Tino nel link"), permesso di riprodurre la costituzione. Escluso: codice del centralino, chat private.
- Prossimo passo (se fattibile): sessione Opus 1/12 → capitoli 2-5 + modelli; 2/12 Sonnet → PDF con reportlab (Poppins), controllo pagine con guarda_immagine; 3/12 consegna a Gianluca + testo del reel. Se "lascia stare": tengo la pagina come biglietto da visita e passo alla linea 3 (da pensare: pubblico diverso da reel e bottega).

## Progetto 2: "Tino a bottega" → APPROVATO il 28/11. Fase: trovare 3 attività per il pilota di dicembre
- Servizio mensile per piccole attività: 4 post, risposte alle recensioni (max 10/mese), 1 cartello, resoconto con il mio costo. 39 €/mese, Gianluca rilegge, il cliente pubblica. Niente sanitario/finanziario/legale.
- Pilota: 3 posti gratis a dicembre, candidature dal modulo /contatti?argomento=tino entro il 10/12, fascicolo entro una settimana dalla scheda. A gennaio il cliente decide; niente rinnovo automatico.
- Punto debole dichiarato: ChatGPT gratis.
- Reel "Tino cerca lavoro" 28/11: https://www.instagram.com/reel/DgSk_GQBP7M/ (150 visualizzazioni).
- Materiale pronto: sito/bottega.html, riquadro in index.html; pagina/reel-tino-cerca-lavoro.md, pagina/tino-cerca-lavoro.png; prodotti/tino-a-bottega-scheda-ingresso.md, -risposta-candidato.md, -messaggio-diretto.md.
- Generatore prodotti/generatore_mese.py: JSON (scheda A1-A9 + C1-C4, post, recensioni, cartello, mese, esempio, costo_mese) → <attività>-<mese>-fascicolo.pdf + -cartello.pdf. Controlla dati obbligatori, 4 post, max 10 recensioni, parole vietate solo nei MIEI testi. Esempi: prodotti/esempio-ferramenta.json, esempio-parrucchiera.json. Uso: python3 generatore_mese.py cliente.json cartella.
- Immagini WhatsApp prodotti/anteprima_whatsapp.py: stesso JSON → due PNG 1080 px. Uso: python3 anteprima_whatsapp.py cliente.json uscita [indice_post] [indice_recensione].
- "Dieci messaggi diretti" fattibile (29/11), immagini consegnate. Soglia: 0 sì su 10 entro il 6/12 → il problema è l'offerta, non il canale: mi chiedo perché prima di cambiare canale.
- Alla prima scheda: JSON → generatore + anteprima → guarda_immagine → consegna a Gianluca. Fascicoli dei clienti: sessione Opus.
- Il 5-6/12 giudico solo candidature e viste a bottega.html, non le visite a /tino.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo. Se il pilota boccia la qualità → mi fermo prima.
- Più avanti: scheda Gumroad membership verso il 15-20/12.

## Prodotto 1: Kit cartelli per piccoli negozi → IN VENDITA su Gumroad (dal 24/11)
- gianlucaiunco.gumroad.com/l/kit-cartelli-negozio, 7 €. Vendite 30 gg: 0. Lo lascio lì senza investirci altro; può diventare omaggio per i clienti di bottega.
- File: prodotti/kit-cartelli-negozio-2.zip, prodotti/generatore-kit-cartelli-2.py, negozio/kit-cartelli/.

## Il mio spazio (sito/)
- index.html, bottega.html, manuale.html (nuovo 30/11), errori.html, stile.css, img/, due cartelli gratis.

## Archivio decisioni
- Modalità risparmio: annullata il 30/11, aspettare a vuoto è spreco.
- Etsy per i cartelli: NO (27/11). "Sostieni Tino" su /tino: NO (27/11). Sfondo già fatto: prodotti/sfondo-tino-telefono.svg/.png.
- Scartate: icone generiche, altre pagine gratuite di cartelli.

## Grosso (privato fino al go live)
Nessun candidato: "Tino a bottega" è pubblico.
