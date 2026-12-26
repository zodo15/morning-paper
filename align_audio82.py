#!/usr/bin/env python3
"""Ed82 alignment: character-weighted sentence times, anchored at segment
boundaries measured from the masters. No per-clip audio exists (main joined
the clips per key), so within a key the time is distributed by respelled
character weight, and every key boundary is exact."""
import json, os, re, bisect

ROOT = '/downloads/morning-paper'
ns = {}
exec(open(os.path.join(ROOT, 'make_audio82.py')).read(), ns)
respell, block_text, groups, lr, texts = ns['respell'], ns['block_text'], ns['groups'], ns['lr'], ns['texts']
D = json.load(open('/downloads/ed82durations.json'))

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h)).strip()

def sent_split(t):
    parts = re.split(r'([.!?]["\']?) ', t.strip())
    out = []
    for i in range(0, len(parts) - 1, 2):
        out.append(parts[i] + parts[i + 1])
    if len(parts) % 2:
        out.append(parts[-1])
    return [p for p in out if p]

class Clock:
    """Map a character offset in the concatenated audio text to a time."""
    def __init__(self, seg_keys, total_dur):
        self.bounds = []   # (char_start, char_end, t_start, t_end)
        pos, t = 0, 0.0
        for k in seg_keys:
            txt = texts[k]
            d = D.get(k, D.get('lrfull') if k == 'lr-full' else D[k])
            self.bounds.append((pos, pos + len(txt), t, t + d))
            pos += len(txt) + 1   # the joining space
            t += d
        self.pos = pos
        self.raw_total = t
        # the full master is its own synthesis, not the concatenation of the
        # segment masters: scale the anchored timeline onto its real duration
        self.scale = (total_dur / t) if t else 1.0
        self.bounds = [(cs, ce, ts * self.scale, te * self.scale) for cs, ce, ts, te in self.bounds]
        self.total = t * self.scale
    def t(self, ch):
        for cs, ce, ts, te in self.bounds:
            if ch < ce:
                f = 0.0 if ce == cs else max(0.0, min(1.0, (ch - cs) / (ce - cs)))
                return ts + f * (te - ts)
        return self.bounds[-1][3]

def build(stream, clock, blocks, audio_ref, out_path):
    pos = 0
    out = []
    misses = []
    for label, audio_txt, print_txt in blocks:
        idx = stream.find(audio_txt, pos)
        if idx < 0:
            idx = stream.find(audio_txt, 0)
        if idx < 0:
            head = audio_txt[:60]
            idx = stream.find(head, pos)
            if idx < 0:
                idx = stream.find(head, 0)
            if idx < 0:
                misses.append(label)
                continue
            audio_txt = stream[idx:idx + len(audio_txt)] or audio_txt
        s0 = clock.t(idx)
        s1 = clock.t(idx + len(audio_txt))
        pos = idx + len(audio_txt)
        psens = sent_split(print_txt)
        tot = sum(len(p) for p in psens) or 1
        acc, sents = 0.0, []
        for p in psens:
            f0, f1 = acc / tot, (acc + len(p)) / tot
            sents.append({'t': p, 's': round(s0 + f0 * (s1 - s0), 2), 'e': round(s0 + f1 * (s1 - s0), 2)})
            acc += len(p)
        out.append({'s': sents[0]['s'], 'e': sents[-1]['e'], 'sentences': sents})
    json.dump({'version': 1, 'audio': audio_ref, 'blocks': out}, open(out_path, 'w'), indent=1)
    print(os.path.basename(out_path), 'blocks', len(out), 'end', out[-1]['e'] if out else None,
          'clock_total', round(clock.total, 2), 'misses', misses)
    return out

# ---------- paper full read: segments 1..8 in order
seg_keys = [f'segment{i}' for i in range(1, 9)]
clock = Clock(seg_keys, D['full'])
stream = texts['full']
blocks = []
for g in groups:
    for b in g['blocks']:
        if b.get('t') == 'chart':
            # chart text blocks (setup board summary) carry a <p> payload
            html = b['svg'] if b['svg'].startswith('<p') else ''
            if not html:
                continue
        else:
            html = b['html']
        at = respell(block_text(b)) if b.get('t') != 'chart' else respell(clean(html))
        blocks.append((g['heading'], at, clean(html)))
paper = build(stream, clock, blocks, 'audio/d82-full.mp3', ROOT + '/audio/d82-full.times.json')
assert abs(paper[-1]['e'] - D['full']) < 2.0, ('paper end mismatch', paper[-1]['e'], D['full'])

# ---------- long read
lr_clock = Clock(['lr-full'], D['lrfull'])
lr_stream = texts['lr-full']
lb = []
for g in lr['groups']:
    h = re.sub(r'^(\d{1,2})\. ', r'Chapter \1. ', g['heading'])
    lb.append((g['heading'], respell(h), clean(h)))
    for b in g['blocks']:
        if b.get('t') != 'p':
            continue
        lb.append((g['heading'], respell(b['html']), clean(b['html'])))
lrt = build(lr_stream, lr_clock, lb, 'audio/lr82-full.mp3', ROOT + '/audio/lr82-full.times.json')
assert abs(lrt[-1]['e'] - D['lrfull']) < 2.0, ('lr end mismatch', lrt[-1]['e'], D['lrfull'])
print('OK')
