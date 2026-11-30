#!/usr/bin/env python3
"""Generate the LR54 File App.tsx from longreads.json['54'], mirroring LR52's shape."""
import json, re

d = json.load(open('/downloads/morning-paper/editions-src/longreads.json'))
lr = d['56']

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
out.append("import lr56hero from './photos/lr56-hero.jpg';")
out.append("import lr56int1 from './photos/lr56-int1.jpg';")
out.append("import lr56int2 from './photos/lr56-int2.jpg';")
out.append("import lr56int3 from './photos/lr56-int3.jpg';")
out.append('')
for url, name in consts.items():
    out.append("const %s = '%s';" % (name, url))
out.append('')
out.append('export function App() {')
out.append('    return <FileCard>')
out.append('        <Header title="%s"' % lr['title'])
out.append('            fact={`%s`}' % lr['fact'].replace('`', '\\`'))
out.append('            intro="%s" />' % "Six chapters: the geologist's letter, three weeks, Sakchi to Jamshedpur, welfare before law, the Corus auction, and the furnace that outgrew the town. The record here is Tata Steel's own heritage archive, centenary record, foundation-day release, FY26 production figures and the chairman's AGM speech.")
out.append('        <Figure src={lr56hero} alt="Abstract plate: a blast furnace silhouette against a pale early sky, the rooftops of a small town below it, one lit window" caption="Abstract plate for the long read - the furnace, and the town." fit="cover" />')

figmap = {'lr56-int1': 'lr56int1', 'lr56-int2': 'lr56int2', 'lr56-int3': 'lr56int3'}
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
out.append("        <Closing>Sources read for this piece: Tata Steel's heritage archive and foundation-day release; its centenary record of 2007; its FY26 production and delivery volumes; and the chairman's speech at the 119th AGM. The auction details - the 455-pence opening, CSN's counters and the final 608 pence - are in the company's centenary account. Where dates vary between tellings, the company's own archive is used.</Closing>")
out.append('    </FileCard>;')
out.append('}')

open('/downloads/ed56lr-src-App.tsx', 'w').write('\n'.join(out) + '\n')
print('LR App.tsx generated:', len(out), 'lines;', len(consts), 'link consts')
