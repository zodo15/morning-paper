#!/usr/bin/env python3
"""Wire Ed69 audio into day-69.json + longreads.json."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open('/downloads/ed69units/durations.json'))
dur = {k: D[k] for k in ['full','quick']+[f'segment{i}' for i in range(1,9)]}
labels = [(x['key'], x['label']) for x in json.load(open('/downloads/ed69audio/labels.json'))]
assert [k for k, _ in labels] == [f'segment{i}' for i in range(1, 9)]
p = os.path.join(ROOT, 'editions-src', 'day-69.json')
d = json.load(open(p))
a = {'quick': 'audio/d69-quick.mp3', 'durations': dict(dur),
     'segments': [{'key': k, 'label': l} for k, l in labels]}
for k, _ in labels:
    a[k] = 'audio/d69-%s.mp3' % k
a['full'] = 'audio/d69-full.mp3'
d['audio'] = a
d['times'] = {'full': 'audio/d69-full.times.json'}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = os.path.join(ROOT, 'editions-src', 'longreads.json')
lr = json.load(open(lp))
lr['69']['audio'] = {'full': 'audio/lr69-full.mp3', 'durations': {'full': D['lrfull']}, 'times': {'full': 'audio/lr69-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired day-69.json + longreads.json')
