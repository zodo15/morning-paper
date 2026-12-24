import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "ET_LETTER": "https://www.eternal.com/blog/q2fy27/",
 "ET_FILING": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/cbfbd146-6a68-43d6-9cbc-dfb7d0f50fd0.pdf",
 "REUTERS_RENAME": "https://www.reuters.com/business/retail-consumer/india-food-delivery-platform-zomato-rebrand-eternal-unveils-new-logo-2025-02-06/",
 "ET_INTRO": "https://www.eternal.com/letter.pdf",
}
LINKS = {
 1: [("ET_LETTER","Eternal's Q2 FY27 shareholders' letter"),("ET_FILING","the exchange filing of the same letter")],
 2: [("REUTERS_RENAME","Reuters on the rebrand"),("ET_INTRO","the company's letter of introduction")],
 3: [("ET_LETTER","the Q2 FY27 letter")],
 4: [("ET_LETTER","the same letter")],
 5: [("ET_LETTER","the same letter")],
 6: [("ET_LETTER","the same letter")],
 7: [("ET_LETTER","the same letter")],
 8: [("ET_LETTER","the same letter"),("ET_FILING","the results table in the filing")],
 9: [("ET_LETTER","the same letter")],
 10: [("ET_LETTER","the Q2 FY27 letter")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr80-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The store that answers in ten minutes",
 "fact": ("A Slow Burn long read, Thursday 24 December 2026. Eternal, formerly Zomato, reported for the quarter to September 2026 consolidated adjusted revenue of 24,621 crore rupees, up 76 per cent from a year earlier and 19 per cent from the previous quarter, with consumer net order value of 35,644 crore rupees, up 54 per cent, and adjusted EBITDA of 666 crore rupees, up 197 per cent. "
   "Quick commerce order value at Blinkit was 20,940 crore rupees, up 79.3 per cent, with 308 net new stores taking the count to 2,751 and a first quarterly operating profit of 184 crore rupees against a 156 crore loss a year earlier; food delivery order value was 11,445 crore rupees, up 21.5 per cent. "
   "The company renamed itself Eternal in February 2025 and comprises Zomato, Blinkit, District and Hyperpure."),
 "thumb": "photos/lr80-hero.jpg",
 "hero": {"img": "photos/lr80-hero.jpg",
          "alt": "Abstract plate: a dense grid of pale squares over deep green bands, one column brighter than the rest",
          "caption": "Blinkit's 2,751 stores each answer inside a ten-minute window; the company's own argument is that no software agent can pick the item."},
 "groups": groups,
 "audio": {"full": "audio/lr80-full.mp3", "durations": {}, "times": {}},
}
lr['_closing'] = ' '.join(open('/tmp/lr80_closing.txt', encoding='utf-8').read().split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["80"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
