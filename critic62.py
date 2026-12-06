import json,re,html
R='editions-src/'
def flat(h):
    h=re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r'\2 [\1]', h or '')
    return html.unescape(re.sub(r'<[^>]+>','',h))
d=json.load(open(R+'day-62.json'))
ed=d['edition']
out=['# ED62 PAPER (Sun 6 Dec 2026)', flat(ed['fact']), flat(ed['intro']),'']
for g in ed['groups']:
    out.append('\n## '+g['heading'])
    for b in g['blocks']:
        if b['t']=='p': out.append(flat(b['html']))
        elif b['t']=='chart': out.append('[chart: '+flat(re.sub('<[^>]+>',' ',b['svg']))[:400]+']')
        elif b['t']=='rows':
            for i in b['items']: out.append(i['title']+': '+flat(i['detail']))
        elif b['t']=='bullets':
            for x in b['items']: out.append('- '+flat(x))
lr=json.load(open(R+'longreads.json'))['62']
out+=['\n\n# ED62 LONG READ: '+lr['title'], flat(lr['fact'])]
for g in lr['groups']:
    out.append('\n## '+g['heading'])
    for b in g['blocks']:
        if b['t']=='p': out.append(flat(b['html']))
        elif b['t']=='figure': out.append('[photo: '+b['caption']+']')
open('/downloads/ed62-critic-packet.txt','w').write('\n'.join(out))
print(len(out), 'lines')
