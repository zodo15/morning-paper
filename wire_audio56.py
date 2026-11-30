import json
dur = {'full': 1349.76, 'quick': 170.84, 'segment1': 192.72, 'segment2': 120.72, 'segment3': 166.40,
       'segment4': 342.52, 'segment5': 156.88, 'segment6': 147.68, 'segment7': 90.84, 'segment8': 132.00}
labels = ['Opening and the five-minute lead route',
          "Front page: no quotas, the hold-up, Spain's numbers and the concession",
          "Front page: the Tata agenda, the court deadline, OpenAI's counterclaim and Knuth's moratorium",
          'Markets, IPOs, and the top movers', 'Corporate actions and Finance Goldmine',
          'AI Race and one concept', 'The setup board and how the board scores',
          'The week ahead and the notes on this edition']
a = {'quick': 'audio/d56-quick.m4a', 'durations': dict(dur),
     'segments': [{'file': f'audio/d56-segment{i+1}.m4a', 'label': labels[i]} for i in range(8)],
     'times': {'full': 'audio/d56-full.times.json'}}
p = 'editions-src/day-56.json'
d = json.load(open(p))
d['audio'] = a
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
lp = 'editions-src/longreads.json'
lr = json.load(open(lp))
lr['56']['audio'] = {'full': 'audio/lr56-full.m4a', 'durations': {'full': 606.24}, 'times': {'full': 'audio/lr56-full.times.json'}}
json.dump(lr, open(lp, 'w'), ensure_ascii=False, indent=2)
print('wired')
