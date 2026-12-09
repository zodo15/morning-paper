#!/usr/bin/env python3
"""Standing preflight (main, 9 Dec Ed66+): before the FIRST private publish,
compare the generated paper File TSX against the edition JSON, and the LR File
TSX against the LR JSON. Stop the publish on any mismatch; repeat after critic edits.
usage: preflight_file_check.py DAY [EDFILE_DIR EDLRFILE_DIR]"""
import json, re, sys, os
day = sys.argv[1]
efd = sys.argv[2] if len(sys.argv) > 2 else f'/downloads/ed{day}file'
lfd = sys.argv[3] if len(sys.argv) > 3 else f'/downloads/ed{day}lrfile'

def glob_title(prev):
    # title of the previous edition's File, from its generator literal
    p=f'gen_tsx{prev}.py'
    if not os.path.exists(p): return None
    m=re.search(r'<Header title="([^"]+)"', open(p).read())
    return m.group(1) if m else None
R = 'editions-src/'
d = json.load(open(R + f'day-{day}.json'))['edition']
lr = json.load(open(R + 'longreads.json'))[day]
paper = open(f'{efd}/src/App.tsx').read()
lrt = open(f'{lfd}/src/App.tsx').read()
fails = []
# 1. paper title
tm=re.search(r'<Header title="([^"]+)"', paper)
ptitle=tm.group(1) if tm else ''
if not ptitle:
    fails.append('paper File has no Header title')
else:
    prev=int(day)-1
    pg=glob_title(prev)
    if pg and ptitle==pg:
        fails.append(f'paper title {ptitle!r} is identical to edition {prev} (copy-forward)')
    print('paper title:', ptitle)
# 2. charts: data values only (never SVG geometry)
for g in d['groups']:
    for b in g['blocks']:
        if b['t'] != 'chart':
            continue
        svg = b['svg']
        if svg.startswith('<p'):
            # setup table text: per-company closes in bold
            for name, num in re.findall(r'<b>([^<]+)</b>\s*([\d,]+\.\d+)', svg):
                if num not in paper:
                    fails.append(f'setup table value {num} ({name}) missing in File')
            for w in re.findall(r'(twenty-\w+|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth) session', svg):
                if w not in paper:
                    fails.append(f'setup table session count "{w} session" missing in File')
        else:
            texts = re.findall(r'<text[^>]*>([^<]+)</text>', svg)
            pcts = [t for t in texts if re.match(r'^[+-]\d+\.\d+%$', t)]
            if pcts:
                # movers bar chart
                for v in pcts:
                    if f'value: {v.rstrip("%").lstrip("+")}' not in paper:
                        fails.append(f'movers chart value {v} missing in File')
                lbl = re.search(r'aria-label="([^"]+)"', svg)
                if lbl:
                    key = lbl.group(1).split('(')[0].split(',')[0].strip()[:40]
                    if key and key not in paper.replace('&#39;', "'"):
                        fails.append(f'movers chart label {key!r} missing in File')
            else:
                # range chart: floor / top / close numbers from text elements
                for t in texts:
                    for n in re.findall(r'\d[\d,]*\.\d+', t):
                        if n not in paper:
                            fails.append(f'range chart value {n} (from "{t}") missing in File')
# 3. LR: title, intro chapter list vs group headings, Closing sources vs citations
if lr['title'] not in lrt:
    fails.append(f'LR title mismatch: {lr["title"]!r} not found in LR File TSX')
heads = [g['heading'] for g in lr['groups'] if g.get('heading')]
m = re.search(r'Eight chapters:([^.]*)\.', lrt) or re.search(r'chapters:([^.]*)\.', lrt)
if m:
    listed = [x.strip().lower().strip("'") for x in m.group(1).split(',')]
    intro_tokens=set(re.findall(r'[a-z0-9]+', m.group(1).lower()))
    for h in heads:
        ht=set(re.findall(r'[a-z]+', re.sub(r'^\d+\.\s*','',h).lower()))-{'the','a','and','in','of'}
        if not ht.issubset(intro_tokens):
            fails.append(f'LR chapter {h!r} missing from File intro chapter list')
cites = set(re.findall(r'>([^<]{3,60})</a>', json.dumps(lr)))
close_m = re.search(r'<Closing>(.*?)</Closing>', lrt, re.S)
closing = close_m.group(1) if close_m else ''
if not closing:
    fails.append('LR File has no Closing')
else:
    closing_tokens=set(re.findall(r'[a-z]+', closing.lower()))
    for c in cites:
        ct=set(re.findall(r'[a-z]+', c.lower()))-{'the','a','an','s','of','and','its','his','her','page','report','entry','profile','feature','checked','against','others'}
        if not ct: continue
        hit=len(ct & closing_tokens)/len(ct)
        if hit < 0.6:
            fails.append(f'LR citation {c!r} not covered by Closing sources (token overlap {hit:.0%})')
    banned = ['Pidilite', 'Fevicol', 'Balvant Parekh', 'M-Seal']
    for b in banned:
        if b in closing and b not in json.dumps(lr):
            fails.append(f'LR Closing carries stale source {b!r}')
print('PREFLIGHT', 'PASS' if not fails else 'FAIL')
for f in fails: print(' -', f)
sys.exit(1 if fails else 0)
