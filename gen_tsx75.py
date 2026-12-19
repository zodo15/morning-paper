import json,re,html,sys
R='/downloads/morning-paper/editions-src/'
def esc(t):
    t=html.unescape(t)
    return t.replace('{','&#123;').replace('}','&#125;').replace('<','&lt;').replace('>','&gt;')
urls=[]
def uid(u):
    if u not in urls: urls.append(u)
    return 'U%d'%(urls.index(u)+1)
tok=re.compile(r'<a\s+[^>]*?href="([^"]+)"[^>]*>(.*?)</a>|<(strong|b|em|i)>(.*?)</\3>',re.S)
def inline(h):
    out=[];pos=0
    for m in tok.finditer(h):
        out.append(esc(h[pos:m.start()]))
        if m.group(1):
            out.append('<TextLink href={%s}>%s</TextLink>'%(uid(html.unescape(m.group(1))),esc(re.sub('<[^>]+>','',m.group(2)))))
        else:
            tg='strong' if m.group(3) in 'bstrong' else 'em'
            out.append('<%s>%s</%s>'%(tg,esc(m.group(4)),tg))
        pos=m.end()
    out.append(esc(h[pos:]))
    s=''.join(out)
    assert '<a ' not in s, s[:200]
    return s
def jstr(s): return json.dumps(s,ensure_ascii=False)
def attr(s): return "{%s}" % jstr(html.unescape(s))
anch=iter(['s-route','s-front','s-markets','s-ipo','s-movers','s-corp','s-gold','s-ai','s-concept','s-board',None,'s-week','s-notes'])
# ---------- paper
d=json.load(open(R+'day-75.json'))['edition']
body=[]
for gi,g in enumerate(d['groups']):
    a=next(anch)
    body.append('        <Group label=%s heading>\n            <Text>'%attr(g['heading']))
    if a: body.append('                <Anchor id="%s" />'%a)
    for bi,b in enumerate(g['blocks']):
        t=b['t']
        if t=='p':
            h=b['html']
            if gi==0 and bi==0:
                m=re.match(r'^(.+?\.)( .*)$',h,re.S)
                body.append('                <Paragraph><strong>%s</strong>%s</Paragraph>'%(esc(m.group(1)),inline(m.group(2))))
            else: body.append('                <Paragraph>%s</Paragraph>'%inline(h))
        elif t=='chart' and g['heading'].startswith('Top movers'):
            data=[(m[0].strip(),float(m[1])) for m in re.findall(r'([A-Za-z][A-Za-z .&]*?)([+-]\d+\.\d+)%', b['svg'])]
            body.append('                <BarChart label="The deal tape, Friday 18 December - per cent change on the day, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if not b['svg'].startswith('<svg'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Friday 18 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - coil broken on a fourth close', 'Watchlist - target in reach', 'Watchlist - back above the zone, no stop'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a thirty-eighth session without triggering; close Rs 521.10 (+0.41%) sits 19.09% above it; day low 517.10', 'Breakout above 228 with crude holding - close Rs 217.30 (+0.95%), a fourth close below the 218.50 coil floor, 0.55% beneath it, though the day high traded above the floor', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,325.00 (+1.11%), the 1,370 target untouched and 3.40% away', 'No verified entry zone yet - close Rs 925.45 (+1.31%), 1.47% above the 911-912 zone after a 920.25 low that stayed above it'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50, broken on the close', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 521.10 (Fri close)', 'Rs 217.30 (Fri close)', 'Rs 1,325.00 (Fri close)', 'Rs 925.45 (Fri close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="JSW Steel in rupees: floor to target, marker at Friday&#39;s close, 3.40 per cent to the target"
                    rows={[
                        { label: 'JSW Steel', low: 1158.95, now: 1325.00, high: 1370, highlight: true },
                    ]}
                    range={[1158.95, 1370]}
                    scaleLabels={['1,158.95', '1,370']}
                />''')
        elif t=='rows':
            def plain(x): return re.sub('<[^>]+>','',html.unescape(x))
            body.append('                <Rows>\n'+'\n'.join('                    <Row number=%s name=%s detail=%s />'%(attr(plain(i['n'])),attr(plain(i['title'])),attr(plain(i['detail']))) for i in b['items'])+'\n                </Rows>')
        elif t=='bullets':
            body.append('                <Bullets items={[\n'+'\n'.join('                    %s,'%jstr(x) for x in b['items'])+'\n                ]} />')
        elif t=='closing': body.append('                <Closing>%s</Closing>'%esc(b['html']))
        else: raise SystemExit('unhandled '+t+g['heading'])
    body.append('            </Text>\n        </Group>\n')
P=urls[:]
paper='''import { Bullets, Callout, Closing, FileCard, Group, Header, Heading, Paragraph, Rows, Row, Text, TextLink, BarChart, Figure, Table, RangeChart } from '@instinct/files';
import d75hero from './photos/plate-d75.png';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="The day and the week"
            fact={`%s`}
            intro=%s />
        <Figure src={d75hero} alt="Abstract plate: a wall of pale shelves above a dark floor, rendered as flat bands of colour" caption="Abstract plate for edition 75." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed75file/src/App.tsx','w').write(paper)
print('paper urls',len(P))
# ---------- LR
lr=json.load(open(R+"longreads.json"))["75"]
urls.clear()
lb=[]
for gi,g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>'%esc(g['heading']))
    for b in g['blocks']:
        if b['t']=='p': lb.append('            <Paragraph>%s</Paragraph>'%inline(b['html']))
    lb.append('        </Text>')
open('/downloads/ed75lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr75hero from './photos/lr75-hero.png';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Ten chapters: the tape and the ninety years behind it, 1935: a chemist and a country without medicines, 1939: the visitor, 1961: the son and the molecules, 1972: the inhaler, 1985: the inspections, 1997: care beyond cure, 2001: a dollar a day, the decade the revenue doubled and the profit turned, and the decision in front of them. Sources are Cipla's own history and 90-years pages, its September-quarter release and investor presentation, its annual report for the year ended 31 March 2026, Medecins Sans Frontieres' release of 7 February 2001, BSE's bhavcopy for the close, and Moneycontrol's report of the quarter." />


        <Figure src={lr75hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Cipla's own history page and its 90-years account for the founding in 1935, the Gandhi visit in 1939, Yusuf Hamied joining in 1961, the first inhaler in 1972, the 1985 FDA approvals, the palliative care centre in 1997 and the 2001 offer; Medecins Sans Frontieres' release of 7 February 2001 for the terms of that offer, including its own objection to the conditions attached; Cipla's annual report for the year ended 31 March 2026 for the ten-year revenue and profit series, the dividend and the management council; its September-quarter release and investor presentation for the quarter's numbers, the revenue mix, the research spending and the gAdvair Diskus approval; BSE's official bhavcopy for 18 December for the closing price; and Moneycontrol's report of the quarter for the year-on-year comparison the papers used. Where a figure is a company statement it is printed as such, and this piece makes no forecast.</Closing>
    </FileCard>;
}
''')
print('lr urls',len(urls))
for _p in ('/downloads/ed74file/src/App.tsx', '/downloads/ed74lrfile/src/App.tsx'):
    _s = open(_p).read()
    if '®' in _s:
        open(_p, 'w').write(_s.replace('®', '&reg'))
        print('fixed reg mark in', _p)
    _s = open(_p).read()
    if '"" />' in _s:
        open(_p, 'w').write(_s.replace('"" />', '" />'))
        print('fixed doubled quote in', _p)
