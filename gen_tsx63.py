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
    assert '<a ' not in s and '</a' not in re.sub(r'</TextLink>','',s), s[:200]
    return s
def jstr(s): return json.dumps(s,ensure_ascii=False)
def attr(s): return jstr(html.unescape(s))
anch=iter(['s-route','s-front','s-markets','s-ipo','s-movers','s-corp','s-gold','s-ai','s-concept','s-board',None,'s-week','s-notes'])
# ---------- paper
d=json.load(open(R+'day-63.json'))['edition']
body=[]
for gi,g in enumerate(d['groups']):
    a=next(anch)
    body.append('        <Group label=%s heading>\n            <Text>'%attr(g['heading']))
    if a: body.append('                <Anchor id="%s" />'%a)
    for bi,b in enumerate(g['blocks']):
        t=b['t']
        if t=='p':
            h=b['html']
            if gi==0:
                m=re.match(r'^(.+?\.)( .*)$',h,re.S)
                body.append('                <Paragraph><strong>%s</strong>%s</Paragraph>'%(esc(m.group(1)),inline(m.group(2))))
            else: body.append('                <Paragraph>%s</Paragraph>'%inline(h))
        elif t=='chart' and g['heading'].startswith('Top movers'):
            data=[('Kotak Bank',2.71),('TCS',1.84),('Asian Paints',0.04),('Hindalco',-0.44),('JSW Steel',-0.46),('Bharat Elec',-0.66),('Bajaj Auto',-1.28),('Shriram Fin',-1.33),('Voltas',-1.49)]
            body.append('                <BarChart label="Leaders and laggards among the large names this paper tracks, Friday 4 Dec - % vs Thursday close, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if b['svg'].startswith('<p'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Friday 4 December - carried through the weekend"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - inside coil, breakout leg not re-established', 'Watchlist - R:R fails screen', 'Watchlist - below the zone'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a twenty-eighth session without triggering; close Rs 530.00 (+2.71%) sits 21.1% above it; day low 514.20', 'Breakout above 228 with crude holding - close Rs 222.00 (-0.52%), a sixteenth session under the line; day high 223.45', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,305.10 (-0.46%), the 1,370 target untouched; day high 1,318.65', 'No verified entry zone yet - close Rs 909.10 (-0.44%), below the 911-912 zone; day range 900.25 to 914.10'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 220.70)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 530.00 (Fri close)', 'Rs 222.00 (Fri close)', 'Rs 1,305.10 (Fri close)', 'Rs 909.10 (Fri close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="ONGC in rupees: coil floor to coil top, marker at Friday&#39;s close"
                    rows={[
                        { label: 'ONGC', low: 218.50, now: 222.00, high: 238.75, highlight: true },
                    ]}
                    range={[218.50, 238.75]}
                    scaleLabels={['218.50', '238.75']}
                />''')
        elif t=='rows':
            body.append('                <Rows>\n'+'\n'.join('                    <Row number=%s name=%s detail=%s />'%(attr(i['n']),attr(i['title']),attr(i['detail'])) for i in b['items'])+'\n                </Rows>')
        elif t=='bullets':
            body.append('                <Bullets items={[\n'+'\n'.join('                    %s,'%jstr(x) for x in b['items'])+'\n                ]} />')
        elif t=='closing': body.append('                <Closing>%s</Closing>'%esc(b['html']))
        else: raise SystemExit('unhandled '+t+g['heading'])
    body.append('            </Text>\n        </Group>\n')
P=urls[:]
paper='''import { Bullets, Callout, Closing, FileCard, Group, Header, Heading, Paragraph, Rows, Row, Text, TextLink, BarChart, Figure, Table, RangeChart } from '@instinct/files';
import d63hero from './photos/d63-hero.jpg';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="The ratification sessions begin"
            fact={`%s`}
            intro=%s />
        <Figure src={d63hero} alt="Abstract plate: an empty state legislature hall at first light, rows of wooden benches, a gavel on the dais and a faint outline map of India's states on the back wall" caption="Abstract plate for edition 63." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed63file/src/App.tsx','w').write(paper)
# ---------- LR
lr=json.load(open(R+'longreads.json'))['63']
urls.clear()
lb=[];figs=[]
for gi,g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>'%esc(g['heading']))
    pend=[]
    for b in g['blocks']:
        if b['t']=='p': lb.append('            <Paragraph>%s</Paragraph>'%inline(b['html']))
        elif b['t']=='figure':
            pend.append(b)
    lb.append('        </Text>')
    for b in pend:
        n=re.search(r'(int\d)',b['img']).group(1)
        lb.append('        <Figure src={lr63%s} alt=%s caption=%s />'%(n,attr(b['alt']),attr(b['caption'])))
open('/downloads/ed63lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr63hero from './photos/lr63-hero.jpg';
import lr63int1 from './photos/lr63-int1.jpg';
import lr63int2 from './photos/lr63-int2.jpg';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Eight chapters: the trader, the glue nobody asked for, two elephants, the line for the wrong product, the plumbers, what went wrong, the handover and the last script. Sources are Fevicol's own history, Forbes India, Mint, Outlook Business, Business Standard, Equitymaster, Pidilite's 2025-26 annual report and exchange filing, and The Hindu." />
        <Figure src={lr63hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Fevicol's own About page; Forbes India's 2013, 2014 and 2016 profiles; Mint's 2025 profile of Balvant Parekh; Outlook Business's 2013 feature; Business Standard's 2011 report; Equitymaster's 2000 note on the M-Seal and Dr Fixit deal; Pidilite's 2025-26 annual report; Pidilite's key-dates page; the April 2025 exchange filing; and The Hindu's report on Piyush Pandey. Where sources differ, this piece names both.</Closing>
    </FileCard>;
}
''')
print(len(P),len(urls))
