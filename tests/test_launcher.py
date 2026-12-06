import errno
import io
import json
import os
import runpy
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError


launcher = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'fllm-launch'))
scope = launcher['main'].__globals__
KEY = 'fake-freellmapi-key'
BASE = 'http://127.0.0.1:3001/v1'
MODEL = {'id': 'gpt-test', 'context_length': 131072, 'supported_parameters': ['tools']}


class LauncherTest(unittest.TestCase):
    def test_key_environment_precedes_fl_codex_keyring(self):
        with patch.dict(os.environ, {'FREELLMAPI_API_KEY': KEY}, clear=True), patch('subprocess.run') as run:
            self.assertEqual(launcher['load_key'](), KEY)
        run.assert_not_called()
        with patch.dict(os.environ, clear=True), patch('shutil.which', return_value='secret-tool'), \
             patch('subprocess.run', return_value=subprocess.CompletedProcess([], 0, KEY+'\n')) as run:
            self.assertEqual(launcher['load_key'](), KEY)
        self.assertEqual(run.call_args.args[0],
                         ['secret-tool', 'lookup', 'application', 'freellmapi', 'account', 'default'])

    def test_catalog_filters_for_available_coding_models(self):
        data = {'data': [{'id': 'image-only'}, MODEL, {'id': 'auto'},
                         {'id': 'out-of-quota', 'available': False, 'supported_parameters': ['tools']}]}
        with patch('urllib.request.urlopen', return_value=io.BytesIO(json.dumps(data).encode())) as opened:
            models = launcher['read_models'](BASE, KEY)
        self.assertEqual(list(models), ['auto', MODEL['id']])
        request = opened.call_args.args[0]
        self.assertEqual(request.full_url, BASE+'/models?available=true')
        self.assertEqual(request.unredirected_hdrs['Authorization'], f'Bearer {KEY}')

    def test_autostart_retries_default_gateway_only(self):
        refused = URLError(ConnectionRefusedError(errno.ECONNREFUSED, 'refused'))
        starting = ConnectionResetError(errno.ECONNRESET, 'starting')
        data = io.BytesIO(b'{"data":[{"id":"auto"}]}')
        with patch('urllib.request.urlopen', side_effect=[refused, starting, data]), \
             patch('subprocess.run', return_value=subprocess.CompletedProcess([], 0)) as run, patch('time.sleep'):
            self.assertEqual(list(launcher['read_models'](BASE, KEY)), ['auto'])
        self.assertEqual(run.call_args.args[0], ['systemctl', '--user', 'start', 'freellmapi.service'])
        with patch('urllib.request.urlopen', side_effect=refused), patch('subprocess.run') as run, \
             self.assertRaises(SystemExit):
            launcher['read_models']('https://gateway.example/v1', KEY)
        run.assert_not_called()

    def test_opencode_and_claude_use_selected_model_and_gateway(self):
        for client in ('claude', 'opencode'):
            with self.subTest(client=client), patch.dict(os.environ, {}, clear=True), patch('os.execvpe') as run:
                launcher['launch'](client, MODEL, [], BASE, KEY)
                executable, args, env = run.call_args.args
                self.assertEqual(executable, client)
                self.assertEqual(env['FREELLMAPI_API_KEY'], KEY)
                self.assertNotIn(KEY, args)
                if client == 'claude':
                    self.assertEqual(env['ANTHROPIC_AUTH_TOKEN'], KEY)
                    self.assertEqual(env['ANTHROPIC_BASE_URL'], 'http://127.0.0.1:3001')
                    self.assertEqual(args, ['claude', '--model', MODEL['id']])
                else:
                    self.assertEqual(args, ['opencode', '--model', 'fllm-launch/'+MODEL['id']])
                    self.assertNotIn(KEY, env['OPENCODE_CONFIG_CONTENT'])
                    provider = json.loads(env['OPENCODE_CONFIG_CONTENT'])['provider']['fllm-launch']
                    self.assertEqual(provider['options']['baseURL'], BASE)
                    self.assertIn(MODEL['id'], provider['models'])

    def test_codex_and_pi_remove_temporary_configuration(self):
        for client in ('codex', 'pi'):
            with self.subTest(client=client), patch('subprocess.check_output',
                   return_value='{"models":[{"slug":"template","use_responses_lite":true,'
                                '"tool_mode":"code_mode_only"}]}'), patch('subprocess.call') as run:
                files = []

                def verify(args, env):
                    self.assertEqual(env['FREELLMAPI_API_KEY'], KEY)
                    self.assertNotIn(KEY, args)
                    if client == 'codex':
                        self.assertEqual(args[0], 'fl-codex')
                        self.assertEqual(env['FREELLMAPI_MODEL'], MODEL['id'])
                        setting = next(arg for arg in args if arg.startswith('model_catalog_json='))
                        file = Path(json.loads(setting.split('=', 1)[1]))
                        entry = json.loads(file.read_text())['models'][0]
                        self.assertEqual(entry['slug'], MODEL['id'])
                        self.assertIsNone(entry['tool_mode'])
                        self.assertFalse(entry['use_responses_lite'])
                    else:
                        self.assertEqual(args[0], 'pi')
                        self.assertEqual(args[args.index('--model')+1], MODEL['id'])
                        file = Path(args[args.index('--extension')+1])
                    files.append(file)
                    self.assertNotIn(KEY, file.read_text())
                    return 0

                run.side_effect = verify
                with self.assertRaises(SystemExit) as stopped:
                    launcher['launch'](client, MODEL, [], BASE, KEY)
                self.assertEqual(stopped.exception.code, 0)
                self.assertFalse(files[0].exists())


if __name__ == '__main__':
    unittest.main()
