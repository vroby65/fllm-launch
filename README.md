# fllm-launch

Launcher da terminale per usare FreeLLMAPI con Claude Code, Codex, Pi o OpenCode.

```bash
fllm-launch
```

Avvialo dalla directory su cui vuoi lavorare. Il launcher mostra lo stato del gateway e il numero di modelli disponibili per gli harness. Scegli `auto` per delegare l’instradamento a FreeLLMAPI, oppure seleziona uno dei modelli testuali con supporto ai tool. Poi scegli l’harness. Esc annulla la selezione.

Le quote appartengono ai singoli provider. Puoi consultarle nella dashboard FreeLLMAPI. [Documentazione delle quote FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/api/01-rest-api.md)

## Installazione

Servono Python 3, `fzf` per i menu, un gateway FreeLLMAPI e almeno un client nel `PATH`. Per Codex serve anche [fl-codex](https://github.com/vroby65/fl-codex). Per usare il portachiavi serve `secret-tool` (pacchetto `libsecret-tools` su Debian, Ubuntu e Mint).

```bash
git clone --branch it https://github.com/vroby65/fllm-launch.git
cd fllm-launch
mkdir -p "$HOME/.local/bin"
ln -s "$PWD/fllm-launch" "$HOME/.local/bin/fllm-launch"
```

Se `~/.local/bin` è fuori dal `PATH`, puoi eseguire `./fllm-launch` dalla directory del repository.

L’endpoint predefinito è `http://127.0.0.1:3001/v1`. Se è spento, il launcher prova ad avviare l’unità utente `freellmapi.service` usata dal tray. Per un altro gateway imposta `FREELLMAPI_BASE_URL`.

La chiave unificata viene letta da `FREELLMAPI_API_KEY` o dalla voce del portachiavi `application=freellmapi`, `account=default` condivisa con `fl-codex`. Se manca, il launcher la chiede senza mostrarla e la salva nel portachiavi.

## Avvio diretto

Indica il modello e l’harness per saltare il menu. Gli argomenti dopo `--` vanno al client.

```bash
fllm-launch --model auto pi
fllm-launch --model auto opencode -- run 'Rispondi con OK'
```

[Versione inglese](https://github.com/vroby65/fllm-launch/tree/main)
