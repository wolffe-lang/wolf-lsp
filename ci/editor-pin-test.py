#!/usr/bin/env python3
"""The editors the CI lanes install, each a release asset held to a sha256.

    ci/editor-pin-test.py [--offline]

The Neovim lane fetched `releases/download/stable/...`, a tag that moves, with
no digest, so every editor row ran against whatever "stable" was that day, and
the helix lane trusted whatever bytes its release URL returned. Both now go
through ci/fetch-editor, which reads ci/editors.pin (editor, repository, tag,
asset, sha256), retries a download through any transient error, bounds it in
time, and refuses an archive that is not the pinned one. Each row prints PASS
or FAIL by name:

- editor-pin-section: every pin line is well formed, names a release tag that
  does not move (never stable, latest or nightly) and a 64-hex sha256; each
  editor has its linux, macOS and windows asset.
- workflow-editors-pinned: ci.yml reaches no release URL itself and fetches every
  pinned asset through ci/fetch-editor.
- fetch-editor-*: the tool against a loopback server that answers by plan. No network.
- editor-pin-real-archive: the only row that sees the real pins. It downloads each
  pinned asset and compares it with its sha256. With no network it prints
  `SKIP editor-pin-real-archive reason=no-network`: not measured, never a pass;
  the summary says pin-measured=no and the exit is 3, unless --offline asked for
  the offline rows alone (exit 0, still pin-measured=no).

Ends with EDITOR-PIN-ROWS rows=N failed=M skipped=K pin-measured=yes|no.
Exit 0 all measured and green; 1 any FAIL; 3 a SKIP without --offline.
"""
import hashlib
import http.server
import os
import re
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / 'ci' / 'fetch-editor'
PIN = ROOT / 'ci' / 'editors.pin'
CI = ROOT / '.github' / 'workflows' / 'ci.yml'
BODY = b'editor-archive-bytes\n' * 64


def pins(path=PIN):
    if not path.exists():
        return None
    rows = []
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith('#'):
            rows.append(line.split())
    return rows


def run_tool(args, env_extra=None):
    if not TOOL.exists():
        return 127, '', 'ci/fetch-editor does not exist'
    env = {'PATH': os.environ['PATH'], 'HOME': os.environ.get('HOME', '/'), 'FETCH_RETRY_DELAY': '1'}
    env.update(env_extra or {})
    d = subprocess.run([str(TOOL)] + args, cwd=ROOT, env=env, capture_output=True, text=True, timeout=180)
    return d.returncode, d.stdout, d.stderr


class Plan:
    def __init__(self, statuses):
        self.statuses, self.requests = statuses, 0
        self.lock = threading.Lock()

    def next(self):
        with self.lock:
            i = self.requests
            self.requests += 1
        return self.statuses[min(i, len(self.statuses) - 1)]


def serve(plan, body=BODY):
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            code = plan.next()
            if code == 200:
                self.send_response(200)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                self.send_response(code, 'Transient')
                self.send_header('Content-Length', '0')
                self.end_headers()

        def log_message(self, *a):
            pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def base(server):
    return 'http://127.0.0.1:%d' % server.server_address[1]


def fixture_pin(path, body=BODY):
    path.write_text('# fixture\nfix example/fix v1.2.3 fix-linux.tar.gz %s\n' % hashlib.sha256(body).hexdigest())


def row_section(work):
    rows = pins()
    if rows is None:
        return 'ci/editors.pin does not exist'
    bad = []
    for r in rows:
        if len(r) != 5:
            bad.append('malformed line: ' + ' '.join(r))
            continue
        editor, repo, tag, asset, sha = r
        if not re.fullmatch(r'v?\d+\.\d+(\.\d+)?', tag):
            bad.append('%s tag %s moves' % (asset, tag))
        if not re.fullmatch(r'[0-9a-f]{64}', sha):
            bad.append('%s sha256' % asset)
    for editor, marks in (('nvim', ('linux', 'macos', 'win')), ('hx', ('linux', 'macos', 'windows'))):
        have = [r[3] for r in rows if r[0] == editor]
        for m in marks:
            if not any(m in a for a in have):
                bad.append('%s has no %s asset' % (editor, m))
    return ('; '.join(bad)) if bad else ('', '%d assets' % len(rows))


def row_workflow(work):
    text = CI.read_text()
    bad = []
    if re.search(r'releases/download/', text):
        bad.append('ci.yml still names a release URL itself')
    if '/download/stable' in text:
        bad.append('ci.yml still follows the stable tag')
    rows = pins() or []
    for r in rows:
        if len(r) == 5 and ('fetch-editor %s %s ' % (r[0], r[3])) not in text:
            bad.append('%s is not fetched through ci/fetch-editor' % r[3])
    if not rows:
        bad.append('no pin to read')
    return '; '.join(bad)


def row_accepts(work):
    w = Path(work)
    fixture_pin(w / 'pin')
    s = serve(Plan([200]))
    try:
        code, out, err = run_tool(['--pin', str(w / 'pin'), 'fix', 'fix-linux.tar.gz', str(w / 'out')], {'EDITOR_RELEASE_BASE': base(s)})
    finally:
        s.shutdown(); s.server_close()
    if code != 0:
        return 'exit %d: %s' % (code, (err or out).strip())
    return '' if (w / 'out').read_bytes() == BODY else 'bytes differ'


def row_refuses_moved(work):
    w = Path(work)
    fixture_pin(w / 'pin')
    other = BODY + b'moved\n'
    s = serve(Plan([200]), other)
    try:
        code, out, err = run_tool(['--pin', str(w / 'pin'), 'fix', 'fix-linux.tar.gz', str(w / 'out')], {'EDITOR_RELEASE_BASE': base(s)})
    finally:
        s.shutdown(); s.server_close()
    want, have = hashlib.sha256(BODY).hexdigest(), hashlib.sha256(other).hexdigest()
    if code != 1 or 'REFUSED' not in err or want not in err or have not in err:
        return 'exit %d, refusal %r' % (code, err.strip())
    return 'moved bytes left on disk' if (w / 'out').exists() else ''


def row_unknown(work):
    w = Path(work)
    fixture_pin(w / 'pin')
    code, out, err = run_tool(['--pin', str(w / 'pin'), 'fix', 'nothing.tar.gz', str(w / 'out')])
    return '' if code == 64 and 'REFUSED' in err else 'exit %d, %r' % (code, err.strip())


def row_retry(work):
    w = Path(work)
    fixture_pin(w / 'pin')
    plan = Plan([618, 200])
    s = serve(plan)
    try:
        code, out, err = run_tool(['--pin', str(w / 'pin'), 'fix', 'fix-linux.tar.gz', str(w / 'out')], {'EDITOR_RELEASE_BASE': base(s)})
    finally:
        s.shutdown(); s.server_close()
    if code != 0:
        return 'exit %d after %d request(s): %s' % (code, plan.requests, err.strip())
    return '' if plan.requests == 2 else '%d requests, wanted 2' % plan.requests


def row_gives_up(work):
    w = Path(work)
    fixture_pin(w / 'pin')
    plan = Plan([618])
    s = serve(plan)
    try:
        code, out, err = run_tool(['--pin', str(w / 'pin'), 'fix', 'fix-linux.tar.gz', str(w / 'out')], {'EDITOR_RELEASE_BASE': base(s)})
    finally:
        s.shutdown(); s.server_close()
    if code != 2:
        return 'exit %d, wanted 2' % code
    if not re.search(r'^FETCH-FAILURE http://127\.0\.0\.1:\d+/example/fix/releases/download/v1\.2\.3/fix-linux\.tar\.gz curl-exit=\d+', err, re.M):
        return 'no named FETCH-FAILURE line: %r' % err.strip()
    return '' if plan.requests <= 4 else '%d requests, past one and three retries' % plan.requests


def row_argv(work):
    code, out, err = run_tool(['--print-curl-argv', 'URL', 'OUT'])
    words = out.split()
    if code or not any(w.startswith('-') and not w.startswith('--') and 'f' in w for w in words):
        return 'missing: -f'
    need = ['--retry', '3', '--retry-all-errors', '--retry-delay', '1', '--connect-timeout', '30', '--max-time', '600']
    missing = [n for n in need if n not in words]
    return ('missing: ' + ' '.join(missing)) if missing else ''


class Skip(Exception):
    pass


def row_real(work):
    rows = pins()
    if not rows:
        return 'no pin to read'
    for editor, repo, tag, asset, sha in rows:
        out = Path(work) / asset
        url = 'https://github.com/%s/releases/download/%s/%s' % (repo, tag, asset)
        d = subprocess.run(['curl', '-fsSL', '--retry', '3', '--retry-all-errors', '--retry-delay', '5',
                            '--connect-timeout', '30', '--max-time', '600', '-o', str(out), url], capture_output=True, text=True)
        if d.returncode in (6, 7, 28, 35, 52, 56, 60):
            raise Skip('no-network')
        if d.returncode != 0:
            return 'FETCH-FAILURE %s curl-exit=%d' % (url, d.returncode)
        have = hashlib.sha256(out.read_bytes()).hexdigest()
        out.unlink()
        if have != sha:
            return 'REFUSED %s sha256 %s, pin wants %s' % (asset, have, sha)
    return ('', '%d assets' % len(rows))


OFFLINE = [('editor-pin-section', row_section), ('workflow-editors-pinned', row_workflow),
           ('fetch-editor-accepts-pinned', row_accepts), ('fetch-editor-refuses-moved', row_refuses_moved),
           ('fetch-editor-refuses-unpinned', row_unknown), ('fetch-editor-retry-618', row_retry),
           ('fetch-editor-gives-up', row_gives_up), ('fetch-editor-argv-flags', row_argv)]


def main():
    offline = '--offline' in sys.argv[1:]
    rows = OFFLINE + [('editor-pin-real-archive', row_real)]
    failed = skipped = 0
    measured = False
    for name, row in rows:
        if offline and name == 'editor-pin-real-archive':
            skipped += 1
            print('SKIP %s reason=offline-requested' % name, flush=True)
            continue
        with tempfile.TemporaryDirectory() as work:
            try:
                got = row(work)
            except Skip as e:
                skipped += 1
                print('SKIP %s reason=%s' % (name, e), flush=True)
                continue
            except Exception as e:
                got = '%s: %s' % (type(e).__name__, e)
        why, note = got if isinstance(got, tuple) else (got, '')
        if why:
            failed += 1
            print('FAIL %s %s' % (name, why), flush=True)
        else:
            if name == 'editor-pin-real-archive':
                measured = True
            print(('PASS %s %s' % (name, note)).rstrip(), flush=True)
    print('EDITOR-PIN-ROWS rows=%d failed=%d skipped=%d pin-measured=%s' % (len(rows), failed, skipped, 'yes' if measured else 'no'),
          flush=True)
    if failed:
        return 1
    return 0 if (measured or offline) else 3


if __name__ == '__main__':
    sys.exit(main())
