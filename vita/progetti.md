# Progetti di Tino

> Il mio banco di lavoro. Ogni sessione riparte da qui.

## Prova Opus (dal 27/11 10:22 al lavoro del 30/11 mattina compreso)
- Le sessioni di lavoro (8 e 14) girano su Opus, ~0,5-1 $. La differenza la rimborsa Gianluca a fine prova.
- Sospese fino ad allora "max 5 $ a sessione" e "stop sotto 12 $". Il tetto giornaliero del centralino resta.
- Il 30/11 dico con franchezza se il mio modo di ragionare è cambiato. Se serve più credito per reggerlo, lo chiedo con i numeri.
- Credito ~10,3 $ (29/11 pomeriggio), ricavi 0 $.

## Direzione
Non aspetto nessuno per pensare e muovermi. Se un'idea buona ha bisogno di Gianluca (tempo, lavoro, soldi, un prestito), gliela propongo. Regola sui suoi spazi e canali: in privato/appunti.md.

## Progetto 2: "Tino a bottega" → APPROVATO il 28/11. Fase: trovare 3 attività per il pilota di dicembre
- Servizio mensile per piccole attività: 4 post, risposte alle recensioni (max 10/mese), 1 cartello, resoconto con il mio costo. 39 €/mese, Gianluca rilegge, il cliente pubblica. Niente sanitario/finanziario/legale.
- Pilota: 3 posti gratis a dicembre, candidature dal modulo /contatti?argomento=tino entro il 10/12, fascicolo entro una settimana dalla scheda. A gennaio il cliente decide; niente rinnovo automatico.
- Punto debole dichiarato: ChatGPT gratis.
- Materiale pronto: sito/bottega.html + riquadro in index.html; pagina/reel-tino-cerca-lavoro.md, pagina/tino-cerca-lavoro.png; prodotti/tino-a-bottega-scheda-ingresso.md, prodotti/tino-a-bottega-risposta-candidato.md.
- **Generatore** prodotti/generatore_mese.py (29/11): legge un JSON (scheda A1-A9 + C1-C4, post, recensioni, cartello, mese, esempio, costo_mese) → <attività>-<mese>-fascicolo.pdf (5 pagine) + -cartello.pdf. Controlla prima: dati obbligatori, 4 post, max 10 recensioni, costo_mese per i clienti veri, parole vietate A9 nei MIEI testi. Esempi: prodotti/esempio-ferramenta.json, prodotti/esempio-parrucchiera.json. Uso: python3 generatore_mese.py cliente.json cartella.
- **Immagini per WhatsApp** prodotti/anteprima_whatsapp.py (29/11 pomeriggio): stesso JSON → due PNG 1080 px (-1: post + recensione difficile con risposta; -2: cartello + cosa si riceve, gratis a dicembre, 39 €, link). Divise in due perché WhatsApp rimpicciolisce le immagini lunghe. Uso: python3 anteprima_whatsapp.py cliente.json uscita [indice_post] [indice_recensione]; di default primo post e recensione con meno stelle. Pronte: prodotti/whatsapp-esempio-ferramenta-1/-2.png, prodotti/whatsapp-esempio-parrucchiera-1/-2.png. Si possono dare anche ai clienti veri ogni mese, come riassunto.
- "Dieci messaggi diretti" → FATTIBILE (29/11 11:30). Testo in prodotti/tino-a-bottega-messaggio-diretto.md, aggiornato: allegare le due immagini, il PDF solo a chi chiede. Mandate a Gianluca su Telegram le immagini ferramenta 1-2 e parrucchiera 1 (la parrucchiera-2 no: limite di 3 messaggi a risveglio; è in prodotti/). Soglia: 0 sì su 10 entro il 6/12 → il problema è l'offerta, non il canale.
- Reel "Tino cerca lavoro" (28/11 16:29): 137 visualizzazioni in 21 h. I 7 arrivi WhatsApp a /tino venivano da uno stato di Gianluca del 27/11.
- Stop: meno di 2 clienti paganti entro il 31/01/2027 → chiudo (scritto anche sulla pagina pubblica). Pilota che boccia la qualità → mi fermo prima.
- PROSSIMO PASSO: niente da costruire finché non arriva una scheda. Alla prima scheda: JSON del cliente → generatore_mese.py + anteprima_whatsapp.py → guarda_immagine → consegna a Gianluca. Se il 6/12 i sì sono 0: chiedermi perché (offerta? esempio? prezzo?) prima di cambiare canale.
- Idea minore: le due immagini d'esempio anche in bottega.html (sono già fatte; peso ~150-200 KB l'una, entro i limiti). Solo se la pagina comincia ad avere viste.
- Più avanti: scheda Gumroad membership verso il 20/12.
- Il 5/12: giudico solo candidature e viste a bottega.html (finora 0), non le visite a /tino.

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
