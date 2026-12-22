import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "SUN_MILE": "https://sunpharma.com/milestones-recognitions/",
 "SUN_AR": "https://sunpharma.com/wp-content/uploads/2026/07/Sun-Pharma_AR-2025-26.pdf",
 "SUN_Q2": "https://sunpharma.com/wp-content/uploads/2026/10/Press-Release-Sun-Pharma-Q2FY27-Financial-Result.pdf",
 "SUN_RAN": "https://sunpharma.com/wp-content/uploads/2020/12/Press-Release-Sun-Pharma-to-acquire-Ranbaxy.pdf",
 "SUN_ORG": "https://sunpharma.com/wp-content/uploads/2026/04/Press-Release-Sun-Pharma-signs-Definitive-Agreement-to-Acquire-Organon.pdf",
 "ORG_REL": "https://www.organon.com/news/sun-pharma-signs-definitive-agreement-to-acquire-organon/",
 "SUN_ABOUT": "https://sunpharma.com/about-us/",
 "DOJ_RAN": "https://www.justice.gov/archives/opa/pr/generic-drug-manufacturer-ranbaxy-pleads-guilty-and-agrees-pay-500-million-resolve-false",
 "SUN_HALOL_EIR": "https://sunpharma.com/wp-content/uploads/2020/12/Press-Release-Sun-Pharma-receives-EIR-for-Halol-facility.pdf",
 "SUN_HALOL_IA": "https://sunpharma.com/wp-content/uploads/2022/12/20221208-Update-on-Halol-facility-Import-Alert.pdf",
}

LINKS = {
 1: [("SUN_ORG","Sun's release of 27 April 2026"),("ORG_REL","Organon's release"),("SUN_ABOUT","Sun's About Us page")],
 2: [("SUN_MILE","Sun's milestones page")],
 3: [("SUN_Q2","Sun's Q2 FY27 release")],
 4: [("SUN_RAN","Sun's release of 6 April 2014")],
 5: [("DOJ_RAN","the US Department of Justice's release of 13 May 2013")],
 6: [("SUN_HALOL_EIR","Sun's release of 12 June 2018"),("SUN_HALOL_IA","its exchange update of 8 December 2022")],
 7: [("SUN_AR","Sun's annual report for FY26"),("SUN_Q2","its Q2 FY27 release")],
 8: [("SUN_ORG","Sun's release of 27 April 2026")],
 9: [("SUN_RAN","Sun's 2014 release"),("SUN_ORG","its 2026 release")],
 10: [("SUN_Q2","Sun's Q2 FY27 release on the integration status")],
}
RAW = {}
RAW = {}
RAW = {}

RAW = {}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr78-draft.md", encoding="utf-8").read().split("\n"):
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
 "title": "The second cheque",
 "fact": ("A Slow Burn long read, Tuesday 22 December 2026. In April, Sun Pharmaceutical Industries agreed to buy Organon and Co. for 14 dollars a share in cash, an enterprise value of 11.75 billion dollars, the largest acquisition attempted by an Indian pharmaceutical company. "
   "In April 2014 it bought Ranbaxy Laboratories for 4 billion dollars in an all-stock deal; Ranbaxy had pleaded guilty in the United States in May 2013 and agreed to pay 500 million dollars to resolve false claims, cGMP violations and false statements to the FDA. For the year ended 31 March 2026 Sun reported revenue from operations of 58,462 crore rupees and a net profit of 11,479.4 crore rupees."),
 "thumb": "photos/lr78-hero.jpg",
 "hero": {"img": "photos/lr78-hero.jpg",
          "alt": "Abstract plate: two pale rectangles of different size above a dark field, rendered as flat bands of colour",
          "caption": "Sun began in 1983 and grew by acquisition, beginning with Caraco Pharmaceutical Laboratories in the United States, which it completed to 100 per cent in 2010."},
 "groups": groups,
 "audio": {"full": "audio/lr78-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["78"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
