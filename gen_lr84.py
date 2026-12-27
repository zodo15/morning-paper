import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "APAR_Q2": "https://apar.com/wp-content/uploads/2026/10/Outcome-Q2FY27.pdf",
 "APAR_FIN": "https://apar.com/wp-content/uploads/2026/10/Financials_q2fy27_RPT.pdf",
 "APAR_CALL": "https://apar.com/wp-content/uploads/2026/10/Earnings-Call-Update-Q2FY27.pdf",
 "APAR_AR": "https://apar.com/wp-content/uploads/2025/07/Integrated-Annual-Report-2024-25.pdf",
}
LINKS = {
 1: [("APAR_Q2","the September-quarter results filing")],
 2: [("APAR_AR","the Integrated Annual Report for 2024-25"),("APAR_Q2","the September-quarter results filing")],
 3: [("APAR_AR","the Integrated Annual Report for 2024-25")],
 4: [("APAR_Q2","the September-quarter results filing")],
 5: [("APAR_Q2","the September-quarter results filing"),("APAR_CALL","the earnings call update")],
 6: [("APAR_Q2","the September-quarter results filing")],
 7: [("APAR_Q2","the September-quarter results filing")],
 8: [("APAR_Q2","the September-quarter results filing"),("APAR_AR","the Integrated Annual Report for 2024-25")],
 9: [("APAR_Q2","the September-quarter results filing")],
 10: [("APAR_Q2","the September-quarter results filing"),("APAR_FIN","the financial statements for the same period")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr84-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The conductor maker that lost America and grew anyway",
 "fact": ("A Slow Burn long read, Monday 28 December 2026. Apar Industries, incorporated in 1989 with its registered office in Vadodara, reported consolidated revenue of 6,931 crore rupees for the quarter to September 2026, up 21.3 per cent, with domestic revenue up 34.3 per cent, export revenue down 3.3 per cent and United States revenue down 29.7 per cent. "
   "EBITDA was 787 crore rupees and profit after tax 447 crore, up 77.8 per cent. Conductor volumes fell 9.2 per cent while conductor revenue rose 21.1 per cent, and the pending order book stood at 12,025 crore rupees, 51 per cent of it export. "
   "The company describes itself as the world's largest aluminium and alloy conductor manufacturer."),
 "thumb": "photos/lr84-hero.jpg",
 "hero": {"img": "photos/lr84-hero.jpg",
          "alt": "Abstract plate: a single bright horizontal bar above wide bands of dark steel blue",
          "caption": "Apar runs 11 plants and describes itself as the world's largest aluminium and alloy conductor manufacturer, the third largest transformer oil manufacturer and India's largest exporter of speciality and renewable cables."},
 "groups": groups,
 "audio": {"full": "audio/lr84-full.mp3", "durations": {}, "times": {}},
}
lr['_closing'] = ' '.join(open('/tmp/lr84_closing.txt', encoding='utf-8').read().split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["84"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
