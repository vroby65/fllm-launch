# Manutenzione di fllm-launch

`fllm-launch` è il launcher Python per il gateway FreeLLMAPI. Recupera la chiave, interroga il catalogo dei modelli utilizzabili, apre i menu modello e harness e avvia il client nella directory corrente. Il README documenta uso e dipendenze.

- Cerca `FREELLMAPI_API_KEY` prima della voce Secret Service condivisa con `fl-codex`. Passa la chiave ai client nell’ambiente. Evita credenziali su file, negli argomenti o nei log.
- Avvia `freellmapi.service` solo se l’endpoint predefinito rifiuta la connessione. Mantieni il gateway in esecuzione dopo l’uscita del client.
- Mostra `auto` e i modelli disponibili che dichiarano supporto ai tool. Il catalogo autenticato fornisce disponibilità, senza un saldo unico.
- Usa configurazione per sessione. Conserva i file temporanei di Codex e Pi per la durata del client e rimuovili all’uscita.

Verifiche dalla directory del progetto.

```bash
python3 -B -m unittest discover -s tests -v
./fllm-launch --help
```

In un terminale con `fzf`, verifica il catalogo e seleziona un modello di prova. Controlla che l’harness riceva il modello e mantenga la directory corrente. Aggiorna questa guida e il README se cambiano configurazione, flusso o verifiche.
