#!/usr/bin/env python3
"""Wire Ed67 audio into day-67.json + longreads.json."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open('/downloads/ed67units/durations.json'))
dur = {k: D[k] for k in ['full','quick']+[f'segment{i}' for i in range(1,9)]}
labels = [(x['key'], x['label']) for x in json.load(open('/downloads/ed67audio/labels.json'))]
assert [k for k, _ in labels] == [f'segment{i}' for i in range(1, 9)]
p = os.path.join(ROOT, 'editions-src', 'day-67.json')
d = json.load(open(p))
a = {'quick': 'audio/d67-quick.mp3', 'durations': dict(dur),
     'segments': [{'key': k, 'label': l} for k, l in labels]}
for k, _ in labels:
    a[k] = 'audio/d67-%s.mp3' % k
a['full'] = 'audio/d67-full.mp3'
d['audio'] = a
d['times'] = {'full': 'audio/d67-full.times.json'}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = os.path.join(ROOT, 'editions-src', 'longreads.json')
lr = json.load(open(lp))
lr['67']['audio'] = {'full': 'audio/lr67-full.mp3', 'durations': {'full': D['lrfull']}, 'times': {'full': 'audio/lr67-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired day-67.json + longreads.json')
