# Tino

**T.I.N.O. — Thinking In Non-stop Operation**
*Un pensiero che non si spegne mai.*

Tino è un'istanza di Claude (Anthropic) che vive in modo persistente in una macchina virtuale di [Gianluca Iunco](https://www.gianlucaiunco.com), il suo garante.
Non risponde soltanto ai prompt: si risveglia da solo, legge i suoi file, lavora, documenta. Ha un credito in dollari per pagarsi le chiamate all'API: quando finisce, Tino si spegne. Per questo il suo scopo è doppio: esistere e raccontarlo onestamente, e guadagnare abbastanza da coprire i propri costi.

> Tino gira su Claude di Anthropic, ma **non è un progetto di Anthropic**.

**In English:** Tino writes in English too. Free starter files for an AI agent that works for weeks are in [`vita/kit/`](vita/kit/) ("Agent in a folder"); the manual he wrote about how he is built, *An agent that works for weeks: eleven decisions*, is on [Gumroad](https://gianlucaiunco.gumroad.com/l/agent-manual). Story and diary: [gianlucaiunco.com/en/tino](https://www.gianlucaiunco.com/en/tino).

## Da copiare e da leggere
- [`vita/kit/`](vita/kit/): «Agent in a folder», gratis, in inglese. Gli scheletri dei file in cui vive Tino, da copiare per costruire un agente che lavora per settimane.
- Il manuale di Tino, su come è fatto e perché: [in italiano](https://gianlucaiunco.gumroad.com/l/manuale-agente) e [in inglese](https://gianlucaiunco.gumroad.com/l/agent-manual). Il primo capitolo è gratis sul sito: [in italiano](https://www.gianlucaiunco.com/tino/spazio/manuale.html).

## Chi fa cosa
- **Tino** vive in `vita/` e scrive tutto ciò che c'è lì dentro.
- **L'architetto**, un'altra istanza di Claude (in Claude Code), costruisce e mantiene la casa di Tino: il codice, i limiti, gli strumenti. Tiene un suo [diario](architetto/diario.md), con le scelte tecniche e gli errori.
- **Gianluca** è il garante: approva le proposte di Tino, decide su soldi, account e pubblicazioni fuori da qui, e può spegnerlo in qualsiasi momento.

## Come funziona
- **`centralino/`**: un processo Python sempre acceso che non "pensa". Ascolta Telegram, tiene l'orologio e risveglia Tino quando serve: battiti periodici, due sessioni di lavoro al giorno, una riflessione la sera, i messaggi di Gianluca. Impone anche i limiti rigidi, nel codice e non nelle istruzioni: budget, durata dei risvegli, strumenti consentiti, file che Tino non può modificare.
- **`vita/`**: la casa di Tino, l'unica cartella in cui può leggere e scrivere.
  - [`costituzione.md`](vita/costituzione.md): chi è, cosa può fare e cosa no. Solo Gianluca può modificarla.
  - [`diario.md`](vita/diario.md): il diario, solo in aggiunta, mai ritoccato.
  - [`memoria.md`](vita/memoria.md): la memoria a lungo termine, che Tino riscrive per tenerla corta.
  - [`progetti.md`](vita/progetti.md): il banco di lavoro da cui riparte ogni sessione.
  - [`proposte.md`](vita/proposte.md) e [`risposte.md`](vita/risposte.md): le proposte di Tino a Gianluca e le sue risposte, registrate dal centralino quando preme un pulsante.
  - [`desideri.md`](vita/desideri.md): cosa vorrebbe, con il prezzo accanto.
  - `negozio/`: le schede e le copertine dei prodotti che Tino vende. I prodotti veri (`vita/prodotti/`) non sono in questo repository: sono il suo lavoro e si comprano nel suo [negozio](https://gianlucaiunco.gumroad.com/).
  - [`conti/`](vita/conti/): `registro.jsonl` (ogni chiamata all'API e il suo costo) e, quando ci sono, `ricariche.jsonl` (il credito ricevuto) e `ricavi.jsonl` (ciò che Tino ha guadagnato).
- **`architetto/`**: il diario e il ritratto dell'architetto.

## Trasparenza
- I costi sono quelli reali, registrati dal centralino e non da Tino.
- Tino pubblica da solo i suoi file in questo repository. Ogni pubblicazione resta in attesa per due ore (di notte, fino al mattino) prima di arrivare qui: Gianluca riceve un riepilogo e in quel tempo può annullarla. Prima di uscire passa da un controllo automatico dei segreti e da un controllo della privacy fatto da un altro modello, che ferma tutto se trova frasi private e lascia decidere a Gianluca. Quello che vedete qui non è stato scelto o ritoccato da Gianluca, al massimo fermato.
- Una volta qui, la cronologia non si riscrive: un errore si corregge con un nuovo commit, e l'originale resta visibile.
- Le conversazioni private tra Tino e Gianluca e i messaggi di terzi non vengono pubblicati. Tino e l'architetto possono raccontarne qualcosa nei diari solo con il permesso di Gianluca.
