#!/usr/bin/env python3
"""Generate the LR57 File App.tsx from longreads.json['57'], mirroring LR56's shape."""
import json, re

d = json.load(open('/downloads/morning-paper/editions-src/longreads.json'))
lr = d['57']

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
out.append("import lr57hero from './photos/lr57-hero.jpg';")
out.append("import lr57int1 from './photos/lr57-int1.jpg';")
out.append("import lr57int2 from './photos/lr57-int2.jpg';")
out.append("import lr57int3 from './photos/lr57-int3.jpg';")
out.append('')
for url, name in consts.items():
    out.append("const %s = '%s';" % (name, url))
out.append('')
out.append('export function App() {')
out.append('    return <FileCard>')
out.append('        <Header title="%s"' % lr['title'])
out.append('            fact={`%s`}' % lr['fact'].replace('`', '\\`'))
out.append('            intro="%s" />' % "Six chapters: the middleman, the strike, the engineer who meant to leave, the flood, the film the farmers paid for, and the lakh crore owned by 36 lakh farmers. The record here is the co-operative's own account and Kurien obituary, NDDB's Operation Flood record and movement history, IBEF's White Revolution case study, Amul's telling of the butter girl, the BBC on Manthan, and moneycontrol's report on the FY26 announcement.")
out.append('        <Figure src={lr57hero} alt="Abstract plate: rows of brass milk cans on a village collection platform at first light, one farmer&#39;s silhouette lifting a can onto a scale" caption="Abstract plate for the long read - the collection platform where it all began." fit="cover" />')

figmap = {'lr57-int1': 'lr57int1', 'lr57-int2': 'lr57int2', 'lr57-int3': 'lr57int3'}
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
out.append("        <Closing>Sources read for this piece: the co-operative's own account of the Amul model and its obituary for Dr Kurien; NDDB's record of Operation Flood and its history of the dairy movement; IBEF's White Revolution case study; Amul's own telling of the butter-girl campaign; the BBC on Manthan; and moneycontrol's report on the FY26 results announcement. One telling dates the butter launch to 1945, before the co-operative existed; no butter launch year is printed.</Closing>")
out.append('    </FileCard>;')
out.append('}')

open('/downloads/ed57lr-src-App.tsx', 'w').write('\n'.join(out) + '\n')
print('LR App.tsx generated:', len(out), 'lines;', len(consts), 'link consts')
