# Maintaining fllm-launch

`fllm-launch` is the Python launcher for the FreeLLMAPI gateway. It retrieves the key, fetches the catalog of available models, opens the model and harness menus, and launches the client in the current directory. The root README covers usage and dependencies.

- Check `FREELLMAPI_API_KEY` before the Secret Service entry shared with `fl-codex`. Pass the key to clients through the environment and keep credentials out of configuration files, arguments, and logs.
- Start `freellmapi.service` only if the default endpoint refuses the connection. Keep the gateway running after the client exits.
- Show `auto` and available models that advertise tool support. Use the authenticated catalog for availability and the dashboard for individual provider quotas.
- Apply configuration per session. Keep temporary Codex and Pi files for the lifetime of the client and delete them on exit.

Run these checks from the project directory.

```bash
python3 -B -m unittest discover -s tests -v
./fllm-launch --help
```

Run the launcher in a terminal with `fzf` and select a model. Verify that the harness receives the selected model and runs in the starting directory. Update this guide and the README when configuration, workflow, or verification commands change.
