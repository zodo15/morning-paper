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
d=json.load(open(R+'day-66.json'))['edition']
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
            data=[('TCS',0.99),('Bharat Elec',0.73),('JSW Steel',0.67),('Shriram Fin',0.33),('Hindalco',0.29),('Bajaj Auto',0.17),('Kotak Bank',-0.19),('Voltas',-0.67),('Asian Paints',-0.84)]
            body.append('                <BarChart label="Leaders and laggards among the large names this paper tracks, Wednesday 9 Dec - % vs Tuesday close, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if not b['svg'].startswith('<svg'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Wednesday 9 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - inside coil, breakout leg not re-established', 'Watchlist - target in reach', 'Watchlist - above the zone'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a thirty-first session without triggering; close Rs 517.00 (-0.19%) sits 18.2% above it; day low 513.05', 'Breakout above 228 with crude holding - close Rs 221.75 (-1.00%), a nineteenth session under the line; day high 226.10', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,359.00 (+0.67%), the 1,370 target untouched and 0.8% away; day high 1,360.40', 'No verified entry zone yet - close Rs 929.85 (+0.29%), above the 911-912 zone; day range 922.00 to 938.55'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 221.65)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 517.00 (Wed close)', 'Rs 221.75 (Wed close)', 'Rs 1,359.00 (Wed close)', 'Rs 929.85 (Wed close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="JSW Steel in rupees: floor to target, marker at Wednesday&#39;s close"
                    rows={[
                        { label: 'JSW Steel', low: 1158.95, now: 1359.00, high: 1370, highlight: true },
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
import d66hero from './photos/d66-hero.jpg';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="The Fed's quarter point; India's trade deal cleared"
            fact={`%s`}
            intro=%s />
        <Figure src={d66hero} alt="Abstract plate: a wood-panelled meeting hall at dawn with a tally board on the back wall and a long table of closed folders, light falling across the floor" caption="Abstract plate for edition 66." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed66file/src/App.tsx','w').write(paper)
print('paper urls',len(P))
# ---------- LR
lr=json.load(open(R+'longreads.json'))["66"]
urls.clear()
lb=[]
for gi,g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>'%esc(g['heading']))
    pend=[]
    for b in g['blocks']:
        if b['t']=='p': lb.append('            <Paragraph>%s</Paragraph>'%inline(b['html']))
        elif b['t']=='figure': pend.append(b)
    lb.append('        </Text>')
    for b in pend:
        n=re.search(r'(int\d)',b['img']).group(1)
        lb.append('        <Figure src={lr66%s} alt=%s caption=%s />'%(n,attr(b['alt']),attr(b['caption'])))
open('/downloads/ed66lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr66hero from './photos/lr66-hero.jpg';
import lr66int1 from './photos/lr66-int1.jpg';
import lr66int2 from './photos/lr66-int2.jpg';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Ten chapters: the canteen at DCM, selling a machine that did not exist, the licence Raj's gift, education and the personal computer, the American mistake, the software company, the acquisition that changed its size, the handover, the ledger today, and what fifty years built. Sources are Rediff and Moneycontrol's 2007 account of the founding, CNBC-TV18's 2026 account, Dataquest's history, the Economic Times' company chronology, HCLTech's FY26 and Q2 FY27 investor releases, Livemint's report of the Axon completion, Forbes India's report of the 2020 handover, Moneycontrol's report of the FY27 guidance, and BSE's official bhavcopy." />
        <Figure src={lr66hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Rediff and Moneycontrol's 2007 account of the founding, including the interviews with Shiv Nadar, Ajai Chowdhry, Vineet Nayar and Gita Piramal; CNBC-TV18's 2026 account of the 1976 founding; Dataquest's history of the company, quoting Ajai Chowdhry; the Economic Times' company chronology for HCL Technologies; HCLTech's Q4 and annual FY2026 investor release and its Q2 FY27 investor release; Livemint's report of the completion of the Axon acquisition; Forbes India's report of the 2020 change at the top; Moneycontrol's report of the FY27 guidance; and BSE's official bhavcopy for Wednesday's close. Where sources differ on the seed capital, this piece gives the Microcomp figure and the HCL figure separately rather than merging them.</Closing>
    </FileCard>;
}
''')
print('lr urls',len(urls))
