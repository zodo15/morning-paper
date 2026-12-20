import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "INDIGO_TOI": "https://timesofindia.indiatimes.com/business/india-business/days-after-us-trade-deal-indigo-board-approves-execution-of-record-cfm-order/articleshow/136882222.cms",
 "INDIGO_MOU": "https://www.goindigo.in/press-releases/indigo-cfm-sign-mou-for-1000-leap-1a-engines.html",
 "INDIGO_2006": "https://www.goindigo.in/press-releases/2006/july.html",
 "INDIGO_FY26": "https://www.goindigo.in/press-releases/indigo-fy2026-capacity-and-income-growth.html",
 "INDIGO_AR": "https://www.goindigo.in/content/dam/s6web/in/en/assets/investor-relations/policies/2026/annual_report_FY26.pdf",
}

LINKS = {
 1: [("INDIGO_TOI","The Times of India's report of the board approval"),("INDIGO_MOU","IndiGo's July release on the memorandum"),("INDIGO_FY26","its results release for the year ended 31 March 2026")],
 2: [("INDIGO_2006","IndiGo's own launch releases"),("INDIGO_AR","its annual report for FY26")],
 3: [("INDIGO_2006","IndiGo's release of 28 and 31 July 2006")],
 4: [("INDIGO_2006","IndiGo's own account of the single-type decision"),("INDIGO_AR","the FY26 annual report")],
 5: [("INDIGO_AR","the FY26 annual report and the managing director's message")],
 6: [("INDIGO_FY26","IndiGo's results release for the year ended 31 March 2026")],
 7: [("INDIGO_MOU","IndiGo's release on the CFM memorandum"),("INDIGO_TOI","The Times of India")],
 8: [("INDIGO_AR","the FY26 annual report")],
 9: [("INDIGO_FY26","IndiGo's results release")],
 10: [("INDIGO_AR","the FY26 annual report"),("INDIGO_MOU","IndiGo's CFM release")],
}

RAW = {}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr76-draft.md", encoding="utf-8").read().split("\n"):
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
 "title": "One type of airplane",
 "fact": ("A Slow Burn long read, Sunday 20 December 2026. On Saturday IndiGo's board approved execution of its agreements with CFM International for more than 1,000 LEAP-1A engines to power 510 Airbus A320neo family aircraft, and for a dedicated engine MRO facility in India. "
   "The order was announced in July; what changed is that the agreements became definitive. For the year ended 31 March 2026 the airline reported total income of 89,513 crore rupees, up 6.4 per cent, capacity up 9.5 per cent, and a net loss of 2,394 crore rupees against a profit of 7,502 crore excluding foreign exchange and exceptional items."),
 "thumb": "photos/lr76-hero.jpg",
 "hero": {"img": "photos/lr76-hero.jpg",
          "alt": "Abstract plate: a row of identical pale rectangles receding above a dark floor, rendered as flat bands of colour",
          "caption": "IndiGo began revenue operations on 31 July 2006 with 100 Airbus A320 family aircraft on order and one aircraft type for the whole fleet."},
 "groups": groups,
 "audio": {"full": "audio/lr76-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["76"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
