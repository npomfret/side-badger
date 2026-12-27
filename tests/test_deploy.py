"""Deployment integration tests: the real scripts, Git archives and host half, with a
fake SSH boundary, Docker and curl. No network."""
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]
COPIED = ('scripts/deploy.sh', 'scripts/deploy-apply.sh', 'scripts/alert-window.sh', 'deploy/production.conf',
          'deploy/production.pub', 'deploy/production_known_hosts', 'deploy/tools_known_hosts')
MUTE = '/opt/snowmonkey-tools/scripts/deploy-mute.py'
UNIT = ['side-badger-website', 'production']
PREPARE = ['ssh install', 'scp', 'ssh apply']
# Every fake command is this file under another name. Calls are recorded in order;
# `modes` names the failures a test injects. Production's /opt is a fixture directory.
BOUNDARY = r'''#!/usr/bin/env python3
import json, os, pathlib, shlex, shutil, signal, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
modes = (root / 'modes').read_text().split()
revision = (root / 'revision').read_text()
name = pathlib.Path(sys.argv[0]).name
args = sys.argv[1:]
def record(event, detail=None):
    with (root / 'calls').open('a') as stream:
        stream.write(json.dumps([event, detail]) + '\n')
def fail(message, status):
    print(message, file=sys.stderr)
    sys.exit(status)
identity = 'SHA256:ENOOD3VjgiKU9T1VWaJdIwnoeraF56zYLwvpcoQYqbU'
host = 'SHA256:BC+iVb0Dg/eVNJX1OFB5psoK5dSRMMaA5WREYdlhshM'
container = root / 'opt/container-image'
if name == 'ssh-keygen':
    fingerprint = host if args[1].endswith('known_hosts') else identity
    print('256 ' + ('SHA256:wrong' if 'wrong-host' in modes and fingerprint == host else fingerprint) + ' fixture')
elif name == 'ssh-add':
    print('256 ' + ('SHA256:missing' if 'missing-key' in modes else identity) + ' fixture')
elif name == 'flock':
    pass
elif name == 'curl':
    record('public check')
    if 'fail-public' in modes: sys.exit(22)
elif name == 'docker':
    if args[0] == 'compose':
        image = (pathlib.Path.cwd() / 'release.env').read_text().strip().split('=')[1]
        record('replace', image)
        container.write_text(image)
        if 'fail-health' in modes and image == 'sha256:new': fail('container is unhealthy', 1)
        if 'fail-restore' in modes and image == 'sha256:old': fail('restore failed', 9)
    elif args[:2] == ['image', 'inspect']:
        print('sha256:new')
    elif args[0] == 'inspect' and args[2] == '{{.Image}}':
        print(container.read_text())
    elif args[0] == 'inspect':
        print('healthy ' + ('f' * 40 if 'wrong-live' in modes else revision))
else:
    assert 'IdentitiesOnly=yes' in args and 'StrictHostKeyChecking=yes' in args
    assert 'HostKeyAlgorithms=ssh-ed25519' in args and 'ForwardAgent=no' in args
    assert args[args.index('-i') + 1] == str(root / 'deploy/production.pub')
    known = next(arg for arg in args if arg.startswith('UserKnownHostsFile='))
    if 'root@87.106.56.210' in args:
        assert name == 'ssh' and known.endswith('/deploy/tools_known_hosts')
        request = shlex.split(args[-1])
        action = request[1]
        record('window ' + action, request)
        if 'reject-' + action in modes: fail('request rejected', 2)
        if 'deny-' + action in modes: fail('mute failed', 1)
        if 'lose-' + action in modes: fail('connection lost', 255)
        if 'terminate-' + action in modes: os.kill(os.getppid(), signal.SIGTERM)
        sys.exit(0)
    assert known.endswith('/deploy/production_known_hosts')
    assert any(arg.startswith('root@77.68.112.97') for arg in args)
    if name == 'scp':
        record('scp')
        if 'fail-upload' in modes: sys.exit(42)
        shutil.copyfile(args[-2], str(root) + args[-1].split(':', 1)[1])
        sys.exit(0)
    command = args[-1]
    kind = 'apply' if 'deploy-apply.sh' in command else 'install' if command.startswith('install') else 'verify'
    record('ssh ' + kind)
    if kind == 'verify' and 'terminate-verify' in modes: os.kill(int((root / 'deploy-pid').read_text()), signal.SIGTERM)
    if kind == 'apply':
        if 'terminate-apply' in modes: print('host output', flush=True); os.kill(int((root / 'deploy-pid').read_text()), signal.SIGTERM)
        if 'lose-apply' in modes: print('host output'); sys.exit(255)
        if 'fail-apply' in modes: print('fixture remote apply failure'); sys.exit(43)
        if 'missing-receipt' in modes: sys.exit(0)
    sys.exit(subprocess.run(['bash', '-c', command.replace('/opt/', str(root) + '/opt/')]).returncode)
'''


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        for relative in COPIED:
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / relative, target)
        # The host half only accepts /opt; the fixture's /opt is inside its own directory.
        apply = self.root / 'scripts/deploy-apply.sh'
        rooted = apply.read_text().replace('^/opt/', '^' + re.escape(str(self.root)) + '/opt/')
        self.assertNotEqual(rooted, apply.read_text())
        apply.write_text(rooted)
        (self.root / 'scripts/check-nginx.sh').write_text('exit 0\n')
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        self.git('add', '.')
        self.git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid', 'commit', '-qm', 'fixture')
        self.revision = self.git('rev-parse', 'HEAD').strip()
        (self.root / 'revision').write_text(self.revision)
        self.site = self.root / 'opt/side-badger-website'
        self.site.mkdir(parents=True)
        self.previous = 'a' * 40
        self.bin = self.root / 'fake-bin'
        self.bin.mkdir()
        stub = self.bin / 'boundary.py'
        stub.write_text(BOUNDARY)
        stub.chmod(0o755)
        for command in ('ssh', 'scp', 'ssh-keygen', 'ssh-add', 'docker', 'curl', 'flock'):
            (self.bin / command).symlink_to(stub.name)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.root), *args], text=True)

    def run_script(self, modes, *command):
        (self.root / 'modes').write_text(' '.join(modes))
        (self.root / 'calls').write_text('')
        # Log names have one-second resolution, so quick runs would share a file.
        shutil.rmtree(self.root / 'tmp/logs', ignore_errors=True)
        (self.site / 'DEPLOYED_SHA').write_text(self.previous + '\n')
        (self.root / 'opt/container-image').write_text('sha256:old')
        # `exec` keeps the shell's PID, so a terminate mode can signal the deploy itself.
        result = subprocess.run(['bash', '-c', 'echo $$ > deploy-pid; exec bash "$@"', 'fixture', *command], cwd=self.root,
                                env={**os.environ, 'PATH': str(self.bin) + os.pathsep + os.environ['PATH']},
                                capture_output=True, text=True, timeout=20)
        self.calls = [json.loads(line) for line in (self.root / 'calls').read_text().splitlines()]
        self.events = [event for event, _ in self.calls]
        return result

    def deploy(self, *modes, revision=None, extra=()):
        result = self.run_script(modes, 'scripts/deploy.sh', '--config', 'deploy/production.conf',
                                 '--revision', revision or self.revision, *extra)
        self.log = Path(result.stdout.strip()).read_text()
        self.labels = [json.loads(line)['label'] for line in self.log.splitlines() if line.startswith('{"timestamp"')]
        self.assertFalse(list((self.root / 'tmp').glob('deploy.*')))
        return result.returncode

    def live(self):
        return (self.root / 'opt/container-image').read_text(), (self.site / 'DEPLOYED_SHA').read_text().strip()

    def test_window_opens_before_the_first_effect_and_ends_after_the_live_release_is_verified(self):
        self.assertEqual(self.deploy(), 0, self.log)
        self.assertEqual(self.events, ['window start', *PREPARE, 'replace', 'public check', 'ssh verify', 'window end'])
        self.assertEqual(self.calls[0][1], [MUTE, 'start', *UNIT, '--minutes', '30', '--reason', 'release ' + self.revision])
        self.assertEqual(self.calls[-1][1], [MUTE, 'end', *UNIT])
        self.assertEqual(self.live(), ('sha256:new', self.revision))
        self.assertEqual(self.labels, ['deploy-validated', 'alert-window-started', 'deploy-complete', 'alert-window-ended'])

    def test_rejected_window_stops_before_production_and_ends_nothing(self):
        self.assertEqual(self.deploy('reject-start'), 2)
        self.assertEqual(self.events, ['window start'])
        self.assertEqual(self.labels[-2:], ['alert-window-start-failed', 'deploy-failed'])

    def test_window_that_may_have_opened_is_ended_without_touching_production(self):
        for mode, status in (('deny-start', 1), ('lose-start', 255), ('terminate-start', 128 + signal.SIGTERM)):
            with self.subTest(mode=mode):
                self.assertEqual(self.deploy(mode), status, self.log)
                self.assertEqual(self.events, ['window start', 'window end'])

    def test_failed_acceptance_restores_the_previous_image_inside_the_window(self):
        for mode, checks in (('fail-health', []), ('fail-public', ['public check'])):
            with self.subTest(mode=mode):
                self.assertEqual(self.deploy(mode), 1)
                self.assertEqual(self.events, ['window start', *PREPARE, 'replace', *checks, 'replace', 'window end'])
                self.assertEqual([image for event, image in self.calls if event == 'replace'], ['sha256:new', 'sha256:old'])
                self.assertEqual(self.live(), ('sha256:old', self.previous))
                self.assertIn('Previous image restored and healthy', self.log)
                self.assertNotIn('deploy-complete', self.labels)

    def test_failed_restore_is_reported_and_unmuted_for_attention(self):
        self.assertEqual(self.deploy('fail-health', 'fail-restore'), 9)
        self.assertEqual(self.events[-1], 'window end')
        self.assertNotIn('Previous image restored and healthy', self.log)

    def test_failed_end_is_surfaced_and_never_replaces_the_deployment_failure(self):
        for end in ('deny-end', 'lose-end'):
            for modes, status in (((), 4), (('fail-apply',), 43)):
                with self.subTest(end=end, modes=modes):
                    self.assertEqual(self.deploy(end, *modes), status)
                    self.assertEqual(self.labels[-1], 'alert-window-end-failed')
                    self.assertEqual('deploy-failed' in self.labels, bool(modes))

    def test_transport_or_verification_failure_cannot_succeed_and_ends_the_window(self):
        for mode, status, reached in (('fail-upload', 42, 'scp'), ('fail-apply', 43, 'ssh apply'),
                                      ('missing-receipt', 1, 'ssh apply'), ('wrong-live', 1, 'ssh verify')):
            with self.subTest(mode=mode):
                self.assertEqual(self.deploy(mode), status, self.log)
                self.assertEqual(self.events[-2:], [reached, 'window end'])
                self.assertNotIn('deploy-complete', self.labels)
                if mode == 'fail-apply':
                    self.assertIn('fixture remote apply failure', self.log)

    def test_window_is_left_to_expire_while_the_host_may_still_be_applying(self):
        for mode, status in (('lose-apply', 255), ('terminate-apply', 128 + signal.SIGTERM)):
            with self.subTest(mode=mode):
                self.assertEqual(self.deploy(mode), status, self.log)
                self.assertNotIn('window end', self.events)
                self.assertEqual(self.log.count('host output'), 1)
                self.assertEqual(self.labels[-1], 'alert-window-left-to-expire')

    def test_terminated_verification_ends_the_window(self):
        self.assertEqual(self.deploy('terminate-verify'), 128 + signal.SIGTERM, self.log)
        self.assertEqual(self.events[-2:], ['ssh verify', 'window end'])

    def test_missing_or_incomplete_configuration_cannot_succeed(self):
        config = self.root / 'deploy/production.conf'
        complete = config.read_text()
        for name, content in (('absent', None), ('incomplete', complete.replace('DEPLOY_DOMAIN=', 'OTHER='))):
            with self.subTest(name=name):
                config.unlink(missing_ok=True)
                if content is not None:
                    config.write_text(content)
                self.assertNotEqual(self.deploy(), 0)
                self.assertEqual(self.calls, [])
                self.assertEqual(self.labels, ['deploy-failed'])

    def test_dry_run_names_the_window_and_contacts_nothing(self):
        self.assertEqual(self.deploy(extra=['--dry-run']), 0, self.log)
        self.assertEqual(self.calls, [])
        self.assertIn(MUTE + ' start side-badger-website production --minutes 30', self.log)
        self.assertEqual(self.live(), ('sha256:old', self.previous))

    def test_failed_preflight_never_connects(self):
        for mode, message in (('wrong-host', 'Production host key fingerprint mismatch'),
                              ('missing-key', 'Required TeamCity deployment identity is not loaded')):
            with self.subTest(mode=mode):
                self.assertNotEqual(self.deploy(mode), 0)
                self.assertEqual(self.calls, [])
                self.assertIn(message, self.log)
                event = json.loads(self.log.splitlines()[-1])
                self.assertEqual((event['severity'], event['label']), ('ERROR', 'deploy-failed'))
        self.assertNotEqual(self.deploy(revision='f' * 40), 0)
        self.assertEqual(self.calls, [])
        with (self.root / 'scripts/deploy.sh').open('a') as stream:
            stream.write('\n# dirty\n')
        self.assertNotEqual(self.deploy(), 0)
        self.assertEqual(self.calls, [])

    def window(self, *arguments, modes=()):
        return self.run_script(modes, 'scripts/alert-window.sh', *arguments)

    def test_manual_window_uses_the_same_unit_and_reports_the_mute_scripts_failure(self):
        key = ['--identity', str(self.root / 'deploy/production.pub')]
        start = ['start', *key, '--minutes', '15', '--reason', 'manual restart: tasks/example.md']
        self.assertEqual(self.window(*start).returncode, 0)
        self.assertEqual(self.calls, [['window start', [MUTE, 'start', *UNIT, '--minutes', '15', '--reason',
                                                        'manual restart: tasks/example.md']]])
        self.assertEqual(self.window('end', *key).returncode, 0)
        self.assertEqual(self.calls, [['window end', [MUTE, 'end', *UNIT]]])
        self.assertEqual(self.window(*start, modes=['deny-start']).returncode, 1)
        for command in (start, ['end', *key]):
            self.assertEqual(self.window(*command, '--dry-run').returncode, 0)
            self.assertEqual(self.calls, [])

    def test_invalid_manual_window_never_connects(self):
        key = ['--identity', str(self.root / 'deploy/production.pub')]
        for arguments in (['start', *key, '--minutes', '121', '--reason', 'x'], ['start', *key, '--minutes', '0', '--reason', 'x'],
                          ['start', *key, '--minutes', '5', '--reason', "x'; reboot; '"], ['start', *key, '--minutes', '5'],
                          ['start', '--minutes', '5', '--reason', 'x'], ['end', *key, '--reason', 'x'],
                          ['end', *key, 'billsplit'], ['list'], []):
            with self.subTest(arguments=arguments):
                result = self.window(*arguments)
                self.assertEqual(result.returncode, 2)
                self.assertIn('Usage:', result.stderr)
                self.assertEqual(self.calls, [])


if __name__ == '__main__':
    unittest.main()
