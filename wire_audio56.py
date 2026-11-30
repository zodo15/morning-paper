#!/usr/bin/env python3
"""Wire Ed56 audio into day-56.json + longreads.json. Mirrors wire_audio54.py's shape."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
dur = {'full': 1349.76, 'quick': 170.84, 'segment1': 192.72, 'segment2': 120.72, 'segment3': 166.40,
       'segment4': 342.52, 'segment5': 156.88, 'segment6': 147.68, 'segment7': 90.84, 'segment8': 132.00}
labels = [('segment1', 'Opening and the five-minute lead route'),
          ('segment2', "Front page: no quotas, the hold-up, Spain's numbers and the concession"),
          ('segment3', "Front page: the Tata agenda, the court deadline, OpenAI's counterclaim and Knuth's moratorium"),
          ('segment4', 'Markets, IPOs, and the top movers'),
          ('segment5', 'Corporate actions and Finance Goldmine'),
          ('segment6', 'AI Race and one concept'),
          ('segment7', 'The setup board and how the board scores'),
          ('segment8', 'The week ahead and the notes on this edition')]
p = os.path.join(ROOT, 'editions-src', 'day-56.json')
d = json.load(open(p))
a = {'quick': 'audio/d56-quick.m4a', 'durations': dict(dur),
     'segments': [{'key': k, 'label': l} for k, l in labels]}
for k, _ in labels:
    a[k] = 'audio/d56-%s.m4a' % k
a['full'] = 'audio/d56-full.m4a'
d['audio'] = a
d['times'] = {'full': 'audio/d56-full.times.json'}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = os.path.join(ROOT, 'editions-src', 'longreads.json')
lr = json.load(open(lp))
lr['56']['audio'] = {'full': 'audio/lr56-full.m4a', 'durations': {'full': 606.24}, 'times': {'full': 'audio/lr56-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired day-56.json + longreads.json')
