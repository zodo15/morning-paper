#!/usr/bin/env python3
"""Wire Ed58 audio into day-58.json + longreads.json. Mirrors wire_audio57.py's shape."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open('/downloads/ed58units/durations.json'))
dur = {k: D[k] for k in ['full','quick','segment1','segment2','segment3','segment4','segment5','segment6','segment7','segment8']}
labels = [(x['key'], x['label']) for x in json.load(open('/downloads/ed58audio/labels.json'))]
assert [k for k, _ in labels] == [f'segment{i}' for i in range(1, 9)]
p = os.path.join(ROOT, 'editions-src', 'day-58.json')
d = json.load(open(p))
a = {'quick': 'audio/d58-quick.m4a', 'durations': dict(dur),
     'segments': [{'key': k, 'label': l} for k, l in labels]}
for k, _ in labels:
    a[k] = 'audio/d58-%s.m4a' % k
a['full'] = 'audio/d58-full.m4a'
d['audio'] = a
d['times'] = {'full': 'audio/d58-full.times.json'}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = os.path.join(ROOT, 'editions-src', 'longreads.json')
lr = json.load(open(lp))
lr['58']['audio'] = {'full': 'audio/lr58-full.m4a', 'durations': {'full': D['lrfull']}, 'times': {'full': 'audio/lr58-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired day-58.json + longreads.json')
