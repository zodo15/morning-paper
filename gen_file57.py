#!/usr/bin/env python3
"""Generate the paper File's App.tsx from day-57.json, mirroring Ed56's 13-group shape."""
import json, re

d = json.load(open('/downloads/morning-paper/editions-src/day-57.json'))
ed = d['edition']

consts = {}
def const_name(url):
    if url in consts: return consts[url]
    n = 'U%d' % (len(consts)+1)
    consts[url] = n
    return n

def links_to_jsx(h):
    def rep(m):
        url, txt = m.group(1), m.group(2)
        return '<TextLink href={%s}>%s</TextLink>' % (const_name(url), txt)
    return re.sub(r'<a href="([^"]+)" target="_blank" rel="noopener">([^<]+)</a>', rep, h)

def esc_jsx_text(s):
    return s.replace('{', '&#123;').replace('}', '&#125;')

ANCHORS = {0: ['s-route'], 2: ['s-markets'], 3: ['s-ipo'], 4: ['s-movers'], 5: ['s-corp'], 6: ['s-gold'], 7: ['s-ai'], 8: ['s-concept'], 9: ['s-board'], 11: ['s-week'], 12: ['s-notes']}
FP_ANCHORS = {0: ['s-front','s-tata'], 1: ['s-alt'], 2: ['s-conditions'], 3: ['s-mistry'], 4: ['s-gdp'], 5: ['s-drivers'], 6: ['s-rally'], 7: ['s-anthropic'], 8: ['s-openai']}
DETAIL = {0:'#s-tata',1:'#s-gdp',2:'#s-rally',3:'#s-markets',4:'#s-anthropic',5:'#s-openai',7:'#s-week'}

def para_clean(h, strong_prefix=False, detail=None):
    h2 = links_to_jsx(h.strip())
    if strong_prefix:
        m = re.match(r'(\d+\. [^.]+\.)', h2)
        if not m:
            m = re.match(r'([A-Z][^.<:]{3,90}\.)(?= )', h2)
        if not m:
            m = re.match(r'([^:]+?:)', h2)
        if m and '<' not in m.group(1):
            h2 = '<strong>' + m.group(1) + '</strong>' + h2[m.end():]
    if detail:
        h2 = h2 + ' <a href="%s">Detail</a>' % detail
    h2 = h2.replace('{', '\x01').replace('}', '\x02')
    h2 = h2.replace('\x01U', '{U').replace('\x02', '}')
    return '                <Paragraph>%s</Paragraph>' % h2

out = []
out.append("import { Bullets, Callout, Closing, FileCard, Group, Header, Heading, Paragraph, Rows, Row, Text, TextLink, BarChart, Figure, Table, RangeChart } from '@instinct/files';")
out.append("import d57hero from './photos/d57-hero.jpg';")
out.append('')
out.append('function Anchor({ id }: { id: string }) { return <span id={id} />; }')
out.append('')

groups = ed['groups']
for g in groups:
    for b in g['blocks']:
        if b['t'] == 'p':
            links_to_jsx(b['html'])
        elif b['t'] == 'closing':
            links_to_jsx(b.get('html', b.get('text','')))
links_to_jsx(ed['fact'])

for url, name in consts.items():
    out.append("const %s = '%s';" % (name, url))
out.append('')

out.append('export function App() {')
out.append('    return <FileCard>')
out.append('        <Header title="%s"' % "Five to one")
fact_jsx = esc_jsx_text(links_to_jsx(ed['fact']))
out.append('            fact={`%s`}' % fact_jsx.replace('`','\\`'))
intro_jsx = esc_jsx_text(ed['intro'])
out.append('            intro="%s" />' % intro_jsx.replace('"','&quot;'))
out.append('        <Figure src={d57hero} alt="Abstract plate: a long boardroom table at night, papers at six places, five glasses upright, one chair pushed back from the table" caption="Abstract plate for edition 57." fit="cover" />')

for gi, g in enumerate(groups):
    out.append('')
    out.append('        <Group label="%s" heading>' % g['heading'].replace('"','&quot;'))
    out.append('            <Text>')
    for aid in ANCHORS.get(gi, []):
        out.append('                <Anchor id="%s" />' % aid)
    for bi, b in enumerate(g['blocks']):
        t = b['t']
        if gi == 1 and bi in FP_ANCHORS:
            for aid in FP_ANCHORS[bi]:
                out.append('                <Anchor id="%s" />' % aid)
        if t == 'p':
            strong = gi in (0, 1)
            detail = DETAIL.get(bi) if gi == 0 else None
            out.append(para_clean(b['html'], strong_prefix=strong, detail=detail))
        elif t == 'chart':
            svg = b['svg']
            if 'eaders and laggards' in svg:
                out.append('''                <BarChart label="Leaders and laggards among the large names this paper tracks, Monday 30 Nov - % vs Friday close, BSE official prints" orientation="bars" data={[
                    { label: 'Infosys', value: 2.80 },
                    { label: 'Kotak Bank', value: 2.39 },
                    { label: 'Shriram Finance', value: 1.54 },
                    { label: 'TCS', value: 1.13 },
                    { label: 'HCL Tech', value: 0.95 },
                    { label: 'JSW Steel', value: 0.91 },
                    { label: 'ONGC', value: -0.16 },
                    { label: 'Bajaj Auto', value: -0.62 },
                    { label: 'Voltas', value: -1.85 },
                ]} />''')
            elif 'Open lines' in svg:
                out.append('''                <Table
                    caption="Open lines, BSE official closes, Monday 30 November"
                    options={[
                        { number: 1, name: 'Kotak Mahindra Bank' },
                        { number: 2, name: 'ONGC' },
                        { number: 3, name: 'JSW Steel' },
                        { number: 4, name: 'Hindalco' },
                    ]}
                    rows={[
                        { label: 'Status', values: ['Watchlist - trigger held', 'Watchlist - inside coil, breakout leg not re-established', 'Watchlist - R:R fails screen', 'Watchlist - candidate strengthens'], best: 0 },
                        { label: 'Entry / trigger', values: ['Post-print strength above Rs 437.55 - held for a twenty-fourth session, close Rs 512.00 (+2.39%); day low 504.25', 'Breakout above 228 with crude holding - close Rs 223.85 (-0.16%), a twelfth session under the line; day high 225.90', 'Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,334.00 (+0.91%), the 1,370 target untouched', 'No verified entry zone yet - close Rs 924.40 (+0.07%), a third straight close above the 911-912 zone; day low dipped to 911.30'], },
                        { label: 'Stop / invalidation', values: ['Below Rs 420 shelves it', 'Coil floor Rs 218.50 (day low 222.20)', 'Under 1,158.95 breaks the floor', 'n/a (not a setup)'], },
                        { label: 'Target / objective', values: ['Structured-setup candidate', 'Coil top Rs 238.75', '5 November swing high near Rs 1,370', 'n/a'], },
                        { label: 'R:R at worst fill', values: ['n/a (not a setup)', 'below the screen', 'below the screen at current levels', 'n/a'], },
                        { label: 'Reference price', values: ['Rs 512.00 (Mon close)', 'Rs 223.85 (Mon close)', 'Rs 1,334.00 (Mon close)', 'Rs 924.40 (Mon close)'], },
                    ]}
                />''')
            else:
                out.append('''                <RangeChart
                    label="ONGC in rupees: coil floor to coil top, marker at Monday&#39;s close"
                    rows={[
                        { label: 'ONGC', low: 218.50, now: 223.85, high: 238.75, highlight: true },
                    ]}
                    range={[218.50, 238.75]}
                    scaleLabels={['218.50', '238.75']}
                />''')
        elif t == 'rows':
            out.append('                <Rows>')
            for it in b['items']:
                out.append('                    <Row number="%s" name="%s" detail="%s" />' % (it['n'], esc_jsx_text(it['title']).replace('"','&quot;'), esc_jsx_text(it['detail']).replace('"','&quot;')))
            out.append('                </Rows>')
        elif t == 'bullets':
            out.append('                <Bullets items={[')
            for it in b['items']:
                j = links_to_jsx(it).replace('"','\\"')
                out.append('                    "%s",' % j)
            out.append('                ]} />')
        elif t == 'closing':
            out.append('                <Closing>%s</Closing>' % esc_jsx_text(links_to_jsx(b.get('html', b.get('text','')))).strip())
    out.append('            </Text>')
    out.append('        </Group>')

out.append('    </FileCard>')
out.append('}')

open('/downloads/ed57paper-src-App.tsx', 'w').write('\n'.join(out) + '\n')
print('App.tsx generated:', len(out), 'lines;', len(consts), 'link consts')
