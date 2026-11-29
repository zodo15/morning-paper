#!/usr/bin/env python3
"""Generate the LR54 File App.tsx from longreads.json['54'], mirroring LR52's shape."""
import json, re

d = json.load(open('/downloads/morning-paper/editions-src/longreads.json'))
lr = d['55']

consts = {}
def const_name(url):
    if url in consts: return consts[url]
    n = 'U%d' % (len(consts)+1)
    consts[url] = n
    return n

def links_to_jsx(h):
    def rep(m):
        return '<TextLink href={%s}>%s</TextLink>' % (const_name(m.group(1)), m.group(2))
    return re.sub(r'<a href="([^"]+)" target="_blank" rel="noopener">([^<]+)</a>', rep, h)

for g in lr['groups']:
    for b in g['blocks']:
        if b.get('t') == 'p':
            links_to_jsx(b['html'])

out = []
out.append("import React from 'react';")
out.append("import { Closing, FileCard, Header, Heading, Figure, Paragraph, Text, TextLink } from '@instinct/files';")
out.append('')
out.append("import './style.css';")
out.append("import lr55hero from './photos/lr55-hero.jpg';")
out.append("import lr55int1 from './photos/lr55-int1.jpg';")
out.append("import lr55int2 from './photos/lr55-int2.jpg';")
out.append("import lr55int3 from './photos/lr55-int3.jpg';")
out.append('')
for url, name in consts.items():
    out.append("const %s = '%s';" % (name, url))
out.append('')
out.append('export function App() {')
out.append('    return <FileCard>')
out.append('        <Header title="%s"' % lr['title'])
out.append('            fact={`%s`}' % lr['fact'].replace('`', '\\`'))
out.append('            intro="%s" />' % "Six chapters: the riverbank, three acts and an ordinance, the holding company, the biggest offer India had seen, scale and the miss, and selling slices. The record here is the Ministry of Coal's history, Coal India's own archive and site, Gautam Chikermane's chapter for the Observer Research Foundation, VCCircle and the IPO record for the 2010 offer, Hindu BusinessLine for the latest year and the stake sale, CNBC-TV18 for the Mahanadi listing, and BSE's own prints for Friday's close.")
out.append('        <Figure src={lr55hero} alt="Abstract plate: a pithead frame and winding wheel in soft silhouette against a pale morning sky, a line of coal wagons below, one warm lamp still lit" caption="Abstract plate for the long read - the pithead, and the lamp." fit="cover" />')

figmap = {'lr55-int1': 'lr55int1', 'lr55-int2': 'lr55int2', 'lr55-int3': 'lr55int3'}
for g in lr['groups']:
    out.append('')
    out.append('        <Heading>%s</Heading>' % g['heading'])
    out.append('        <Text>')
    for b in g['blocks']:
        if b.get('t') == 'figure':
            key = b['img'].split('/')[-1].replace('.jpg','')
            out.append('        </Text>')
            out.append('        <Figure src={%s} alt="%s" caption="%s" />' % (figmap[key], b['alt'].replace('"','&quot;'), b['caption'].replace('"','&quot;')))
            out.append('        <Text>')
        else:
            out.append('            <Paragraph>%s</Paragraph>' % links_to_jsx(b['html'].strip()))
    out.append('        </Text>')

out.append('')
out.append("        <Closing>Sources read for this piece: the Ministry of Coal's history; Coal India's own archive and About Us page; Gautam Chikermane's chapter on coal nationalisation for the Observer Research Foundation, quoting Economic and Political Weekly; VCCircle's report on the 2010 offer and the chittorgarh IPO record; Hindu BusinessLine on the 2025-26 results, the production miss and the government's offer for sale; CNBC-TV18 on the Mahanadi listing; and BSE's official prints for Friday's close. The mafia-era verdict is the historians', quoted as theirs. Where sources disagree on a figure, the company's own current figure is used.</Closing>")
out.append('    </FileCard>;')
out.append('}')

open('/downloads/ed55lr-src-App.tsx', 'w').write('\n'.join(out) + '\n')
print('LR App.tsx generated:', len(out), 'lines;', len(consts), 'link consts')
