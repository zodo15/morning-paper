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
d=json.load(open(R+'day-71.json'))['edition']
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
            body.append('                <BarChart label="The CPI tape, Monday 14 December - per cent change on the day, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if not b['svg'].startswith('<svg'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Monday 14 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - coil floor pierced intraday', 'Watchlist - target in reach', 'Watchlist - above the zone, no stop'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a thirty-fourth session without triggering; close Rs 522.50 (+0.31%) sits 19.4% above it; day low 515.60', 'Breakout above 228 with crude holding - close Rs 220.25 (-0.02%); day low 218.35 pierced the 218.50 floor by 0.07% and the close recovered 0.80% above it', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,309.90 (-0.18%), the 1,370 target untouched and 4.59% away', 'No verified entry zone yet - close Rs 924.25 (+1.79%), 1.40% above the 911-912 zone after a 908.20 low inside it'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 218.35)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 522.50 (Mon close)', 'Rs 220.25 (Mon close)', 'Rs 1,309.90 (Mon close)', 'Rs 924.25 (Mon close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="JSW Steel in rupees: floor to target, marker at Monday&#39;s close, 4.59 per cent to the target"
                    rows={[
                        { label: 'JSW Steel', low: 1158.95, now: 1309.90, high: 1370, highlight: true },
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
import d71hero from './photos/d71-hero.png';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="Six point one seven, on a new base"
            fact={`%s`}
            intro=%s />
        <Figure src={d71hero} alt="Abstract plate: a kitchen shelf with a jar of pulses, a steel plate of plain biscuits and a paper price tag tied with string, cold morning light" caption="Abstract plate for edition 71." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed71file/src/App.tsx','w').write(paper)
print('paper urls',len(P))
# ---------- LR
lr=json.load(open(R+'longreads.json'))["71"]
urls.clear()
lb=[]
for gi,g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>'%esc(g['heading']))
    for b in g['blocks']:
        if b['t']=='p': lb.append('            <Paragraph>%s</Paragraph>'%inline(b['html']))
    lb.append('        </Text>')
open('/downloads/ed71lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr71hero from './photos/lr71-hero.png';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Ten chapters: the investment, what the war taught it, two tigers in one room, the cost machine, the resignation, the first year in numbers, the arithmetic of a five-rupee pack, the shelf gets crowded, what the shares say, and the decision in front of it. Sources are the company's own about page, Live History India's history, Business Standard's and The Indian Express's reports of the 2009 Danone exit, Forbes India's 2020 interview with Varun Berry, Mint's report of his resignation, Business Standard on Rakshit Hargave's appointment, CNBC-TV18's report of the FY26 results, The Economic Times on the September quarter, Fortune India's and Storyboard18's accounts of the November earnings call, The Economic Times on Reliance's entry, Livemint on Parle's and Mondelez's FY25 results, and BSE's official bhavcopy for 14 December 2026." />


        <Figure src={lr71hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Britannia's own about page for the 1892 founding, the 295 rupee investment and the current leadership; Live History India's account for the Gupta brothers, Charles Holmes, Peek Freans, the 1921 gas ovens and the 1954 bread launch; Business Standard's and The Indian Express's April 2009 reports for the 25.48 per cent holdings through Associated Biscuits International Holdings, the Tiger dispute and the roughly 893 crore rupee purchase; Forbes India's August 2020 interview with Varun Berry for the margin move from 4.5 per cent, the 2 per cent cost-out and the homegrown team, with his quotations reproduced as published; Mint's report of 10 November 2025 for the resignation letter, the waived notice period and the 7 November call; Business Standard's report of 16 March 2026 for Hargave's five-year term and his career; CNBC-TV18's report of 7 May 2026 for the FY26 revenue, profit, dividend and the 107th annual general meeting; The Economic Times on the September quarter for revenue, profit, expenses, EBITDA and margin; Fortune India's and Storyboard18's accounts of the earnings call for the 3.5 per cent price rise, the shrinkflation mechanics, the one-and-a-half to two month lag, the commodity moves and Hargave's quotations; the earnings-call summary for H1 revenue of 10,506 crore, volume growth of 13 per cent and the e-commerce share; The Economic Times on Reliance's Independence range and the Motilal Oswal share estimates; Livemint for Parle's and Mondelez India's FY25 figures; and BSE's official bhavcopy for 14 December 2026 for the closing price. Where a figure is the company's own stated position it is printed as the company's position; this piece makes no forecast.</Closing>
    </FileCard>;
}
''')
print('lr urls',len(urls))
for _p in ('/downloads/ed71file/src/App.tsx', '/downloads/ed71lrfile/src/App.tsx'):
    _s = open(_p).read()
    if '®' in _s:
        open(_p, 'w').write(_s.replace('®', '&reg'))
        print('fixed reg mark in', _p)
    _s = open(_p).read()
    if '"" />' in _s:
        open(_p, 'w').write(_s.replace('"" />', '" />'))
        print('fixed doubled quote in', _p)
