#!/usr/bin/env python3
"""Join Ed68 synthesis chunks into per-segment mp3s: segment1_0+segment1_1 -> segment1.mp3."""
import os, re, subprocess, json, glob

KEYS = [f'segment{i}' for i in range(1, 9)] + ['quick', 'lr-full']
PREFIX = {'quick': 'quick', 'lr-full': 'lrfull'}
os.makedirs('/downloads/ed68units', exist_ok=True)

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                 '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout.strip())

out = {}
for k in KEYS:
    pre = PREFIX.get(k, k)
    found = []
    for p in glob.glob(f'/downloads/{pre}_*.mp3'):
        m = re.match(rf'^{pre}_(\d+)-[0-9a-f]+\.mp3$', os.path.basename(p))
        if m:
            found.append((int(m.group(1)), p))
    found.sort()
    if not found:
        print('MISSING', k)
        continue
    parts = [p for _, p in found]
    dst = f'/downloads/{k}.mp3'
    if len(parts) == 1:
        subprocess.run(['cp', parts[0], dst], check=True)
    else:
        lst = f'/tmp/{k}.lst'
        open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
                        '-c', 'copy', dst], check=True)
    out[k] = {'parts': [os.path.basename(p) for p in parts], 'dur': round(dur(dst), 1)}
    print(k, len(parts), 'parts', out[k]['dur'], 's')
json.dump(out, open('/downloads/ed68units/joins.json', 'w'), indent=1)
