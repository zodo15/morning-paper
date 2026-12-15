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
d=json.load(open(R+'day-72.json'))['edition']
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
            body.append('                <BarChart label="The deal tape, Tuesday 15 December - per cent change on the day, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if not b['svg'].startswith('<svg'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Tuesday 15 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - coil broken on the close', 'Watchlist - target in reach', 'Watchlist - above the zone, no stop'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a thirty-fifth session without triggering; close Rs 515.60 (-1.32%) sits 17.84% above it; day low 513.20', 'Breakout above 228 with crude holding - close Rs 218.00 (-1.02%), 0.23% below the 218.50 coil floor, the day low being the close', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,303.65 (-0.48%), the 1,370 target untouched and 5.09% away', 'No verified entry zone yet - close Rs 925.60 (+0.15%), 1.49% above the 911-912 zone after a 911.45 low inside it'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50, broken on the close', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 515.60 (Tue close)', 'Rs 218.00 (Tue close)', 'Rs 1,303.65 (Tue close)', 'Rs 925.60 (Tue close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="JSW Steel in rupees: floor to target, marker at Tuesday&#39;s close, 5.09 per cent to the target"
                    rows={[
                        { label: 'JSW Steel', low: 1158.95, now: 1303.65, high: 1370, highlight: true },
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
import d72hero from './photos/d72-hero.png';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="An announcement, not an agreement"
            fact={`%s`}
            intro=%s />
        <Figure src={d72hero} alt="Abstract plate: a kitchen shelf with a jar of pulses, a steel plate of plain biscuits and a paper price tag tied with string, cold morning light" caption="Abstract plate for edition 72." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed72file/src/App.tsx','w').write(paper)
print('paper urls',len(P))
# ---------- LR
lr=json.load(open(R+"longreads.json"))["72"]
urls.clear()
lb=[]
for gi,g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>'%esc(g['heading']))
    for b in g['blocks']:
        if b['t']=='p': lb.append('            <Paragraph>%s</Paragraph>'%inline(b['html']))
    lb.append('        </Text>')
open('/downloads/ed72lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr72hero from './photos/lr72-hero.png';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Ten chapters: the business of trust, the brothers, two hundred and seventy-five rupees, forty-two rupees, the man from Idea, the holiday call, what he actually changed, the numbers since, the quarter the paper is about, and the tariff and the decision. Sources are the company's own site and its Q2FY27 investor presentation, The Hindu BusinessLine's report of the September quarter, The Economic Times' 2019 account of the turnaround and its 2022 report on the 2017 stake purchase, Outlook Business's 2020 feature, Stanford's case study, the PIB release on the trade agreement, and BSE's official bhavcopy for 15 December 2026." />


        <Figure src={lr72hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: the company's own site and its Q2FY27 investor presentation for the scale of the business, the capacity, the facilities, the workforce and the five-year consolidated summary; The Hindu BusinessLine's report of the September quarter for the Q2FY27 income, operating profit and profit after tax; The Economic Times' 2019 account of the turnaround for the 2007 Blackstone purchase at 275 rupees a share, the 2017 sale at 42 rupees, the 84 per cent write-down, Ganapathi's hiring and the operational changes he described, including the 29 December 2017 board call, the 70 crore rupee placement, the 36 crore rupee investment, the assembly-line work and the move in working capital; The Economic Times' 2022 report for the 2017 stake purchase through Clear Wealth Consultancy at 42 rupees a share; Outlook Business's 2020 feature for the Florintree purchase and the founding of the business by the Bengaluru Hinduja brothers; Stanford's case study for the company's own account of the change; the PIB release of 15 December for the trade agreement's textile and apparel terms and the 111 billion dollar American import market; and BSE's official bhavcopy for 15 December 2026 for the closing price. Where a figure is a broker estimate or a company expectation it is printed as such, and this piece makes no forecast.</Closing>
    </FileCard>;
}
''')
print('lr urls',len(urls))
for _p in ('/downloads/ed72file/src/App.tsx', '/downloads/ed72lrfile/src/App.tsx'):
    _s = open(_p).read()
    if '®' in _s:
        open(_p, 'w').write(_s.replace('®', '&reg'))
        print('fixed reg mark in', _p)
    _s = open(_p).read()
    if '"" />' in _s:
        open(_p, 'w').write(_s.replace('"" />', '" />'))
        print('fixed doubled quote in', _p)
