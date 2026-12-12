#!/usr/bin/env python3
"""Split Ed67 audio scripts into synthesis chunks of at most LIMIT characters,
cut at sentence boundaries, named segment1_0, segment1_1, quick_0, lrfull_0 ..."""
import io, os, re, json

LIMIT = 3800
SRC = '/downloads/ed68audio'
OUT = '/downloads/ed68chunks'
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))

def split(text):
    # sentence-ish boundaries: after . ! ? followed by space, keeping the punctuation
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    chunks, cur = [], ''
    for s in parts:
        cand = (cur + ' ' + s).strip()
        if len(cand) <= LIMIT:
            cur = cand
        else:
            if cur:
                chunks.append(cur)
            # a single sentence longer than LIMIT gets hard-wrapped at word boundaries
            while len(s) > LIMIT:
                cut = s.rfind(' ', 0, LIMIT)
                if cut <= 0:
                    cut = LIMIT
                chunks.append(s[:cut].strip())
                s = s[cut:].strip()
            cur = s
    if cur:
        chunks.append(cur)
    return chunks

names = {'segment%d' % i: 'segment%d' % i for i in range(1, 9)}
names['quick'] = 'quick'
names['lr-full'] = 'lrfull'

manifest = []
for key in ['segment1', 'segment2', 'segment3', 'segment4', 'segment5', 'segment6', 'segment7', 'segment8', 'quick', 'lr-full']:
    text = io.open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
    chunks = split(text)
    base = names[key]
    for i, c in enumerate(chunks):
        path = os.path.join(OUT, '%s_%d.txt' % (base, i))
        io.open(path, 'w', encoding='utf-8').write(c + '\n')
        manifest.append({'name': '%s_%d' % (base, i), 'chars': len(c), 'words': len(c.split())})
    print(key, '->', len(chunks), 'chunks', [len(c) for c in chunks])
json.dump(manifest, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
print('total chunks', len(manifest), 'max chars', max(m['chars'] for m in manifest))
