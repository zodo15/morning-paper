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
d=json.load(open(R+'day-64.json'))['edition']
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
            data=[('TCS',4.48),('JSW Steel',3.13),('Hindalco',1.66),('Bajaj Auto',1.59),('Voltas',0.80),('Bharat Elec',0.08),('Shriram Fin',-0.44),('Asian Paints',-0.95),('Kotak Bank',-1.32)]
            body.append('                <BarChart label="Leaders and laggards among the large names this paper tracks, Monday 7 Dec - % vs Friday close, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if b['svg'].startswith('<p'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Monday 7 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - inside coil, breakout leg not re-established', 'Watchlist - R:R fails screen', 'Watchlist - closed above the zone'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a twenty-ninth session without triggering; close Rs 523.00 (-1.32%) sits 19.5% above it; day low 517.00', 'Breakout above 228 with crude holding - close Rs 225.80 (+1.71%), a seventeenth session under the line; day high 225.80', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,345.90 (+3.13%), the 1,370 target untouched; day high 1,345.90', 'No verified entry zone yet - close Rs 924.20 (+1.66%), above the 911-912 zone; day range 901.10 to 924.20'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 221.70)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 523.00 (Mon close)', 'Rs 225.80 (Mon close)', 'Rs 1,345.90 (Mon close)', 'Rs 924.20 (Mon close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="ONGC in rupees: coil floor to coil top, marker at Monday&#39;s close"
                    rows={[
                        { label: 'ONGC', low: 218.50, now: 225.80, high: 238.75, highlight: true },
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
import d64hero from './photos/d64-hero.jpg';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="Five states ratify on Monday"
            fact={`%s`}
            intro=%s />
        <Figure src={d64hero} alt="Abstract plate: a grand wood-panelled hall at dawn, rows of empty wooden benches facing a large half-lit board of lamps on the back wall" caption="Abstract plate for edition 64." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed64file/src/App.tsx','w').write(paper)
# ---------- LR
lr=json.load(open(R+'longreads.json'))["64"]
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
        lb.append('        <Figure src={lr64%s} alt=%s caption=%s />'%(n,attr(b['alt']),attr(b['caption'])))
open('/downloads/ed64lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr64hero from './photos/lr64-hero.jpg';
import lr64int1 from './photos/lr64-int1.jpg';
import lr64int2 from './photos/lr64-int2.jpg';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Eight chapters: the tractor importer, the Bullet before Eicher, nobody wanted it, the room in 2000, simple stuff, the thump, less is more, and the numbers and the jinx. Sources are Forbes India, Forbes, Fortune India, Royal Enfield's own history, The Hindu, Business Standard, Business Today and Autocar Professional." />
        <Figure src={lr64hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Forbes' 2015 feature; Forbes India's 2015 profile of Siddhartha Lal, its 2015 company feature and its 2024 profile; Royal Enfield's own history; The Hindu's 2015 essay; Business Standard's 2014 feature; Business Today's 2011 case study; Fortune India's 2025 report; and Autocar Professional's report of Eicher's results. Where sources differ, this piece names both.</Closing>
    </FileCard>;
}
''')
print(len(P),len(urls))
