#!/usr/bin/env python3
"""Wire Ed70 audio into day-70.json + longreads.json."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open('/downloads/ed70units/durations.json'))
dur = {k: D[k] for k in ['full','quick']+[f'segment{i}' for i in range(1,9)]}
labels = [(x['key'], x['label']) for x in json.load(open('/downloads/ed70audio/labels.json'))]
assert [k for k, _ in labels] == [f'segment{i}' for i in range(1, 9)]
p = os.path.join(ROOT, 'editions-src', 'day-70.json')
d = json.load(open(p))
a = {'quick': 'audio/d70-quick.mp3', 'durations': dict(dur),
     'segments': [{'key': k, 'label': l} for k, l in labels]}
for k, _ in labels:
    a[k] = 'audio/d70-%s.mp3' % k
a['full'] = 'audio/d70-full.mp3'
d['audio'] = a
d['times'] = {'full': 'audio/d70-full.times.json'}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = os.path.join(ROOT, 'editions-src', 'longreads.json')
lr = json.load(open(lp))
lr['70']['audio'] = {'full': 'audio/lr70-full.mp3', 'durations': {'full': D['lrfull']}, 'times': {'full': 'audio/lr70-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired day-70.json + longreads.json')
