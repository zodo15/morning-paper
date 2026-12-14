#!/usr/bin/env python3
"""Split an edition's audio scripts into <=2500-character clips at sentence boundaries.

Usage: python3 split_audio_scripts.py 71 [--dir /downloads/ed71audio] [--max 2500]
Writes <key>-p1.txt, <key>-p2.txt ... next to the scripts and prints a manifest.
"""
import json, os, re, sys

day = sys.argv[1]
base = f'/downloads/ed{day}audio'
mx = 2500
args = sys.argv[2:]
for i, a in enumerate(args):
    if a == '--dir': base = args[i+1]
    if a == '--max': mx = int(args[i+1])

KEYS = ['full', 'quick'] + [f'segment{i}' for i in range(1, 9)] + ['lr-full']

def sentences(text):
    # split after . ! ? when followed by whitespace and a capital/quote/digit
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    return [p.strip() for p in parts if p.strip()]

def split_text(text, mx):
    sents = sentences(text)
    chunks, cur = [], ''
    for s in sents:
        if len(s) > mx:
            # hard-split an overlong sentence at the last comma before the limit
            while len(s) > mx:
                cut = s.rfind(', ', 0, mx)
                if cut < mx // 2: cut = s.rfind(' ', 0, mx)
                if cut <= 0: cut = mx
                piece, s = s[:cut+1].strip(), s[cut+1:].strip()
                if cur: chunks.append(cur.strip()); cur = ''
                chunks.append(piece)
            if s: cur = s
            continue
        if len(cur) + 1 + len(s) <= mx:
            cur = (cur + ' ' + s).strip()
        else:
            if cur: chunks.append(cur.strip())
            cur = s
    if cur: chunks.append(cur.strip())
    return chunks

manifest = []
for key in KEYS:
    p = os.path.join(base, key + '.txt')
    if not os.path.exists(p):
        continue
    text = open(p, encoding='utf-8').read()
    chunks = split_text(text, mx)
    for n, c in enumerate(chunks, start=1):
        out = os.path.join(base, f'{key}-p{n}.txt')
        open(out, 'w', encoding='utf-8').write(c + '\n')
        manifest.append({'key': key, 'part': n, 'file': out, 'chars': len(c)})
    print(f'{key}: {len(chunks)} clips, {len(text)} chars, max clip {max(len(c) for c in chunks)}')

json.dump(manifest, open(os.path.join(base, 'clips.json'), 'w'), indent=1)
print('total clips', len(manifest))
