import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "KAY_RESULTS": "https://www.kaynestechnology.co.in/doc/Regulation-46-of-sebi-lodr-regulation/UnauditedFinancialResultsQ2-26_27.pdf",
 "KAY_AR": "https://www.kaynestechnology.co.in/doc/Codes-and-Policies/Annual%20Report%20FY2022-23%2023082023.pdf",
 "KAY_IPO": "https://nsearchives.nseindia.com/corporate/FP_INE918Z01012_17NOV2022.pdf",
 "PM_SANAND": "https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-the-kaynes-semicon-plant-at-sanand-gujarat/",
 "AOS": "https://www.aosmd.com/sites/default/files/2026-04/Kaynes-AOS_PR.pdf",
 "BL_CAP": "https://www.thehindubusinessline.com/info-tech/kaynes-semicon-ramps-up-sanand-plant-with-23-billion-unit-annual-capacity/article71480703.ece",
 "BL_INAUG": "https://www.thehindubusinessline.com/info-tech/pm-modi-unveils-kaynes-semicon-osat-facility-in-gujarat-calls-it-bridge-between-sanand-silicon-valley/article70806427.ece",
}
LINKS = {
 1: [("KAY_RESULTS","the company's results filing for the September quarter")],
 2: [("KAY_AR","the annual report for FY2022-23"),("KAY_IPO","the offer document for the 2022 listing")],
 3: [("PM_SANAND","the Prime Minister's office release"),("BL_INAUG","BusinessLine's report of the inauguration")],
 4: [("KAY_RESULTS","the results filing for the September quarter")],
 5: [("KAY_RESULTS","the notes in the results filing for the September quarter")],
 6: [("KAY_RESULTS","the results filing for the September quarter")],
 7: [],
 8: [("KAY_RESULTS","the results filing for the September quarter")],
 9: [("KAY_RESULTS","the results filing for the September quarter")],
 10: [("AOS","Alpha and Omega Semiconductor's production release"),("BL_CAP","BusinessLine on the plant's capacity")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr82-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The board maker that bet on a factory",
 "fact": ("A Slow Burn long read, Saturday 26 December 2026. Kaynes Technology, established in Coimbatore in 1988 and listed in November 2022, reported revenue from operations of 9,462.12 million rupees for the quarter to September 2026 against 9,121.25 million a year earlier, growth of about 3.7 per cent, and profit for the period of 398.00 million rupees against 1,157.11 million. "
   "Finance costs for the quarter were 371.36 million rupees against 132.63 million. The filing restates earlier periods because revenue had been recognised before transfer of control was complete and costs had been capitalised under a revenue contract. "
   "The company's Sanand plant in Gujarat, inaugurated by the Prime Minister, packages semiconductors for customers including Alpha and Omega Semiconductor."),
 "thumb": "photos/lr82-hero.jpg",
 "hero": {"img": "photos/lr82-hero.jpg",
          "alt": "Abstract plate: a single bright horizontal bar above wide bands of dark steel blue",
          "caption": "Kaynes built an outsourced semiconductor assembly and test plant at Sanand on a 49-acre site, reported to have cost about 3,300 crore rupees."},
 "groups": groups,
 "audio": {"full": "audio/lr82-full.mp3", "durations": {}, "times": {}},
}
lr['_closing'] = ' '.join(open('/tmp/lr82_closing.txt', encoding='utf-8').read().split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["82"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
