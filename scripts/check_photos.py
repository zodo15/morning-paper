#!/usr/bin/env python3
"""Pre-publish photo check: every image a published edition references must exist.
usage: check_photos.py DAY [--all]
Checks editions-src/day-DAY.json and longreads.json["DAY"] by default (thumb, hero.img,
figure img). With --all, audits every edition and long read and reports the gaps.
Exit 1 on a missing file so a publish stops before it ships a broken image."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'editions-src')

def refs(obj, out):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('img', 'thumb', 'hero_img') and isinstance(v, str) and v.startswith('photos/'):
                out.add(v)
            elif k == 'hero' and isinstance(v, dict):
                refs(v, out)
            else:
                refs(v, out)
    elif isinstance(obj, list):
        for v in obj:
            refs(v, out)
    return out

def missing(paths):
    return sorted(p for p in paths if not os.path.exists(os.path.join(ROOT, p)))

def check(day):
    out = set()
    p = os.path.join(SRC, f'day-{day}.json')
    if os.path.exists(p):
        refs(json.load(open(p)), out)
    lrs = json.load(open(os.path.join(SRC, 'longreads.json')))
    if day in lrs:
        refs(lrs[day], out)
    return out, missing(out)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--all' in sys.argv:
        lrs = json.load(open(os.path.join(SRC, 'longreads.json')))
        bad = 0
        for f in sorted(os.listdir(SRC)):
            if f.startswith('day-') and f.endswith('.json'):
                day = f[4:-5]
                _, miss = check(day)
                if miss:
                    print(f'day-{day}: missing {", ".join(miss)}')
                    bad += 1
        for k in sorted(lrs):
            out = refs(lrs[k], set())
            miss = missing(out)
            if miss:
                print(f'lr{k}: missing {", ".join(miss)}')
                bad += 1
        print('audit:', 'OK, every referenced photo exists' if not bad else f'{bad} editions with missing photos')
        return 0 if not bad else 1
    if not args:
        sys.exit('usage: check_photos.py DAY [--all]')
    out, miss = check(args[0])
    if miss:
        print(f'PHOTO CHECK FAIL for edition {args[0]}: missing {", ".join(miss)}')
        return 1
    print(f'photo check PASS for edition {args[0]} ({len(out)} images referenced, all present)')
    return 0

if __name__ == '__main__':
    sys.exit(main())
