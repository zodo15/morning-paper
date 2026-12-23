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

  --dry-run           show what the retention pass would remove and stop
  --keep-days 4       editions kept on the host, counting the newest
  --check-only 66     verify day 66's audio is serving, without pushing
  --day 66            narrow the post-push check to day 66's files
  --wait-timeout 900  seconds to wait for the build and the URLs
  --token-file P      GitHub token file for the Pages build API (else GITHUB_TOKEN)
  --push-url URL      push gh-pages to this URL instead of origin
"""
import argparse, glob, json, os, re, subprocess, sys, shutil, time, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WT = '/tmp/morning-paper-gh-pages'
BASE = 'https://zodo15.github.io/morning-paper/'
REPO = 'zodo15/morning-paper'
KEEP_DAYS = 4          # editions kept on the host, counting the newest one
AUDIO_RE = re.compile(r'^(?:d|lr)(\d+)[-.]')

CRED_RE = re.compile(r'://[^/@\s]+@')

def redact(s):
    """Never print a credential. Any token-inline URL (https://user:token@host)
    loses its userinfo before it reaches stdout, a log or a captured result."""
    return CRED_RE.sub('://***@', s)

def run(cmd, cwd=None):
    print('+', redact(' '.join(cmd)))
    subprocess.run(cmd, cwd=cwd or ROOT, check=True)

def out(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd or ROOT, capture_output=True, text=True).stdout.strip()

def run_capture(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd or ROOT, capture_output=True, text=True)
    if r.stdout.strip():
        print(redact(r.stdout.strip()))
    if r.stderr.strip():
        print(redact(r.stderr.strip()))
    r.check_returncode()
    return r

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

def newest_edition_day():
    """The newest edition actually written, read from editions-src/.

    Deliberately NOT the clock. If publishes fail for a week, the newest
    edition stays where it was and the retention line stays with it, so a
    run of failures can never walk the archive off the end. Returns 0 when
    it cannot tell, which prunes nothing."""
    days = []
    for p in glob.glob(os.path.join(ROOT, 'editions-src', 'day-*.json')):
        m = re.search(r'day-(\d+)\.json$', p)
        if m:
            days.append(int(m.group(1)))
    return max(days) if days else 0

def prune_audio(wt, newest_day, keep_days=KEEP_DAYS, dry_run=False):
    """Drop audio for editions outside the retention window from the gh-pages worktree.

    The window is measured from newest_day (the newest edition in the repo),
    so editions newer_day-keep_days+1 .. newest_day stay. Returns the list of
    paths removed, or that would be removed when dry_run is set."""
    if not newest_day:
        print('retention: newest edition unknown - pruning nothing')
        return []
    floor = newest_day - keep_days + 1
    adir = os.path.join(wt, 'audio')
    if not os.path.isdir(adir):
        print('retention: no audio/ in the worktree - pruning nothing')
        return []
    removed, freed = [], 0
    for f in sorted(os.listdir(adir)):
        m = AUDIO_RE.match(f)
        if not m or int(m.group(1)) >= floor:
            continue
        path = os.path.join(adir, f)
        freed += os.path.getsize(path)
        removed.append('audio/' + f)
        if not dry_run:
            os.remove(path)
    verb = 'would remove' if dry_run else 'removed'
    print('retention: keeping editions %d-%d, %s %d files (%.1f MB)'
          % (floor, newest_day, verb, len(removed), freed / 1e6))
    for n in removed[:15]:
        print('  %s %s' % ('?' if dry_run else '-', n))
    if len(removed) > 15:
        print('  ... and %d more' % (len(removed) - 15))
    return removed

def _indent_of(path, data):
    """Match a JSON file's existing formatting so the diff stays readable."""
    try:
        with open(path) as f:
            original = f.read()
    except OSError:
        return 1
    for indent in (1, 2):
        if json.dumps(data, indent=indent, ensure_ascii=False) in (original, original.rstrip('\n')):
            return indent
    return 1

def prune_metadata(newest_day, keep_days=KEEP_DAYS, dry_run=False):
    """Drop the audio records for the editions whose files the retention pass removed.

    Files and references have to go together: a record whose file is gone puts
    a player on the page that 404s. Edits editions-src (day JSON + longreads)
    and rebuilds data/editions.js, then commits it to the site branch.
    Returns the day numbers whose records changed."""
    if not newest_day:
        print('retention: newest edition unknown - leaving audio records alone')
        return []
    floor = newest_day - keep_days + 1
    changed = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'editions-src', 'day-*.json'))):
        m = re.search(r'day-(\d+)\.json$', path)
        if not m or int(m.group(1)) >= floor:
            continue
        with open(path) as f:
            src = json.load(f)
        hit = [k for k in ('audio', 'times') if k in src]
        if not hit:
            continue
        changed.append(int(m.group(1)))
        if dry_run:
            continue
        indent = _indent_of(path, src)   # before the keys come out
        for k in hit:
            src.pop(k)
        with open(path, 'w') as f:
            f.write(json.dumps(src, indent=indent, ensure_ascii=False))
    lr_path = os.path.join(ROOT, 'editions-src', 'longreads.json')
    if os.path.exists(lr_path):
        with open(lr_path) as f:
            lrs = json.load(f)
        drop = [k for k in lrs if k.isdigit() and int(k) < floor and 'audio' in lrs[k]]
        if drop:
            print('retention: long-read audio records %s' % (', '.join(sorted(drop, key=int))))
            if not dry_run:
                indent = _indent_of(lr_path, lrs)   # before the keys come out
                for k in drop:
                    lrs[k].pop('audio')
                with open(lr_path, 'w') as f:
                    f.write(json.dumps(lrs, indent=indent, ensure_ascii=False))
    if changed:
        print('retention: %s audio records for editions %s'
              % ('would drop' if dry_run else 'dropped', ', '.join(map(str, changed))))
    return changed

def rebuild_and_commit(dry_run=False):
    """Rebuild data/editions.js after a metadata prune and commit it to the current branch."""
    if dry_run:
        return
    run([sys.executable, os.path.join(ROOT, 'scripts', 'build_data.py')])
    run(['git', 'add', 'editions-src', 'data/editions.js'], cwd=ROOT)
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT).returncode == 0:
        print('retention: nothing to commit on the site branch')
        return
    run(['git', 'commit', '-m', 'Audio retention: drop records for editions whose audio was pruned'], cwd=ROOT)
    run(['git', 'push', 'origin', 'HEAD'], cwd=ROOT)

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
    ap.add_argument('--keep-days', type=int, default=KEEP_DAYS,
                    help='editions of audio kept on the host, counting the newest (default %d)' % KEEP_DAYS)
    ap.add_argument('--dry-run', action='store_true',
                    help='show what the retention pass would remove, then stop: no commit, no push')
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
    newest = newest_edition_day()
    print('retention: newest edition in the repo is %d' % newest)
    prune_audio(WT, newest, a.keep_days, a.dry_run)
    prune_metadata(newest, a.keep_days, a.dry_run)
    if a.dry_run:
        run(['git', 'worktree', 'remove', '--force', WT])
        print('dry run: nothing committed, nothing pushed')
        return
    run(['git', 'add', '-A', '-f', 'audio'], cwd=WT)
    pushed_files, sha = [], ''
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=WT).returncode == 0:
        print('no audio changes on gh-pages')
        if a.day:
            pushed_files = day_files(a.day)
    else:
        run(['git', 'commit', '-m', 'Publish audio to Pages host'], cwd=WT)
        # added/modified only: a deleted file cannot be "serving"
        pushed_files = []
        for line in out(['git', 'show', '--name-status', '--pretty=format:', 'HEAD'],
                        cwd=WT).split('\n'):
            parts = line.split('\t')
            if len(parts) < 2 or not parts[0] or parts[0][0] not in 'AM':
                continue
            n = parts[1].strip()
            if n.startswith('audio/') and (n.endswith('.mp3') or n.endswith('.m4a')
                                           or n.endswith('.times.json')):
                pushed_files.append(n)
        if a.push:
            run(['git', 'push', a.push_url or 'origin', 'gh-pages'], cwd=WT)
            sha = out(['git', 'rev-parse', 'HEAD'], cwd=WT)
        else:
            print('committed locally; rerun with --push to publish')
    run(['git', 'worktree', 'remove', '--force', WT])
    rebuild_and_commit(a.dry_run)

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
