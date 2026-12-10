#!/usr/bin/env python3
"""Regenerate data/editions.js from editions-src/. Source of truth is the
per-day JSON files; never edit data/editions.js by hand."""
import json, glob, os, subprocess, sys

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

def build():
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
    out = 'window.PAPER_DATA=' + json.dumps(data, ensure_ascii=False) + ';\n'
    path = os.path.join(ROOT, 'data', 'editions.js')
    with open(path, 'w') as f:
        f.write(out)
    print(f'wrote {path} ({len(out)//1024} KB), today={today}')

if __name__ == '__main__':
    build()
