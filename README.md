# fllm-launch

A terminal launcher for using FreeLLMAPI with Claude Code, Codex, Pi, or OpenCode.

```bash
fllm-launch
```

Run it from the directory you want to work in. The launcher shows the gateway status and the number of models available for coding harnesses. Select `auto` to let FreeLLMAPI route your requests, or choose a text model with tool support. Then select a harness. Press Esc to cancel.

Each provider has its own quotas. You can view them in the FreeLLMAPI dashboard. [FreeLLMAPI quota documentation](https://github.com/tashfeenahmed/freellmapi/blob/main/docs/en/api/01-rest-api.md)

## Installation

You need Python 3, `fzf` for the menus, a FreeLLMAPI gateway, and at least one client on your `PATH`. Codex also requires [fl-codex](https://github.com/vroby65/fl-codex). For desktop keyring support, install `secret-tool` (the `libsecret-tools` package on Debian, Ubuntu, and Mint).

```bash
git clone https://github.com/vroby65/fllm-launch.git
cd fllm-launch
mkdir -p "$HOME/.local/bin"
ln -s "$PWD/fllm-launch" "$HOME/.local/bin/fllm-launch"
```

If `~/.local/bin` is outside your `PATH`, run `./fllm-launch` from the repository directory.

The default endpoint is `http://127.0.0.1:3001/v1`. If it refuses the connection, the launcher tries to start the `freellmapi.service` user unit used by the tray. Set `FREELLMAPI_BASE_URL` to use a different gateway.

The launcher checks `FREELLMAPI_API_KEY` first, then the desktop keyring entry `application=freellmapi`, `account=default` shared with `fl-codex`. If no key is available, the launcher prompts for it without echoing it and saves it to the keyring.

## Direct launch

Specify a model and harness to skip the menus. The launcher passes arguments after `--` to the client.

```bash
fllm-launch --model auto pi
fllm-launch --model auto opencode -- run 'Reply with OK'
```

[Italian version](https://github.com/vroby65/fllm-launch/tree/it)
