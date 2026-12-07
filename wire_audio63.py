#!/usr/bin/env python3
"""Wire Ed63 audio into day-63.json + longreads.json. Mirrors wire_audio60.py's shape; mp3 this edition."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open('/downloads/ed63units/durations.json'))
dur = {k: D[k] for k in ['full','quick','segment1','segment2','segment3','segment4','segment5','segment6','segment7','segment8']}
labels = [(x['key'], x['label']) for x in json.load(open('/downloads/ed63audio/labels.json'))]
assert [k for k, _ in labels] == [f'segment{i}' for i in range(1, 9)]
p = os.path.join(ROOT, 'editions-src', 'day-63.json')
d = json.load(open(p))
a = {'quick': 'audio/d63-quick.mp3', 'durations': dict(dur),
     'segments': [{'key': k, 'label': l} for k, l in labels]}
for k, _ in labels:
    a[k] = 'audio/d63-%s.mp3' % k
a['full'] = 'audio/d63-full.mp3'
d['audio'] = a
d['times'] = {'full': 'audio/d63-full.times.json'}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = os.path.join(ROOT, 'editions-src', 'longreads.json')
lr = json.load(open(lp))
lr['63']['audio'] = {'full': 'audio/lr63-full.mp3', 'durations': {'full': D['lrfull']}, 'times': {'full': 'audio/lr63-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired day-63.json + longreads.json')
