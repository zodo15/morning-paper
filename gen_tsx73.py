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
d=json.load(open(R+'day-73.json'))['edition']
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
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a thirty-sixth session without triggering; close Rs 516.10 (+0.10%) sits 17.96% above it; day low 513.00', 'Breakout above 228 with crude holding - close Rs 214.80 (-1.47%), a second close below the 218.50 coil floor, 1.69% beneath it', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,311.10 (+0.57%), the 1,370 target untouched and 4.49% away', 'No verified entry zone yet - close Rs 927.95 (+0.25%), 1.75% above the 911-912 zone after a 913.05 low inside it'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50, broken on the close', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 516.10 (Wed close)', 'Rs 214.80 (Wed close)', 'Rs 1,311.10 (Wed close)', 'Rs 927.95 (Wed close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="JSW Steel in rupees: floor to target, marker at Wednesday&#39;s close, 4.49 per cent to the target"
                    rows={[
                        { label: 'JSW Steel', low: 1158.95, now: 1311.10, high: 1370, highlight: true },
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
import d73hero from './photos/plate-d73.png';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="The rate India does not set"
            fact={`%s`}
            intro=%s />
        <Figure src={d73hero} alt="Abstract plate: a night skyline of lit windows above a dark river, rendered as flat bands of colour" caption="Abstract plate for edition 73." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed73file/src/App.tsx','w').write(paper)
print('paper urls',len(P))
# ---------- LR
lr=json.load(open(R+"longreads.json"))["73"]
urls.clear()
lb=[]
for gi,g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>'%esc(g['heading']))
    for b in g['blocks']:
        if b['t']=='p': lb.append('            <Paragraph>%s</Paragraph>'%inline(b['html']))
    lb.append('        </Text>')
open('/downloads/ed73lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr73hero from './photos/lr73-hero.png';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Ten chapters: the memorandum and the plant it lands on, Renukoot in 1958, the second generation and the first big purchase, February 2007: buying something larger than yourself, the refinancing, the decade of carrying it, April 2020: the second purchase, at a seventh of the multiple, and the listing that was withdrawn, the fire year, the quarter that changed the argument, and the decision in front of them. Sources are Rio Tinto's release, Hindalco's own history and its pages for Mahan, the ICSOBA paper by two of its executives, the 2007 and 2020 acquisition announcements, Reuters' report of the 2008 refinancing carried by Livemint, The Economic Times interview of 20 May 2009, Hindalco's results releases for FY26 and Q2 FY27, and Renaissance Capital's record of the withdrawn offering." />


        <Figure src={lr73hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Rio Tinto's release of 16 December on the memorandum; Hindalco's page for the plant at Mahan and Hindalco's own history for the company's account of itself; the ICSOBA paper by two of its executives for the technical timeline; the joint announcement of 11 February 2007 and Hindalco's completion announcement for the two acquisitions; Reuters' report of the refinancing, carried by Livemint, for the 2008 loan and rights issue; The Economic Times interview of 20 May 2009, as republished by the Aditya Birla Group, for Kumar Mangalam Birla's own account; Hindalco's results release for the year ended 31 March 2026 and Hindalco's results release for the quarter ended 30 September 2026 for the financials; and Renaissance Capital's record of the withdrawal for the listing that was filed and pulled. Where a figure is a company statement it is printed as such, and this piece makes no forecast.</Closing>
    </FileCard>;
}
''')
print('lr urls',len(urls))
for _p in ('/downloads/ed73file/src/App.tsx', '/downloads/ed73lrfile/src/App.tsx'):
    _s = open(_p).read()
    if '®' in _s:
        open(_p, 'w').write(_s.replace('®', '&reg'))
        print('fixed reg mark in', _p)
    _s = open(_p).read()
    if '"" />' in _s:
        open(_p, 'w').write(_s.replace('"" />', '" />'))
        print('fixed doubled quote in', _p)
