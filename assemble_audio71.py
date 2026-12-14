#!/usr/bin/env python3
"""Ed71: main's 64 kbps masters -> audio/d71-*.mp3, durations wired into the edition JSON."""
import os, glob, json, shutil, subprocess, sys

def src(prefix):
    hits = sorted(glob.glob(f'/downloads/{prefix}-64*.mp3'), key=os.path.getmtime, reverse=True)
    assert hits, prefix
    return hits[0]

EXPECT = {'full': 1801.68, 'quick': 233.48, 'lr-full': 1187.0,
          'segment1': 389.6, 'segment2': 188.0, 'segment3': 105.8, 'segment4': 359.2,
          'segment5': 142.4, 'segment6': 261.0, 'segment7': 137.7, 'segment8': 248.7}
PREFIX = {'full': 'full', 'quick': 'quick', 'lr-full': 'longread',
          **{f'segment{i}': f'seg{i}' for i in range(1, 9)}}
OUT = '/downloads/morning-paper/audio'
os.makedirs(OUT, exist_ok=True)

def dur(p):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],
                                capture_output=True, text=True, check=True).stdout.strip())

D = {}
for key, pre in PREFIX.items():
    s = src(pre)
    dst = f'{OUT}/d71-{key}.mp3' if key != 'lr-full' else f'{OUT}/lr71-full.mp3'
    shutil.copyfile(s, dst)
    d = dur(dst)
    D[key] = round(d, 2)
    print(f'{key:9s} {os.path.basename(s):28s} {d:8.2f}s  expect {EXPECT[key]:8.2f}  delta {d-EXPECT[key]:+.2f}')

bad = [k for k in EXPECT if abs(D[k] - EXPECT[k]) > 0.5]
assert not bad, f'duration mismatch: {bad}'

LABELS = {
 'segment1': 'Opening and the five-minute lead route',
 'segment2': 'Front page: inflation on a new base',
 'segment3': 'Front page: the session before the print',
 'segment4': 'Markets, IPOs and the CPI tape',
 'segment5': 'Corporate actions and the Finance Goldmine',
 'segment6': 'AI Race and one concept',
 'segment7': 'The setup board and how the board scores',
 'segment8': 'The week ahead and the notes on this edition',
}

p = 'editions-src/day-71.json'
ed = json.load(open(p))
ed['audio'] = {
  'quick': 'audio/d71-quick.mp3',
  'durations': {k: D[k] for k in ['full','quick'] + [f'segment{i}' for i in range(1,9)]},
  'segments': [{'key': f'segment{i}', 'label': LABELS[f'segment{i}']} for i in range(1,9)],
  'times': {'full': 'audio/d71-full.times.json'},
}
json.dump(ed, open(p,'w'), indent=1, ensure_ascii=False)

lp = 'editions-src/longreads.json'
lrs = json.load(open(lp))
lrs['71']['audio'] = {'full': 'audio/lr71-full.mp3', 'durations': {'full': D['lr-full']},
                      'times': {'full': 'audio/lr71-full.times.json'}}
json.dump(lrs, open(lp,'w'), indent=1, ensure_ascii=False)
print('segments sum', round(sum(D[f'segment{i}'] for i in range(1,9)),2), 'full', D['full'])
print('wired')
