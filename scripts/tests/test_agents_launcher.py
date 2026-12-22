"""Behavior tests for the personal launcher; never invoke a real agent/model."""
import contextlib
import base64
import importlib.util
import io
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    obj = importlib.util.module_from_spec(spec)
    sys.modules[name] = obj
    spec.loader.exec_module(obj)
    return obj


agents = module('personal_agents_test', 'agents.py')
installer = module('personal_agents_installer_test', 'install_agents.py')
sys.modules['agents'] = agents
gui = module('personal_agents_gui_test', 'agents_gui.py')
kimi = module('personal_kimi_test', 'kimi_launcher.py')


class LauncherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='agent-launcher-test-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.project = self.base / 'project with spaces'
        self.project.mkdir()
        (self.project / 'HANDOFF.md').write_text('Isolated test project; no real agent.')
        self.entry = {'name': 'FIXTURE', 'path': '~/' + os.path.relpath(self.project, Path.home()),
                      'purpose': 'Test project', 'group': 'Tests', 'kind': 'project',
                      'default_runtime': 'sol', 'required': ['HANDOFF.md'],
                      'prompt': 'Read HANDOFF.md.'}
        self.config = self.base / 'agents.json'
        self.config.write_text(json.dumps({'version': 1, 'agents': [self.entry]}))
        self.bin = self.base / 'bin'
        self.bin.mkdir()
        self.capture = self.base / 'capture.json'
        fake = ('#!' + sys.executable + '\n'
                'import json,os,sys,time,signal\nfrom pathlib import Path\n'
                'def interrupted(*_): Path(os.environ["CAPTURE"]+".interrupt").write_text("handled")\n'
                'signal.signal(signal.SIGINT,interrupted)\n'
                'Path(os.environ["CAPTURE"]).write_text(json.dumps({"args":sys.argv[1:],"cwd":os.getcwd()}))\n'
                'if os.environ.get("WAIT_FOR_RELEASE"):\n'
                ' end=time.monotonic()+10\n'
                ' while not Path(os.environ["WAIT_FOR_RELEASE"]).exists() and time.monotonic()<end: time.sleep(.02)\n'
                'sys.exit(int(os.environ.get("FAKE_EXIT","0")))\n')
        for name in ('codex', 'claude', 'kimi', 'agy'):
            f = self.bin / name
            f.write_text(fake)
            f.chmod(0o755)
        self.env = dict(os.environ, PATH=str(self.bin) + os.pathsep + os.environ.get('PATH', ''),
                        CAPTURE=str(self.capture), XDG_CACHE_HOME=str(self.base / 'cache'),
                        PYTHONDONTWRITEBYTECODE='1')

    def cli(self, *args, env=None):
        return subprocess.run([sys.executable, str(SCRIPTS / 'agents.py'), '--config', str(self.config), '--same-window', *args],
                              env=env or self.env, text=True, capture_output=True, timeout=15)

    def gui_request(self, **values):
        (self.base / 'context.json').write_text(json.dumps({'config': str(self.config), 'path': self.env['PATH']}))
        request = self.base / (str(time.time_ns()) + '.json')
        request.write_text(json.dumps(dict(name='FIXTURE', runtime='sol', action='new', task=None, **values)), encoding='utf-8-sig')
        return request

    def test_gui_start_does_not_wait_for_inherited_input(self):
        # Model a desktop wrapper that leaves stdin open without sending input.
        # A GUI host must receive EOF independently of that wrapper's lifetime.
        host = self.bin / 'powershell.exe'
        host.write_text('#!' + sys.executable + '\nimport sys\n'
                        'data = sys.stdin.buffer.read()\n'
                        'print("host input bytes:", len(data), flush=True)\n'
                        'sys.exit(23)\n')
        host.chmod(0o755)
        helper = ('import sys\n'
                  'sys.path.insert(0, ' + repr(str(SCRIPTS)) + ')\n'
                  'import agents_gui\n'
                  'from pathlib import Path\n'
                  'agents_gui.windows_path = lambda path: str(path)\n'
                  'sys.exit(agents_gui.start_gui(Path(sys.argv[1])))\n')
        proc = subprocess.Popen([sys.executable, '-c', helper, str(self.config)],
                                env=dict(self.env, WSL_DISTRO_NAME='Fixture'),
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True)
        try:
            try:
                code = proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.fail('GUI startup waited for the desktop wrapper to close stdin')
            out, err = proc.communicate(timeout=5)
            self.assertEqual(code, 23, err)
            self.assertIn('host input bytes: 0', out)
            self.assertFalse(self.capture.exists(), 'No agent should start when opening the GUI')
        finally:
            if proc.stdin and not proc.stdin.closed:
                proc.stdin.close()
                proc.stdin = None
            if proc.poll() is None:
                proc.communicate(timeout=5)

    def test_gui_click_routes_literal_task_and_request_is_single_use(self):
        task = 'Unicode café; $(never-run) "quotes"\nsecond line'
        request = self.gui_request()
        request.write_text(json.dumps(dict(name='FIXTURE', runtime='claude', action='new', task=task)), encoding='utf-8-sig')
        with patch.dict(os.environ, self.env), patch.object(agents, 'open_window', return_value=0) as launch:
            self.assertEqual(gui.launch_request(request), 0)
            self.assertEqual(gui.launch_request(request), 2)
        self.assertEqual(launch.call_count, 1)
        plan = launch.call_args.args[0]
        self.assertEqual(plan.runtime, 'opus')
        self.assertEqual(plan.argv[plan.argv.index('--model') + 1], 'claude-opus-5-6')
        self.assertTrue(plan.argv[-1].endswith(task))
        self.assertTrue(json.loads(request.with_suffix('.result.json').read_text())['ok'])

    def test_gui_revalidates_config_and_returns_errors_without_launch(self):
        request = self.gui_request()
        self.config.write_text('{"version":1,"agents":[]}')
        with patch.dict(os.environ, self.env), patch.object(agents, 'open_window') as launch:
            self.assertEqual(gui.launch_request(request), 2)
        launch.assert_not_called()
        self.assertFalse(json.loads(request.with_suffix('.result.json').read_text())['ok'])

    def test_gui_resume_policy_and_window_failure(self):
        request = self.gui_request()
        request.write_text(json.dumps(dict(name='FIXTURE', runtime='sol', action='resume', task='Do not discard me')))
        with patch.dict(os.environ, self.env), patch.object(agents, 'open_window') as launch:
            self.assertEqual(gui.launch_request(request), 2)
            launch.assert_not_called()
        request = self.gui_request()
        request.write_text(json.dumps(dict(name='FIXTURE', runtime='sol', action='resume', task=None)))
        with patch.dict(os.environ, self.env), patch.object(agents, 'open_window', side_effect=agents.LaunchError('No window')) as launch:
            self.assertEqual(gui.launch_request(request), 2)
        self.assertIn('resume', launch.call_args.args[0].argv)
        self.assertEqual(json.loads(request.with_suffix('.result.json').read_text())['message'], 'No window')

    def test_real_dispatch_preserves_cwd_and_literal_task(self):
        marker = self.base / 'must not exist'
        task = f'Quotes " and apostrophe \' ; $(touch "{marker}") `touch "{marker}"`\nsecond line'
        result = self.cli('fixture', '--sol', '--new', '--task', task)
        self.assertEqual(result.returncode, 0, result.stderr)
        capture = json.loads(self.capture.read_text())
        self.assertEqual(capture['cwd'], str(self.project))
        self.assertIn('gpt-6.1-sol', capture['args'])
        self.assertEqual(capture['args'][-1], 'Read HANDOFF.md.\n\nWill\'s task: ' + task)
        self.assertFalse(marker.exists())

    def test_runtime_exit_is_returned_without_retry(self):
        result = self.cli('fixture', '--new', env=dict(self.env, FAKE_EXIT='17'))
        self.assertEqual(result.returncode, 17)

    def test_resume_picker_and_claude_dispatch(self):
        result = self.cli('fixture', '--resume')
        self.assertEqual(result.returncode, 0, result.stderr)
        args = json.loads(self.capture.read_text())['args']
        self.assertEqual(args[0], 'resume')
        self.assertNotIn('--last', args)
        self.assertNotIn('Read HANDOFF.md.', args)
        result = self.cli('fixture', '--claude', '--resume')
        self.assertEqual(result.returncode, 0, result.stderr)
        args = json.loads(self.capture.read_text())['args']
        self.assertIn('--resume', args)
        self.assertEqual(args[args.index('--model') + 1], 'claude-opus-5-6')

    def test_dry_run_and_list_do_not_dispatch_or_create_locks(self):
        for args in [('fixture', '--dry-run'), ('--list',)]:
            result = self.cli(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.capture.exists())
        self.assertFalse((self.base / 'cache').exists())

    def test_unknown_agent_noninteractive_mode_and_resume_task_refused(self):
        for args in [('missing', '--new'), ('fixture',), (), ('fixture', '--resume', '--task', 'wrong mode')]:
            result = self.cli(*args)
            self.assertEqual(result.returncode, 2, (args, result.stderr))
        self.assertFalse(self.capture.exists())

    def test_missing_folder_and_startup_evidence_refused(self):
        (self.project / 'HANDOFF.md').unlink()
        result = self.cli('fixture', '--new')
        self.assertEqual(result.returncode, 2)
        self.assertIn('HANDOFF.md', result.stderr)
        self.project.rmdir()
        result = self.cli('fixture', '--new')
        self.assertEqual(result.returncode, 2)
        self.assertIn(str(self.project), result.stderr)
        self.assertFalse(self.capture.exists())

    def test_missing_executable_is_actionable(self):
        plan = agents.build_plan(self.entry, None, 'new')
        with patch.object(agents.shutil, 'which', return_value=None):
            with self.assertRaisesRegex(agents.LaunchError, 'codex is not on PATH'):
                agents.validate_plan(plan)

    def test_config_duplicate_and_malformed_data_fail_closed(self):
        for data in [{'version': 1, 'agents': [self.entry, self.entry]},
                     {'version': 9, 'agents': [self.entry]},
                     {'version': 1, 'agents': [dict(self.entry, claude_args='bad')]},
                     {'version': 1, 'agents': [dict(self.entry, short_description='bad\nlabel')]},
                     {'version': 1, 'agents': [dict(self.entry, parent=3)]},
                     {'version': 1, 'agents': [dict(self.entry, parent='ABSENT')]},
                     {'version': 1, 'agents': [dict(self.entry, parent='FIXTURE')]},
                     {'version': 1, 'agents': [self.entry, dict(self.entry, name='CHILD', parent='FIXTURE', group='Wrong')]},
                     {'version': 1, 'agents': [self.entry, dict(self.entry, name='CHILD', parent='FIXTURE'),
                                               dict(self.entry, name='GRANDCHILD', parent='CHILD')]}]:
            self.config.write_text(json.dumps(data))
            result = self.cli('fixture', '--new')
            self.assertEqual(result.returncode, 2)
        self.config.write_text('{broken')
        self.assertEqual(self.cli('fixture', '--new').returncode, 2)
        self.assertFalse(self.capture.exists())

    def test_root_escape_rejected_and_home_projects_supported(self):
        with self.assertRaisesRegex(agents.LaunchError, 'escapes'):
            agents.resolve_folder('../wrong-owner', self.base)
        self.assertEqual(agents.resolve_folder('~/project', self.base, self.base), self.base / 'project')

    def test_production_special_cases_preserve_settings(self):
        entries = {e['name']: e for e in agents.load_config(SCRIPTS / 'agents.json')}
        self.assertEqual(len(entries), 54)
        for action in ('new', 'resume'):
            walter = agents.build_plan(entries['WALTER'], 'claude', action)
            self.assertNotIn('--channels', walter.argv)
            self.assertNotIn('plugin:telegram@claude-plugins-official', walter.argv)
            self.assertNotIn('--channels', agents.build_plan(entries['WALTER'], 'sol', action).argv)
        for name in ('STUE', 'POLLY', 'DOC', 'GIG', 'PHAN', 'POP'):
            plan = agents.build_plan(entries[name], 'sol', 'new')
            self.assertEqual(plan.cwd, agents.ROOT / 'AGENTS/CARL/sub_agents' / name)
            self.assertIn('Resolve the Git root', plan.argv[-1])
        cato = entries['CATO']
        new = agents.build_plan(cato, None, 'new', '--leading task')
        self.assertEqual(new.argv[-2:], ['--', '--leading task'])
        self.assertEqual(new.argv[0], 'bash')
        resume = agents.build_plan(cato, None, 'resume')
        self.assertIn('gpt-6-astra', resume.argv)
        self.assertIn('on-request', resume.argv)
        for runtime in ('opus', 'fable', 'claude', 'kimi'):
            with self.assertRaises(agents.LaunchError): agents.build_plan(cato, runtime, 'new')

    def test_gemini_interactive_and_continue(self):
        task = "Review 'quotes'; $(never-run) & special text"
        result = self.cli('fixture', '--gemini', '--new', '--task', task)
        self.assertEqual(result.returncode, 0, result.stderr)
        captured = json.loads(self.capture.read_text())
        self.assertEqual(captured['args'][:3], ['--model', 'gemini-4-neon-high', '--prompt-interactive'])
        self.assertIn(task, captured['args'][3])
        result = self.cli('fixture', '--gemini', '--resume')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(self.capture.read_text())['args'], ['--model', 'gemini-4-neon-high', '--continue'])
        entries = {e['name']: e for e in agents.load_config(SCRIPTS / 'agents.json')}
        plan = agents.build_plan(entries['NEON'], None, 'new')
        self.assertEqual(plan.cwd, agents.ROOT / 'reviews')
        self.assertIn('reviews/NEON_BOOT.md', plan.argv[-1])
        self.assertIn(plan.cwd / 'NEON_BOOT.md', plan.required)
        with self.assertRaises(agents.LaunchError):
            agents.build_plan(entries['CATO'], 'gemini', 'new')

    def test_explicit_models_new_resume_and_legacy_defaults(self):
        for runtime, model in [('sol', 'gpt-6.1-sol'), ('astra', 'gpt-6-astra'),
                               ('opus', 'claude-opus-5-6'), ('fable', 'fable')]:
            for action in ('new', 'resume'):
                result = self.cli('fixture', '--' + runtime, '--' + action)
                self.assertEqual(result.returncode, 0, result.stderr)
                args = json.loads(self.capture.read_text())['args']
                self.assertEqual(args[args.index('--model') + 1], model)
                self.assertEqual(args.count('--model'), 1)
        entries = {e['name']: e for e in agents.load_config(SCRIPTS / 'agents.json')}
        for runtime in ('claude', 'fable'):
            self.assertEqual(agents.build_plan(entries['PROME'], runtime, 'new').runtime, 'fable')
        for entry in entries.values():
            for action in ('new', 'resume'):
                expected = entry['default_runtime']
                plan = agents.build_plan(entry, None, action)
                self.assertEqual(plan.runtime, expected)
                if expected == 'opus':
                    self.assertEqual(plan.argv[plan.argv.index('--model') + 1], 'claude-opus-5-6')
                    self.assertEqual(plan.argv.count('--model'), 1)
        self.assertEqual(agents.build_plan(entries['PROME'], 'opus', 'new').runtime, 'opus')
        for action in ('new', 'resume'):
            args = agents.build_plan(entries['CYPHER'], 'fable', action).argv
            self.assertEqual(args.count('--model'), 1)
            self.assertEqual(args[args.index('--model') + 1], 'fable')
            self.assertNotIn('claude-opus-5-5', args)
            args = agents.build_plan(entries['CATO'], 'sol', action).argv
            self.assertIn('gpt-6.1-sol', args)
            self.assertIn('workspace-write', args)
            self.assertIn('on-request', args)
            self.assertNotIn('--dangerously-bypass-approvals-and-sandbox', args)

    def test_kimi_interactive_start_preserves_instructions_and_resume_picker(self):
        task = '--literal task\nKeep ${base_prompt}, "quotes", and $(commands) verbatim.'
        result = self.cli('fixture', '--kimi', '--new', '--task', task)
        self.assertEqual(result.returncode, 0, result.stderr)
        capture = json.loads(self.capture.read_text())
        self.assertEqual(capture['cwd'], str(self.project))
        args = capture['args']
        self.assertEqual(args[:2], ['--model', 'kimi-code/k3.1-pro'])
        self.assertNotIn('--prompt', args)
        self.assertIn('--yolo', args)
        self.assertNotIn('--auto', args)
        profile = Path(args[args.index('--agent-file') + 1])
        self.assertIn('${base_prompt}', profile.read_text())
        self.assertIn('launcher-fixture', profile.read_text())
        self.assertEqual((profile.parent / 'instructions.txt').read_text(),
                         "Read HANDOFF.md.\n\nWill's task: " + task)
        first = profile
        result = self.cli('fixture', '--kimi', '--new')
        self.assertEqual(result.returncode, 0, result.stderr)
        args = json.loads(self.capture.read_text())['args']
        self.assertNotEqual(Path(args[-1]), first)
        self.assertTrue(first.is_file(), 'Keep profiles available for resumed sessions')
        result = self.cli('fixture', '--kimi', '--resume')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(self.capture.read_text())['args'],
                         ['--model', 'kimi-code/k3.1-pro', '--yolo', '--session'])
        result = self.cli('fixture', '--kimi', '--resume', '--task', 'Must not disappear')
        self.assertNotEqual(result.returncode, 0)

    def test_kimi_credentials_stay_in_child_environment(self):
        with patch.dict(os.environ, {'GITHUB_PERSONAL_ACCESS_TOKEN': 'existing'}, clear=True), \
             patch.object(kimi.subprocess, 'run') as run:
            self.assertEqual(kimi.github_environment()['GITHUB_PERSONAL_ACCESS_TOKEN'], 'existing')
            run.assert_not_called()
        with patch.dict(os.environ, {}, clear=True), \
             patch.object(kimi.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, 'fixture-token\n', '')):
            self.assertEqual(kimi.github_environment()['GITHUB_PERSONAL_ACCESS_TOKEN'], 'fixture-token')
            self.assertNotIn('GITHUB_PERSONAL_ACCESS_TOKEN', os.environ)
        for failure in (FileNotFoundError(), subprocess.TimeoutExpired('gh', 5)):
            with patch.dict(os.environ, {}, clear=True), \
                 patch.object(kimi.subprocess, 'run', side_effect=failure):
                self.assertNotIn('GITHUB_PERSONAL_ACCESS_TOKEN', kimi.github_environment())
        with patch.dict(os.environ, {}, clear=True), \
             patch.object(kimi.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, '', 'login failed')):
            self.assertNotIn('GITHUB_PERSONAL_ACCESS_TOKEN', kimi.github_environment())

    def test_kimi_installer_location_and_missing_binary(self):
        with patch.object(agents.shutil, 'which', return_value=None), \
             patch.object(agents.Path, 'home', return_value=self.base):
            with self.assertRaisesRegex(agents.LaunchError, 'Kimi Code is not installed'):
                agents.build_plan(self.entry, 'kimi', 'new')
            binary = self.base / '.kimi-code/bin/kimi'
            binary.parent.mkdir(parents=True)
            binary.write_text('#!/bin/sh\nexit 0\n')
            binary.chmod(0o755)
            self.assertEqual(agents.kimi_executable(), str(binary))

    def test_menu_uses_selected_runtime_and_resume(self):
        with patch.object(agents.sys.stdin, 'isatty', return_value=True), \
             patch('builtins.input', side_effect=['fixture', 'c', '2', 'q']), \
             patch.object(agents, 'validate_plan'), patch.object(agents, 'execute', return_value=0) as run, \
             contextlib.redirect_stdout(io.StringIO()):
            rc = agents.main(['--config', str(self.config), '--same-window'])
        self.assertEqual(rc, 0)
        self.assertEqual(run.call_args.args[0].runtime, 'opus')
        self.assertEqual(run.call_args.args[0].action, 'resume')

    def test_group_menu_and_cancellation(self):
        for answers, expected_calls in [(['1', '1', '', '1', 'q'], 1), (['q'], 0), (['fixture', 'q'], 0)]:
            with patch.object(agents.sys.stdin, 'isatty', return_value=True), \
                 patch('builtins.input', side_effect=answers), patch.object(agents, 'validate_plan'), \
                 patch.object(agents, 'execute', return_value=0) as run, contextlib.redirect_stdout(io.StringIO()):
                rc = agents.main(['--config', str(self.config), '--same-window'])
            self.assertEqual(rc, 0)
            self.assertEqual(run.call_count, expected_calls)

    def test_local_lock_uses_folder_not_name_or_runtime_and_releases(self):
        plan = agents.build_plan(self.entry, None, 'new')
        alias = agents.build_plan(dict(self.entry, name='OTHER'), 'claude', 'resume')
        state = self.base / 'locks'
        with agents.session_lock(plan, state):
            with self.assertRaisesRegex(agents.LaunchError, 'already owns'):
                with agents.session_lock(alias, state): pass
            other = agents.Plan('SEPARATE', self.base / 'other', 'sol', 'new', [], [])
            with agents.session_lock(other, state): pass
        with agents.session_lock(alias, state): pass

    def test_live_process_overlap_and_interrupt_then_recovery(self):
        release = self.base / 'release'
        env = dict(self.env, WAIT_FOR_RELEASE=str(release))
        proc = subprocess.Popen([sys.executable, str(SCRIPTS / 'agents.py'), '--config', str(self.config),
                                 'fixture', '--new', '--same-window'], env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, start_new_session=True)
        try:
            deadline = time.monotonic() + 5
            while not self.capture.exists() and proc.poll() is None and time.monotonic() < deadline:
                time.sleep(.02)
            self.assertTrue(self.capture.exists(), 'fake CLI did not start')
            result = self.cli('fixture', '--claude', '--resume')
            self.assertEqual(result.returncode, 2)
            self.assertIn('already owns', result.stderr)
            os.killpg(proc.pid, signal.SIGINT)
            interrupted = Path(str(self.capture) + '.interrupt')
            deadline = time.monotonic() + 2
            while not interrupted.exists() and time.monotonic() < deadline: time.sleep(.02)
            self.assertTrue(interrupted.exists())
            self.assertIsNone(proc.poll(), 'Ctrl+C killed the launcher/CLI')
            release.write_text('done')
            stdout, stderr = proc.communicate(timeout=5)
            self.assertEqual(proc.returncode, 0, stderr)
            self.assertEqual(self.cli('fixture', '--new').returncode, 0)
        finally:
            release.write_text('done')
            if proc.poll() is None: proc.terminate()
            proc.communicate(timeout=5)

    def test_lock_storage_error_blocks_instead_of_launching(self):
        cache = self.base / 'not a directory'
        cache.write_text('occupied')
        result = self.cli('fixture', '--new', env=dict(self.env, XDG_CACHE_HOME=str(cache)))
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.capture.exists())

    def test_window_command_has_new_window_title_and_encoded_paths(self):
        plan = agents.build_plan(self.entry, None, 'new', 'do not interpret ; & $()')
        request = self.base / "space ' ; &" / 'request.json'
        with patch.object(agents.shutil, 'which', side_effect=lambda name: name), \
             patch.dict(os.environ, {'WSL_DISTRO_NAME': 'Ubuntu'}):
            command = agents.window_command(plan, request)
        self.assertIn('-EncodedCommand', command)
        script = base64.b64decode(command[-1]).decode('utf-16le')
        self.assertIn('-w new new-tab --profile Ubuntu', script)
        self.assertIn('wsl.exe -d Ubuntu -u ', script)
        self.assertIn('FIXTURE - Codex Sol', script)
        self.assertIn('--suppressApplicationTitle', script)
        self.assertIn('--exec', script)  # WSL's bare -- still goes through the default shell.
        self.assertNotIn(str(request), script)
        self.assertNotIn('do not interpret', script)

    def test_window_handoff_exact_task_lock_and_single_use(self):
        task = 'quotes " \' ; & $(touch nope)\nnext line'
        plan = agents.build_plan(self.entry, None, 'new', task)
        requested = []
        def command(_plan, request):
            requested.append(request)
            return ['fake-terminal']
        real_run = subprocess.run
        def transport(cmd, **kwargs):
            self.assertEqual(cmd, ['fake-terminal'])
            result = real_run([sys.executable, str(SCRIPTS / 'agents.py'), '--window-request', str(requested[-1])],
                              env=self.env, capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 0, result.stderr)
            return subprocess.CompletedProcess(cmd, 0, '', '')
        with patch.dict(os.environ, self.env), patch.object(agents, 'window_command', side_effect=command), \
             patch.object(agents.subprocess, 'run', side_effect=transport), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(agents.open_window(plan), 0)
        capture = json.loads(self.capture.read_text())
        self.assertEqual(capture['args'][-1], 'Read HANDOFF.md.\n\nWill\'s task: ' + task)
        self.assertEqual(capture['cwd'], str(self.project))
        replay = real_run([sys.executable, str(SCRIPTS / 'agents.py'), '--window-request', str(requested[-1])],
                          env=self.env, text=True, capture_output=True)
        self.assertEqual(replay.returncode, 2)
        self.assertIn('already claimed', replay.stderr)

    def test_window_errors_and_missing_ack_are_not_success(self):
        plan = agents.build_plan(self.entry, None, 'new')
        for result, expected in [(subprocess.CompletedProcess([], 7, '', 'launch failure'), 'failed'),
                                 (subprocess.CompletedProcess([], 0, '', ''), 'not confirmed')]:
            with patch.dict(os.environ, self.env), patch.object(agents, 'window_command', return_value=['fake']), \
                 patch.object(agents.subprocess, 'run', return_value=result):
                with self.assertRaisesRegex(agents.LaunchError, expected):
                    agents.open_window(plan, timeout=.01)

    def test_window_child_lock_refusal_is_reported(self):
        plan = agents.build_plan(self.entry, None, 'new')
        requested = []
        def command(_plan, request):
            requested.append(request)
            return ['fake']
        real_run = subprocess.run
        def transport(cmd, **kwargs):
            # Another launch can acquire the folder after the menu precheck.
            with agents.session_lock(plan, self.base / 'cache/research-agent-launcher'):
                result = real_run([sys.executable, str(SCRIPTS / 'agents.py'), '--window-request', str(requested[-1])],
                                  env=self.env, capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 2)
            return subprocess.CompletedProcess(cmd, 0, '', '')
        with patch.dict(os.environ, self.env), patch.object(agents, 'window_command', side_effect=command), \
             patch.object(agents.subprocess, 'run', side_effect=transport):
            with self.assertRaisesRegex(agents.LaunchError, 'already owns'):
                agents.open_window(plan)
        self.assertFalse(self.capture.exists())

    def test_default_menu_returns_after_launch_and_error(self):
        choices = ['fixture', '', '1', 'fixture', 'c', '2', 'q']
        with patch.object(agents.sys.stdin, 'isatty', return_value=True), \
             patch('builtins.input', side_effect=choices), patch.object(agents, 'validate_plan'), \
             patch.object(agents, 'execute') as inline, \
             patch.object(agents, 'open_window', side_effect=[agents.LaunchError('window failed'), 0]) as windows, \
             contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(agents.main(['--config', str(self.config)]), 0)
        self.assertEqual(windows.call_count, 2)
        inline.assert_not_called()

    def test_missing_windows_transport_refuses_without_inline_fallback(self):
        plan = agents.build_plan(self.entry, None, 'new')
        with patch.object(agents.shutil, 'which', return_value=None):
            with self.assertRaisesRegex(agents.LaunchError, '--same-window'):
                agents.window_command(plan, self.base / 'request.json')


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='launcher-install-test-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / 'repository with spaces'
        (self.root / 'scripts').mkdir(parents=True)
        (self.root / 'scripts/agents.py').write_text('fixture')
        (self.root / 'scripts/agents.json').write_text('{}')
        self.home = self.base / 'home'
        self.desktop = self.base / 'desktop'
        self.desktop.mkdir()

    def plans(self):
        return installer.shortcut_files(self.root, self.home, self.desktop, 'Ubuntu', 'willi')

    def test_gui_upgrade_backs_up_only_the_known_menu_and_is_idempotent(self):
        for suffix in ('.py', '.ps1', '_bootstrap.ps1'):
            (self.root / ('scripts/agents_gui' + suffix)).write_text('fixture')
        old = self.plans()
        new = installer.shortcut_files(self.root, self.home, self.desktop, 'Ubuntu', 'willi', gui=True)
        previous = {old[1][0]: old[1][1]}
        with contextlib.redirect_stdout(io.StringIO()):
            installer.install(old)
            installer.install(new, previous)
            installer.install(new, previous)
        self.assertEqual((self.desktop / 'Agent Launcher.cmd.terminal-menu.bak').read_bytes(), old[1][1].encode())
        encoded = new[1][1].split('-EncodedCommand ')[1].split('\r\n')[0]
        decoded = base64.b64decode(encoded).decode('utf-16le')
        self.assertIn('agents_gui.py', decoded)
        self.assertIn('CreateNoWindow=$true', decoded)
        self.assertIn('RedirectStandardOutput=$true', decoded)
        self.assertIn('WaitForExit()', decoded)
        new[1][0].write_text('User customization')
        with self.assertRaisesRegex(ValueError, 'Existing file differs'):
            installer.install(new, previous)
        self.assertEqual(new[1][0].read_text(), 'User customization')

    def test_portable_wrapper_and_desktop_contents_and_idempotent_install(self):
        files = self.plans()
        self.assertIn('"$@"', files[0][1])
        self.assertIn('"Ubuntu" -u "willi"', files[1][1])
        self.assertIn("'" + str(self.root / 'scripts/agents.py') + "'", files[1][1])
        subprocess.run(['sh', '-n'], input=files[0][1], text=True, check=True)
        with contextlib.redirect_stdout(io.StringIO()):
            installer.install(files)
            installer.install(files)
        for path, text, _ in files: self.assertEqual(path.read_bytes(), text.encode())
        self.assertTrue(os.access(files[0][0], os.X_OK))

    def test_all_conflicts_checked_before_any_write(self):
        files = self.plans()
        files[1][0].write_text('user custom shortcut')
        with self.assertRaisesRegex(ValueError, 'Existing file differs'):
            installer.install(files)
        self.assertFalse(files[0][0].exists())
        self.assertEqual(files[1][0].read_text(), 'user custom shortcut')

    def test_symlink_collision_and_missing_desktop_refused(self):
        files = self.plans()
        files[1][0].symlink_to(self.base / 'missing-target')
        with self.assertRaisesRegex(ValueError, 'symlink'): installer.preflight(files)
        with self.assertRaisesRegex(ValueError, 'does not exist'):
            installer.shortcut_files(self.root, self.home, self.base / 'absent', 'Ubuntu', 'willi')

    def test_dry_run_writes_nothing(self):
        with patch.object(installer, 'ROOT', self.root), patch.object(installer.Path, 'home', return_value=self.home), \
             patch.object(installer.getpass, 'getuser', return_value='willi'), \
             contextlib.redirect_stdout(io.StringIO()):
            rc = installer.main(['--desktop', str(self.desktop), '--distro', 'Ubuntu', '--dry-run'])
        self.assertEqual(rc, 0)
        self.assertFalse(self.home.exists())
        self.assertEqual(list(self.desktop.iterdir()), [])


class WorkEvidenceTests(unittest.TestCase):
    def test_preserved_real_prome_export(self):
        fixture = SCRIPTS / 'tests/fixtures/launcher_open_export_v1.json'
        rows = gui.parse_due_export(fixture.read_text(), gui.date(2026, 10, 29))
        self.assertTrue(any(r['covered'] for r in rows))
        self.assertTrue(any(r['primary_owner'] == 'WILL' for r in rows))
        self.assertTrue(any(r['timing'] == 'unknown' for r in rows))
        self.assertTrue(any(r['timing'] == 'today' for r in rows))

    def export(self, rows):
        records = []
        for key, date_cell, due, owner, state, text in rows:
            timing = 'undated' if not due else 'overdue' if due < '2026-10-29' else 'today' if due == '2026-10-29' else 'future'
            token = owner.split()[0].split('/')[0].upper()
            records.append(dict(key=key, date_cell=date_cell, due=due, owner_cell=owner,
                                owner_token=token, state_cell=state, catalyst=text, coverage='',
                                covered='COVERED' in state, notes='', approx=False,
                                will_owned=token == 'WILL', status=timing))
        return json.dumps(dict(schema='spawn_list.open', version=1, as_of='2026-10-29',
                               source_sha256='0' * 64, count=len(records), rows=records))

    def test_due_dates_ownership_coverage_and_literal_text(self):
        rows = gui.parse_due_export(self.export([
            ['D:L1', '2026-10-28..2026-10-30', '2026-10-30', 'WAL / WALTER', 'PENDING COVERED: consumer', 'Full\ttext\nsecond line'],
            ['D:L2', '2026-10-29', '2026-10-29', 'WALTER', 'PENDING', 'Today'],
            ['D:L3', '2026-10-28', '2026-10-28', 'WAL', 'PENDING', 'Overdue'],
            ['D:L4', 'undated', '', 'WAL', 'PENDING', 'Unknown'],
            ['D:L5', '2026-10-29', '2026-10-29', 'Will (with WAL)', 'PENDING', 'Operator decision'],
        ]), gui.date(2026, 10, 29))
        snapshot = dict(state='available', rows=rows, as_of='2026-10-29')
        wal = gui.due_for('WAL', snapshot, {'WAL', 'WALTER', 'PROME'})
        self.assertEqual((wal['today'], wal['overdue'], wal['unknown']), (0, 1, 1))
        self.assertEqual(wal['rows'][0]['description'], 'Full\ttext\nsecond line')
        self.assertIn('COVERED', wal['rows'][0]['state'])
        self.assertEqual(gui.due_for('WALTER', snapshot, {'WAL', 'WALTER'})['today'], 1)
        prome = gui.due_for('PROME', snapshot, {'WAL', 'WALTER', 'PROME'})
        self.assertEqual(prome['today'], 0)
        self.assertEqual(prome['other_rows'][0]['primary_owner'], 'WILL')

    def test_due_missing_failed_malformed_and_empty_are_distinct(self):
        for text in ('', 'DOCKET open rows\n', self.export([
                ['D:L1', '', 'bad', 'WAL', 'PENDING', 'Bad date']]), self.export([
                ['D:L1', '', '', 'WAL', 'PENDING', 'One'],
                ['D:L1', '', '', 'WAL', 'PENDING', 'Duplicate']])):
            with self.assertRaises(ValueError):
                gui.parse_due_export(text, gui.date(2026, 10, 29))
        self.assertEqual(gui.parse_due_export(self.export([]), gui.date(2026, 10, 29)), [])
        with patch.object(gui.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, 'human table', '')):
            self.assertEqual(gui.due_snapshot(today=gui.date(2026, 10, 29))['state'], 'unavailable')
        with patch.object(gui.subprocess, 'run', side_effect=subprocess.TimeoutExpired('export', 15)):
            self.assertEqual(gui.due_snapshot()['state'], 'unavailable')

    def test_touch_view_is_dated_advisory_not_today_only_or_prefix_match(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'PROME/state/ORCH_INFLIGHT.md'
            source.parent.mkdir(parents=True)
            source.write_text('## IN-FLIGHT rows (2)\n'
                              '| 2026-10-28 | WAL (session) | window | 1 | | IN-FLIGHT | | |\n'
                              '| 2026-10-29 | WALTER | window | 1 | | IN-FLIGHT | | |\n'
                              '\n## DELIVERED\n| 2026-10-29 | WAL | window | 2 | 1 | DELIVERED | 1 | 0 |\n')
            self.assertEqual(gui.touch_for('WAL', gui.unresolved_touches(root))['dates'], ['2026-10-28'])
            self.assertEqual(gui.touch_for('OTHER', gui.unresolved_touches(root))['dates'], [])
            source.write_text('broken')
            self.assertEqual(gui.unresolved_touches(root)['state'], 'unavailable')

    def test_grouped_touch_real_producer_and_bad_coverage(self):
        # Preserved production renderer output, not a consumer-invented table.
        text = (SCRIPTS / 'tests/fixtures/orch_inflight_grouped_2026-11-02.md').read_text()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'PROME/state/ORCH_INFLIGHT.md'
            source.parent.mkdir(parents=True)
            source.write_text(text)
            snap = gui.unresolved_touches(root)
            self.assertEqual(snap['state'], 'available')
            hans = gui.touch_for('HANS', snap)
            self.assertEqual(hans['dates'], [])
            self.assertTrue(hans['older'])
            self.assertEqual(hans['older'][0]['oldest'], '2026-10-21')
            self.assertEqual(gui.touch_for('HAN', snap)['older'], [])
            # Every real exact row and every grouped desk still reaches its consumer.
            for row in snap['rows']:
                base = row['desk'].split(' (', 1)[0]
                self.assertIn(row['date'], gui.touch_for(base, snap)['dates'])
            for group in snap['groups']:
                self.assertIn(group, gui.touch_for(group['desk'], snap)['older'])
            for broken in (text.replace('## IN-FLIGHT rows (', '## UNKNOWN rows (', 1),
                           text.replace('| HANS |', '|  |', 1),
                           text.replace('2026-10-21 | 2026-10-21', '2026-10-22 | 2026-10-21', 1),
                           text.replace('### Older OPEN touches', '### Unknown grouping', 1),
                           text.replace('## IN-FLIGHT rows (', '## IN-FLIGHT rows (9', 1)):
                self.assertNotEqual(broken, text)
                source.write_text(broken)
                self.assertEqual(gui.unresolved_touches(root)['state'], 'unavailable')
            source.write_text('## IN-FLIGHT rows (0)\n')
            snap = gui.unresolved_touches(root)
            self.assertEqual(gui.touch_for('HANS', snap),
                             {'state': 'available', 'dates': [], 'older': []})

    def test_refresh_returns_only_evidence_and_never_launches(self):
        with tempfile.TemporaryDirectory() as folder:
            request = Path(folder) / 'refresh.json'
            request.with_name('context.json').write_text(json.dumps({'config': '/fixture/config.json'}))
            with patch.object(gui, 'catalogue', return_value=[{'name': 'FIXTURE'}]) as cat, \
                    patch.object(agents, 'open_window') as launch:
                self.assertEqual(gui.refresh_snapshot(request), 0)
                self.assertTrue(json.loads(request.with_suffix('.result.json').read_text())['ok'])
                cat.assert_called_once_with(Path('/fixture/config.json'))
                launch.assert_not_called()
            with patch.object(gui, 'catalogue', side_effect=agents.LaunchError('Missing config')):
                self.assertEqual(gui.refresh_snapshot(request), 2)
                self.assertFalse(json.loads(request.with_suffix('.result.json').read_text())['ok'])


class SavedWorkTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='launcher-git-')
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.git('init', '-q')

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.repo),
                                        '-c', 'user.name=Launcher fixture',
                                        '-c', 'user.email=fixture@example.invalid',
                                        *args], text=True).strip()

    def commit(self, path, subject):
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(subject)
        self.git('add', '--', path)
        self.git('commit', '-qm', subject, '--', path)
        return self.git('rev-parse', 'HEAD')

    def test_folder_history_excludes_mail_and_child_desks(self):
        folder = self.repo / 'AGENTS/ONE [desk]'
        child = folder / 'sub_agents/CHILD'
        expected = self.commit('AGENTS/ONE [desk]/STATUS.md', 'ONE: saved finding')
        self.commit('AGENTS/ONE [desk]/inbox/note.md', 'OTHER -> ONE: incoming packet')
        self.commit('AGENTS/ONE [desk]/outbox/receipt.md', 'ONE: delivery receipt')
        self.commit('AGENTS/ONE [desk]/sub_agents/CHILD/STATUS.md', 'CHILD: result')
        self.commit('AGENTS/TWO/STATUS.md', 'TWO: unrelated work')
        result = gui.saved_work(folder, [child])
        self.assertEqual(result['revision'], expected)
        self.assertEqual(result['subject'], 'ONE: saved finding')
        self.assertEqual(result['state'], 'recorded')
        self.assertIn('not proof', result['message'])
        self.assertEqual(gui.saved_work(child, [])['subject'], 'CHILD: result')

    def test_missing_and_no_matching_history_are_distinct(self):
        self.commit('other.txt', 'Unrelated commit')
        folder = self.repo / 'new-agent'
        self.assertEqual(gui.saved_work(folder, [])['state'], 'unavailable')
        folder.mkdir()
        self.assertEqual(gui.saved_work(folder, [])['state'], 'none')
        self.commit('new-agent/inbox/note.md', 'Packet only')
        self.assertEqual(gui.saved_work(folder, [])['state'], 'none')

    def test_project_root_and_git_failure(self):
        expected = self.commit('work.md', 'Project work')
        self.commit('inbox/note.md', 'Project incoming packet')
        self.assertEqual(gui.saved_work(self.repo, [])['revision'], expected)
        with patch.object(gui.subprocess, 'run', side_effect=subprocess.TimeoutExpired('git', 5)):
            self.assertEqual(gui.saved_work(self.repo, [])['state'], 'unavailable')


if __name__ == '__main__':
    unittest.main()
