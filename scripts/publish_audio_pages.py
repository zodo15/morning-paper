#!/usr/bin/env python3
"""Publish converted audio (audio/*.m4a, audio/*.times.json) to the gh-pages
branch, which GitHub Pages serves at https://zodo15.github.io/morning-paper/audio/.
The Vercel rewrite in vercel.json maps /audio/* there, so site URLs stay
same-origin and data files keep their relative audio/... paths.

Run AFTER publish_day.py has converted the day's audio, e.g.:
  python3 scripts/publish_audio_pages.py --push

Uses a temporary worktree of gh-pages; commits and pushes only audio changes.
Needs the repo's push credentials on the origin remote (or pass --no-push).

With --push the script does not return until the audio it pushed is actually
being served: it polls the GitHub Pages build API (when a token is available)
and the live audio URLs themselves, and exits non-zero if the build errors,
if it times out, or if any pushed file still 404s. GitHub Pages serves the
whole branch from a published snapshot, so a push alone does not mean the new
files are reachable; Edition 66 sat on a 12m30s build with dead audio buttons.

  --check-only 66     verify day 66's audio is serving, without pushing
  --day 66            narrow the post-push check to day 66's files
  --wait-timeout 900  seconds to wait for the build and the URLs
  --token-file P      GitHub token file for the Pages build API (else GITHUB_TOKEN)
  --push-url URL      push gh-pages to this URL instead of origin
"""
import argparse, json, os, subprocess, sys, shutil, time, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WT = '/tmp/morning-paper-gh-pages'
BASE = 'https://zodo15.github.io/morning-paper/'
REPO = 'zodo15/morning-paper'

def run(cmd, cwd=None):
    print('+', ' '.join(cmd))
    subprocess.run(cmd, cwd=cwd or ROOT, check=True)

def out(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd or ROOT, capture_output=True, text=True).stdout.strip()

def pages_token(token_file=None):
    tok = os.environ.get('GITHUB_TOKEN', '').strip()
    if tok:
        return tok
    if token_file:
        try:
            with open(token_file) as fh:
                tok = fh.read().strip()
            if tok:
                return tok
        except OSError:
            pass
    url = out(['git', 'remote', 'get-url', 'origin'])
    if '@github.com' in url and '://' in url:
        cred = url.split('://', 1)[1].split('@', 1)[0]
        if ':' in cred:
            return cred.split(':', 1)[1]
    return ''

def api_get(path, token):
    req = urllib.request.Request('https://api.github.com' + path,
        headers={'Accept': 'application/vnd.github+json'})
    if token:
        req.add_header('Authorization', 'token ' + token)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def url_ok(url):
    """True when the host serves this file (200/206)."""
    for method in ('HEAD', 'GET'):
        try:
            req = urllib.request.Request(url, method=method)
            if method == 'GET':
                req.add_header('Range', 'bytes=0-0')
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status in (200, 206)
        except urllib.error.HTTPError as e:
            if e.code in (200, 206):
                return True
            last = e.code
        except Exception as e:  # noqa: BLE001
            last = str(e)
    print('  %s -> %s' % (url, last))
    return False

def wait_for_urls(urls, timeout, poll):
    deadline = time.time() + timeout
    attempt = 0
    while True:
        attempt += 1
        bad = [u for u in urls if not url_ok(u)]
        if not bad:
            print('all %d audio URLs serving' % len(urls))
            return True
        if time.time() > deadline:
            print('AUDIO NOT SERVING after %ds: %d of %d URLs still failing'
                  % (timeout, len(bad), len(urls)))
            for u in bad:
                print('  missing:', u)
            return False
        print('attempt %d: %d of %d URLs not serving yet, retrying in %ds'
              % (attempt, len(bad), len(urls), poll))
        time.sleep(poll)

def wait_for_build(sha, timeout, poll, token):
    """Wait for the Pages build of this commit. Returns 'built', 'errored', 'unknown' or 'timeout'."""
    if not token:
        print('no GitHub token available; skipping the build API and waiting on the URLs only')
        return 'unknown'
    deadline = time.time() + timeout
    while True:
        try:
            b = api_get('/repos/%s/pages/builds/latest' % REPO, token)
        except Exception as e:  # noqa: BLE001
            print('build API unavailable (%s); waiting on the URLs only' % e)
            return 'unknown'
        status = b.get('status')
        commit = (b.get('commit') or '')[:7]
        print('pages build %s for %s (want %s)' % (status, commit, sha[:7]))
        if commit == sha[:7]:
            if status == 'built':
                return 'built'
            if status == 'errored':
                err = (b.get('error') or {}).get('message') or 'build failed'
                print('PAGES BUILD ERRORED: %s' % err)
                return 'errored'
        if time.time() > deadline:
            print('pages build did not finish within %ds' % timeout)
            return 'timeout'
        time.sleep(poll)

def day_files(day):
    names = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'audio'))):
        if not (f.endswith('.mp3') or f.endswith('.m4a')):
            continue
        if f.startswith('d%d-' % day) or f.startswith('lr%d-' % day):
            names.append(f)
    return names

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--push', action='store_true', help='push gh-pages to origin')
    ap.add_argument('--day', type=int, help='narrow the post-push check to this edition')
    ap.add_argument('--check-only', type=int, metavar='DAY',
                    help='skip the publish and just verify this day audio is serving')
    ap.add_argument('--wait-timeout', type=int, default=900,
                    help='seconds to wait for the Pages build and the URLs (default 900)')
    ap.add_argument('--poll', type=int, default=20, help='seconds between checks (default 20)')
    ap.add_argument('--no-wait', action='store_true', help='push and return without waiting')
    ap.add_argument('--token-file',
                    help='file holding a GitHub token, used for the Pages build API '
                         '(the vault copy path); falls back to GITHUB_TOKEN')
    ap.add_argument('--push-url',
                    help='push gh-pages to this URL instead of origin, for a token-inline push')
    a = ap.parse_args()

    if a.check_only is not None:
        files = day_files(a.check_only)
        if not files:
            sys.exit('no audio files for day %d in audio/' % a.check_only)
        urls = [BASE + 'audio/' + f for f in files]
        print('checking %d URLs for day %d' % (len(urls), a.check_only))
        sys.exit(0 if wait_for_urls(urls, a.wait_timeout, a.poll) else 1)

    if not os.path.isdir(os.path.join(ROOT, 'audio')):
        sys.exit('no audio/ directory - run publish_day.py first')
    if os.path.exists(WT):
        shutil.rmtree(WT)
    run(['git', 'worktree', 'add', '--force', WT, 'gh-pages'])
    os.makedirs(os.path.join(WT, 'audio'), exist_ok=True)
    copied = 0
    for f in sorted(os.listdir(os.path.join(ROOT, 'audio'))):
        if f.endswith('.m4a') or f.endswith('.mp3') or f.endswith('.times.json'):
            shutil.copy2(os.path.join(ROOT, 'audio', f), os.path.join(WT, 'audio', f))
            copied += 1
    print(f'copied {copied} audio files into gh-pages worktree')
    run(['git', 'add', '-f', 'audio'], cwd=WT)
    pushed_files, sha = [], ''
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=WT).returncode == 0:
        print('no audio changes on gh-pages')
        if a.day:
            pushed_files = day_files(a.day)
    else:
        run(['git', 'commit', '-m', 'Publish audio to Pages host'], cwd=WT)
        pushed_files = [n for n in out(['git', 'show', '--name-only', '--pretty=format:', 'HEAD'],
                                       cwd=WT).split('\n')
                        if n.strip().startswith('audio/') and
                        (n.endswith('.mp3') or n.endswith('.m4a') or n.endswith('.times.json'))]
        if a.push:
            run(['git', 'push', a.push_url or 'origin', 'gh-pages'], cwd=WT)
            sha = out(['git', 'rev-parse', 'HEAD'], cwd=WT)
        else:
            print('committed locally; rerun with --push to publish')
    run(['git', 'worktree', 'remove', '--force', WT])

    if not a.push or a.no_wait:
        return
    if a.day:
        wanted = set('audio/' + f for f in day_files(a.day))
        pushed_files = [n for n in pushed_files if n in wanted] or sorted(wanted)
    if not pushed_files:
        print('nothing pushed to verify')
        return

    token = pages_token(a.token_file)
    build = wait_for_build(sha, a.wait_timeout, a.poll, token) if sha else 'unknown'
    if build == 'errored':
        sys.exit('Pages build failed; the new audio is not published')
    urls = [BASE + n for n in pushed_files]
    if not wait_for_urls(urls, a.wait_timeout, a.poll):
        sys.exit('Pages build %s but the audio is still not serving; do not report the edition done'
                 % build)

if __name__ == '__main__':
    main()
