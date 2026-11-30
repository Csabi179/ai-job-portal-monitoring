#!/usr/bin/env python3
"""Apply only the reviewed login threshold/annotation fields; preserve other live rules."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from urllib.request import ProxyHandler, build_opener

RELATIVE = 'grafana/provisioning/alerting/service-comparison-alerts.json'
UID = 'matchwise_backend_login_burst'


def rule(document):
    rows = [r for g in document['groups'] for r in g['rules'] if r['uid'] == UID]
    if len(rows) != 1:
        raise ValueError('Expected exactly one login alert rule')
    return rows[0]


def update(live, reviewed):
    result = copy.deepcopy(live)
    old, new = rule(result), rule(reviewed)
    a = next(q for q in old['data'] if q['refId'] == 'A')
    desired = next(q for q in new['data'] if q['refId'] == 'A')['model']['expr']
    if not desired.endswith('>= bool 500') or a['model']['expr'] not in (
            desired, desired.removesuffix('500') + '10'):
        raise ValueError('Unexpected live login expression; review before changing it')
    if not new['annotations']['description'].startswith('At least 500 logged POST login HTTP 401'):
        raise ValueError('Unexpected reviewed login description')
    a['model']['expr'] = desired
    old['annotations']['description'] = new['annotations']['description']
    old['annotations']['runbook_url'] = new['annotations']['runbook_url']
    return result


def replace(path, content):
    fd, temporary = tempfile.mkstemp(prefix='.login-limit-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, path.stat().st_mode & 0o777)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def restart_and_check():
    subprocess.run(['sudo', '-n', 'docker', 'restart', 'monitoring-grafana'], check=True,
                   stdout=subprocess.DEVNULL, timeout=60)
    opener = build_opener(ProxyHandler({}))
    for attempt in range(30):
        try:
            with opener.open('http://127.0.0.1:3000/api/health', timeout=2) as response:
                if json.load(response).get('database') == 'ok':
                    return
        except (OSError, ValueError):
            pass
        time.sleep(1)
    raise RuntimeError('Grafana health check failed after restart')


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 install-login-alert-limit.py REVIEWED_COMMIT')
    ref = subprocess.check_output(['git', 'rev-parse', '--verify', sys.argv[1] + '^{commit}'], text=True).strip()
    reviewed = json.loads(subprocess.check_output(['git', 'show', ref + ':' + RELATIVE]))
    path = Path(RELATIVE)
    before = path.read_bytes()
    live = json.loads(before)
    after = update(live, reviewed)
    if after == live:
        print('Already configured for 500; no file change or restart needed.')
        return
    running = subprocess.check_output(['sudo', '-n', 'docker', 'inspect', '--format', '{{.State.Running}}',
                                       'monitoring-grafana'], text=True).strip()
    if running != 'true':
        raise RuntimeError('Grafana is not running; inspect it before applying this update')
    parent = Path.home() / 'monitoring-backups'
    parent.mkdir(parents=True, exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix='login-alert-limit.', dir=parent))
    (backup / 'service-comparison-alerts.before.json').write_bytes(before)
    print('Backup:', backup, flush=True)
    if path.read_bytes() != before:
        raise RuntimeError('Live rule file changed during preparation; no update applied')
    try:
        replace(path, (json.dumps(after, ensure_ascii=False, indent=2) + '\n').encode())
        restart_and_check()
    except BaseException:
        replace(path, before)
        restart_and_check()
        raise
    print('PASS: login threshold set to 500; Grafana database=ok; other live rule fields preserved.')
    print('In Grafana, verify matchwise_backend_login_burst query A ends with >= bool 500.')


if __name__ == '__main__':
    main()
