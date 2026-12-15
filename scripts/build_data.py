#!/usr/bin/env python3
"""Regenerate data/editions.js from editions-src/. Source of truth is the
per-day JSON files; never edit data/editions.js by hand."""
import argparse, json, glob, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load():
    days = {}
    for path in sorted(glob.glob(os.path.join(ROOT, 'editions-src', 'day-*.json')),
                       key=lambda p: int(p.split('day-')[1].split('.')[0])):
        with open(path) as f:
            src = json.load(f)
        days[str(src['day'])] = src
    with open(os.path.join(ROOT, 'editions-src', 'longreads.json')) as f:
        longreads = json.load(f)
    return days, longreads

def photo_gate():
    """Hard gate: refuse to regenerate the bundle if any edition references a
    photo that is not in the repo. A missing image is a broken page, and the
    publish path always runs this, so it cannot be skipped."""
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'check_photos.py'), '--all'],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout.strip())
        sys.exit('REFUSING to build data/editions.js: photo check failed. '
                 'Commit the missing image or repoint the reference at a generated plate '
                 '(see scripts/check_photos.py).')

def audio_wiring_problems(data):
    """Audio blocks that would render dead players on the live page.

    An edition with an audio block but no full-read URL, or with chapter
    entries and no chapter URL, shows greyed-out players while the files sit
    on the host - that is exactly what shipped with Edition 71. Returns a list
    of human-readable problems; empty means the wiring is complete."""
    problems = []
    for key, a in data['audio'].items():
        if not isinstance(a, dict) or not a:
            continue
        if key.startswith('lr'):
            if a.get('durations') and not a.get('full'):
                problems.append('%s: has durations but no full-read URL' % key)
            continue
        if not (a.get('quick') or a.get('durations') or a.get('segments')):
            continue
        if not a.get('full'):
            problems.append('%s: no full-read URL' % key)
        if a.get('durations') and not a.get('quick'):
            problems.append('%s: has durations but no quick-listen URL' % key)
        missing = [s.get('key') for s in (a.get('segments') or []) if not a.get(s.get('key'))]
        if missing:
            problems.append('%s: chapter players with no URL: %s' % (key, ', '.join(missing)))
    return problems

def build(allow_incomplete_audio=False):
    photo_gate()
    days, longreads = load()
    today = max(int(d) for d in days)
    data = {
        'today': today,
        'meta': {d: s['meta'] for d, s in days.items()},
        'editions': {d: s['edition'] for d, s in days.items()},
        'longreads': longreads,
        'audio': {d: s.get('audio') for d, s in days.items()},
    }
    # fold long read audio records into audio['lr<day>']
    for d, lr in longreads.items():
        a = lr.get('audio')
        if a:
            data['audio']['lr' + d] = dict(a)
    # fold per-day highlight timing refs into audio records
    for d, s in days.items():
        t = s.get('times')
        if t:
            if data['audio'][d] is None:
                data['audio'][d] = {}
            data['audio'][d]['times'] = t
    problems = audio_wiring_problems(data)
    if problems:
        print('AUDIO WIRING INCOMPLETE - these players would be dead on the page:')
        for p in problems:
            print('  ' + p)
        if not allow_incomplete_audio:
            sys.exit('REFUSING to build data/editions.js: fix the audio block with '
                     'scripts/wire_audio.py, or pass --allow-incomplete-audio if the '
                     'edition is deliberately shipping without a recording.')
    out = 'window.PAPER_DATA=' + json.dumps(data, ensure_ascii=False) + ';\n'
    path = os.path.join(ROOT, 'data', 'editions.js')
    with open(path, 'w') as f:
        f.write(out)
    print(f'wrote {path} ({len(out)//1024} KB), today={today}')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--allow-incomplete-audio', action='store_true',
                    help='build even when an edition has an audio block with missing URLs')
    build(ap.parse_args().allow_incomplete_audio)
