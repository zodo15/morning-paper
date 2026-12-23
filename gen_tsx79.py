import json, re, html, sys
R = '/downloads/morning-paper/editions-src/'
def esc(t):
    t = html.unescape(t)
    return t.replace('{','&#123;').replace('}','&#125;').replace('<','&lt;').replace('>','&gt;')
urls = []
def uid(u):
    if u not in urls: urls.append(u)
    return 'U%d' % (urls.index(u)+1)
tok = re.compile(r'<a\s+[^>]*?href="([^"]+)"[^>]*>(.*?)</a>|<(strong|b|em|i)>(.*?)</\3>', re.S)
def inline(h):
    out = []; pos = 0
    for m in tok.finditer(h):
        out.append(esc(h[pos:m.start()]))
        if m.group(1):
            out.append('<TextLink href={%s}>%s</TextLink>' % (uid(html.unescape(m.group(1))), esc(re.sub('<[^>]+>', '', m.group(2)))))
        else:
            tg = 'strong' if m.group(3) in 'bstrong' else 'em'
            out.append('<%s>%s</%s>' % (tg, esc(m.group(4)), tg))
        pos = m.end()
    out.append(esc(h[pos:]))
    s = ''.join(out)
    assert '<a ' not in s, s[:200]
    return s
def jstr(s): return json.dumps(s, ensure_ascii=False)
def attr(s): return "{%s}" % jstr(html.unescape(s))

BOARD = json.load(open(R + 'board-79.json'))

def board_table():
    opts = '\n'.join("                        { number: %d, name: %s }," % (o['number'], jstr(o['name'])) for o in BOARD['options'])
    rws = []
    for r in BOARD['rows']:
        vals = ', '.join(jstr(v) for v in r['values'])
        best = (', best: %d' % r['best']) if 'best' in r else ''
        rws.append("                        { label: %s, values: [%s]%s }," % (jstr(r['label']), vals, best))
    return ('                <Table\n'
            '                    caption=%s\n'
            '                    options={[\n%s\n                    ]}\n'
            '                    rows={[\n%s\n                    ]}\n'
            '                />') % (attr(BOARD['caption']), opts, '\n'.join(rws))

def range_chart():
    rg = BOARD['range']; row = rg['row']
    return ('                <RangeChart\n'
            '                    label=%s\n'
            '                    rows={[\n                        { label: %s, low: %s, now: %s, high: %s, highlight: true },\n                    ]}\n'
            '                    range={[%s, %s]}\n'
            '                    scaleLabels={[%s, %s]}\n'
            '                />') % (attr(rg['label']), jstr(row['label']), row['low'], row['now'], row['high'],
                                      rg['range'][0], rg['range'][1], jstr(rg['scaleLabels'][0]), jstr(rg['scaleLabels'][1]))

anch = iter(['s-route','s-front','s-markets','s-ipo','s-movers','s-corp','s-gold','s-ai','s-concept','s-board',None,'s-week','s-notes'])
d = json.load(open(R + 'day-79.json'))['edition']
body = []
for gi, g in enumerate(d['groups']):
    a = next(anch)
    body.append('        <Group label=%s heading>\n            <Text>' % attr(g['heading']))
    if a: body.append('                <Anchor id="%s" />' % a)
    for bi, b in enumerate(g['blocks']):
        t = b['t']
        if t == 'p':
            h = b['html']
            if gi == 0 and bi == 0:
                m = re.match(r'^(.+?\.)( .*)$', h, re.S)
                body.append('                <Paragraph><strong>%s</strong>%s</Paragraph>' % (esc(m.group(1)), inline(m.group(2))))
            else:
                body.append('                <Paragraph>%s</Paragraph>' % inline(h))
        elif t == 'chart' and g['heading'].startswith('Top movers'):
            data = [(m[0].strip(), float(m[1])) for m in re.findall(r'([A-Za-z][A-Za-z .&]*?)([+-]\d+\.\d+)%', b['svg'])]
            body.append('                <BarChart label="The session to Tuesday 22 December - per cent change on the day, BSE official prints" orientation="bars" data={[\n' + '\n'.join("                    { label: '%s', value: %.2f }," % x for x in data) + '\n                ]} />')
        elif t == 'chart' and g['heading'] == 'Setup board':
            if not b['svg'].startswith('<svg'):
                body.append(board_table())
            else:
                body.append(range_chart())
        elif t == 'rows':
            def plain(x): return re.sub('<[^>]+>', '', html.unescape(x))
            body.append('                <Rows>\n' + '\n'.join('                    <Row number=%s name=%s detail=%s />' % (attr(plain(i['n'])), attr(plain(i['title'])), attr(plain(i['detail']))) for i in b['items']) + '\n                </Rows>')
        elif t == 'bullets':
            body.append('                <Bullets items={[\n' + '\n'.join('                    %s,' % jstr(x) for x in b['items']) + '\n                ]} />')
        elif t == 'closing': body.append('                <Closing>%s</Closing>' % esc(b['html']))
        else: raise SystemExit('unhandled ' + t + g['heading'])
    body.append('            </Text>\n        </Group>\n')

P = urls[:]
paper = '''import { Bullets, Callout, Closing, FileCard, Group, Header, Heading, Paragraph, Rows, Row, Text, TextLink, BarChart, Figure, Table, RangeChart } from '@instinct/files';
import d76hero from './photos/plate-d79.png';

function Anchor({ id }: { id: string }) { return <span id={id} />; }

''' + '\n'.join("const U%d = %s;" % (i+1, jstr(u).replace('"', "'")) for i, u in enumerate(P)) + '''

export function App() {
    return <FileCard>
        <Header title="The regulator decided, and crude did the rest"
            fact={`%s`}
            intro=%s />
        <Figure src={d76hero} alt="Abstract plate: three flat bands of deep blue with two grids of pale panels, suggesting screens after dark" caption="Abstract plate for edition 79." fit="cover" />

''' % (d['fact'].replace('`', '\\`'), attr(d['intro'])) + '\n'.join(body) + '''    </FileCard>
}
'''
open('/downloads/ed79file/src/App.tsx', 'w').write(paper)
print('paper urls', len(P))

lr = json.load(open(R + 'longreads.json'))['79']
urls.clear()
lb = []
for gi, g in enumerate(lr['groups']):
    lb.append('        <Heading>%s</Heading>\n        <Text>' % esc(g['heading']))
    for b in g['blocks']:
        if b['t'] == 'p': lb.append('            <Paragraph>%s</Paragraph>' % inline(b['html']))
    lb.append('        </Text>')
_page = ('''import React from 'react';
import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';

import './style.css';
import lr77hero from './photos/lr79-hero.png';

''' + '\n'.join("const U%d = %s;" % (i+1, jstr(u).replace('"', "'")) for i, u in enumerate(urls)) + '''

export function App() {
    return <FileCard>
        <Header title=%s
            fact={`%s`}
            intro="__INTRO__" />


        <Figure src={lr77hero} alt=%s caption=%s fit="cover" />

''' % (attr(lr['title']), lr['fact'].replace('`', '\\`'), attr(lr['hero']['alt']), attr(lr['hero']['caption'])) + '\n'.join(lb) + '''

        <Closing>__CLOSING__</Closing>
    </FileCard>;
}
''')
_page = _page.replace('"__INTRO__"', jstr(lr['_intro'])).replace('__CLOSING__', esc(lr['_closing']))
open('/downloads/ed79lrfile/src/App.tsx', 'w').write(_page)
print('lr urls', len(urls))
