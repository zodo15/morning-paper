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
d=json.load(open(R+'day-60.json'))['edition']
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
            data=[('Voltas',2.47),('Bharat Elec',1.44),('Asian Paints',0.68),('Shriram Fin',-0.41),('JSW Steel',-0.53),('Kotak Bank',-0.58),('Hindalco',-0.88),('TCS',-0.99),('Bajaj Auto',-1.12)]
            body.append('                <BarChart label="Leaders and laggards among the large names this paper tracks, Thursday 3 Dec - % vs Wednesday close, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if b['svg'].startswith('<p'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Thursday 3 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - inside coil, breakout leg not re-established', 'Watchlist - R:R fails screen', 'Watchlist - above the zone'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a twenty-seventh session without triggering; close Rs 516.00 (-0.58%) sits 17.9% above it; day low 513.00', 'Breakout above 228 with crude holding - close Rs 223.15 (+0.88%), a fifteenth session under the line; day high 223.35', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,311.10 (-0.53%), the 1,370 target untouched; day high 1,329.65', 'No verified entry zone yet - close Rs 913.10 (-0.88%), above the 911-912 zone after an intraday dip to 908.40'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 220.65)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 516.00 (Thu close)', 'Rs 223.15 (Thu close)', 'Rs 1,311.10 (Thu close)', 'Rs 913.10 (Thu close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="ONGC in rupees: coil floor to coil top, marker at Thursday&#39;s close"
                    rows={[
                        { label: 'ONGC', low: 218.50, now: 223.15, high: 238.75, highlight: true },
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
import d60hero from './photos/d60-hero.jpg';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="Decision morning"
            fact={`%s`}
            intro=%s />
        <Figure src={d60hero} alt="Abstract plate: a central-bank facade at dawn beneath a large clock reading ten, a faint hexagonal lattice dissolving in the sky" caption="Abstract plate for edition 60." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed60file/src/App.tsx','w').write(paper)
# ---------- LR
lr=json.load(open(R+'longreads.json'))['60']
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
        lb.append('        <Figure src={lr60%s} alt=%s caption=%s />'%(n,attr(b['alt']),attr(b['caption'])))
open('/downloads/ed60lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr60hero from './photos/lr60-hero.jpg';
import lr60int1 from './photos/lr60-int1.jpg';
import lr60int2 from './photos/lr60-int2.jpg';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Six chapters: the apartment, the ambush, the bust, the buying years, the siege, and the agentic bet. Sources are the company's own record, its earnings releases, Business Insider, TechCrunch, Bloomberg and CNBC." />
        <Figure src={lr60hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Salesforce's own history page and its 1999 photo essay; Business Insider's catalogue of the early stunts; TechCrunch's twenty-year retrospective and its account of the 2023 activist siege; Bloomberg on the activist demands; the Slack completion release; the Agentforce announcement; this week's third-quarter earnings release; and CNBC's earnings report. The founding date is given precisely: incorporated on 8 March 1999.</Closing>
    </FileCard>;
}
''')
print(len(P),len(urls))
