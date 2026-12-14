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
d=json.load(open(R+'day-70.json'))['edition']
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
            body.append('                <BarChart label="The names the Canada deal touches, Friday 11 December session - % change on the day, BSE official prints" orientation="bars" data={[\n'+'\n'.join("                    { label: '%s', value: %.2f },"%x for x in data)+'\n                ]} />')
        elif t=='chart' and g['heading']=='Setup board':
            if not b['svg'].startswith('<svg'):
                body.append('''                <Table
                    caption="Open lines, BSE official closes, Friday 11 December"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - coil floor pierced intraday', 'Watchlist - target in reach', 'Watchlist - slipped below the zone'], best: 0 },
                        { label: 'Entry / trigger', values: ['Rs 437.55 is the price that would activate the line - held for a thirty-third session without triggering; close Rs 520.90 (+2.10%) sits 19.1% above it; day low 504.05', 'Breakout above 228 with crude holding - close Rs 220.30 (-0.45%), a twenty-first session under the line; day high 221.50', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,312.20 (-0.33%), the 1,370 target untouched and 4.4% away; the close equals the day high', 'No verified entry zone yet - close Rs 908.00 (-0.38%), 0.33% below the 911-912 zone; day high 911.00'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 218.00)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 520.90 (Fri close)', 'Rs 220.30 (Fri close)', 'Rs 1,312.20 (Fri close)', 'Rs 908.00 (Fri close)'], },
                    ]}
                />''')
            else:
                body.append('''                <RangeChart
                    label="JSW Steel in rupees: floor to target, marker at Friday&#39;s close"
                    rows={[
                        { label: 'JSW Steel', low: 1158.95, now: 1312.20, high: 1370, highlight: true },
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
import d70hero from './photos/d70-hero.jpg';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(P))+'''

export function App() {
    return <FileCard>
        <Header title="A deal agreed, not yet signed"
            fact={`%s`}
            intro=%s />
        <Figure src={d70hero} alt="Abstract plate: a long table with an unsigned treaty on it, a pen still capped and a folded tariff schedule beside it, cold morning light" caption="Abstract plate for edition 70." fit="cover" />

'''%(d['fact'].replace('`','\\`'),attr(d['intro']))+'\n'.join(body)+'''    </FileCard>
}
'''
open('/downloads/ed70file/src/App.tsx','w').write(paper)
print('paper urls',len(P))
# ---------- LR
lr=json.load(open(R+'longreads.json'))["70"]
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
        lb.append('        <Figure src={lr70%s} alt=%s caption=%s />'%(n,attr(b['alt']),attr(b['caption'])))
open('/downloads/ed70lrfile/src/App.tsx','w').write('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr70hero from './photos/lr70-hero.jpg';

'''+'\n'.join("const U%d = %s;"%(i+1,jstr(u).replace('"',"'")) for i,u in enumerate(urls))+'''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="Ten chapters: the house on the hill, the son who came back, the year the domestic market stopped, buying the customers' neighbours, the quarter that changed the plan, what a forging company can sell, the quarter the paper is about, what the shares have priced, the decision in front of it, and the bet, priced. Sources are the company's own milestones page and its September-quarter earnings call and analyst presentation, its Embraer release and Embraer's own announcement, Wharton's 2007 case, Business Today's 2009 profile, the company's incorporation chronology, and BSE's official bhavcopy for 11 December 2026." />


        <Figure src={lr70hero} alt=%s caption=%s fit="cover" />

'''%(attr(lr['title']),lr['fact'].replace('`','\\`'),attr(lr['hero']['alt']),attr(lr['hero']['caption']))+'\n'.join(lb)+'''

        <Closing>Sources read for this piece: Bharat Forge's own milestones page for the incorporation on 19 June 1961, the Embraer contract of 11 May 2026 and the Baramati expansion; the Q2 and H1 FY27 earnings call transcript of 5 November 2026 and the analyst presentation filed with it, for revenue of 4,870 crore rupees, EBITDA of 778 crore, the Europe and United States numbers, the 10,950 crore defence order book, the ATAGS bulk production clearance and the cash position; Embraer's own announcement of the same contract; Wharton's February 2007 case, which carries Kalyani's account of the 1988 decision and the 1996 export turn, including the quotations "bet the house on technology" and "we replaced muscle power with brain power"; Business Today's September 2009 profile for the 2009 quarter, the de-risking decision and the non-automotive targets; the company's incorporation chronology for the 1961 object clause and the early capacity history; and BSE's official bhavcopy for the closing price of 11 December 2026. Cited in this piece as the earnings call, the company's milestones, the company's incorporation chronology, Wharton's 2007 case, Business Today's 2009 profile, the Embraer release and Embraer's own announcement, the analyst presentation, and BSE's official bhavcopy for 11 December. Where a figure is the company's own stated expectation, such as a stronger second half, it is printed as the company's expectation and not as a forecast by this paper.</Closing>
    </FileCard>;
}
''')
print('lr urls',len(urls))

# restore the PIB query separator that html.unescape turned into a registered-mark glyph
for _p in ('/downloads/ed70file/src/App.tsx', '/downloads/ed70lrfile/src/App.tsx'):
    _s = open(_p).read()
    if '®' in _s:
        open(_p, 'w').write(_s.replace('®', '&reg'))

# guard: collapse a doubled quote before the self-closing tag
for _p in ('/downloads/ed70file/src/App.tsx', '/downloads/ed70lrfile/src/App.tsx'):
    _s = open(_p).read()
    if '"" />' in _s:
        open(_p, 'w').write(_s.replace('"" />', '" />'))
        print('fixed doubled quote in', _p)
