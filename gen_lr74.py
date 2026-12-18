import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "DIXON_FILING": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/d7b8fffb-7a5f-4efa-9241-482c5d765f1d.pdf",
 "ET_PLI": "https://economictimes.indiatimes.com/industry/cons-products/electronics/dixon-has-1110-crore-pli-incentive-pending-chairmans-son-named-executive-director/articleshow/135364348.cms",
 "DIXON_SITE": "https://dixoninfo.com/",
 "PIB_PLI": "https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=200572",
 "FORBES": "https://www.forbesindia.com/article/2022-manufacturing-special/dixon-technologies-from-a-single-factory-in-1993-to-a-rs-10700-crore-electronic-manufacturer-for-the-world/77859/1",
}

LINKS = {
 1: [("DIXON_FILING","Dixon's outcome filing on BSE for the quarter ended 30 September 2026"),("ET_PLI","The Economic Times' report of it")],
 2: [("FORBES","Forbes India's 2022 profile of the company"),("DIXON_SITE","Dixon's own site")],
 3: [("FORBES","Forbes India's profile")],
 4: [("FORBES","Forbes India's profile")],
 5: [("FORBES","Forbes India's profile"),("DIXON_SITE","Dixon's own site")],
 7: [("DIXON_FILING","Dixon's outcome filing"),("ET_PLI","The Economic Times' report of it")],
 8: [("PIB_PLI","the Press Information Bureau's release on the scheme"),("ET_PLI","The Economic Times' report of the receivable")],
 9: [("FORBES","Forbes India's profile"),("DIXON_FILING","Dixon's outcome filing")],
 10: [("DIXON_FILING","Dixon's outcome filing of 30 October"),("ET_PLI","The Economic Times' report of it")],
}

RAW = {
 6: " (the financial highlights of the company's annual report for the year ended 31 March 2026, page 200, and note 4 of its September-quarter filing).",
}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr74-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur); n += 1; continue
    if cur is None: continue
    if n in RAW:
        sfx = RAW[n]
    else:
        pairs = LINKS.get(n, [])
        sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))

lr = {
 "title": "A dollar fifty a set",
 "fact": ("A Slow Burn long read, Friday 18 December 2026. Dixon Technologies reported revenue from operations of 21,793.64 crore rupees for the quarter ended 30 September 2026, up 46.7 per cent, and net profit of 410.87 crore, down 44.9 per cent. "
   "The company behind those numbers started in 1993 on a 10,000 square foot rented plot in Noida with fifteen employees and fifteen lakh rupees borrowed from the founder's father, and its first order was a few thousand television sets at a dollar fifty each. "),
 "thumb": "photos/lr74-hero.jpg",
 "hero": {"img": "photos/lr74-hero.jpg",
          "alt": "Abstract plate: a wall of screens in staggered rows above a dark assembly floor, rendered as flat bands of colour",
          "caption": "Dixon runs 30 manufacturing facilities and seven research and development centres, making televisions, washing machines, lighting, mobile phones and printed circuit boards for more than 100 brands."},
 "groups": groups,
 "audio": {"full": "audio/lr74-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["74"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
