import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "ABOUT": "https://gokaldasexports.com/",
 "PRES": "https://gokaldasexports.com/uploads/2026/11/Investor-Presentation-2QFY27-Gokaldas-Exports.pdf",
 "BL_Q2": "https://www.thehindubusinessline.com/companies/gokaldas-exports-q2-pat-rises-over-fivefold-to-41-crore/article71673117.ece",
 "ET19": "https://economictimes.indiatimes.com/industry/cons-products/garments-/-textiles/how-sivaramakrishnan-ganapathi-knit-the-biggest-revival-story-of-indias-apparel-export-industry/articleshow/69389940.cms",
 "OB20": "https://www.outlookbusiness.com/strategy/feature/once-shabby-gokaldas-exports-now-wears-a-savvier-more-moneyed-look-6068",
 "ET22": "https://m.economictimes.com/industry/cons-products/garments-/-textiles/after-turnaround-gokaldas-shifts-gear-beefs-up-board-with-3-ind-directors/articleshow/95128986.cms",
 "STANFORD": "https://www.gsb.stanford.edu/faculty-research/case-studies/gokaldas-exports-challenge-change",
 "PIB": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349658&lang=1&reg=3",
 "BHAV15": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261215_F_0000.CSV",
}

LINKS = {
 1: [("PRES","the company's Q2FY27 investor presentation"),("ABOUT","its own site")],
 2: [("ABOUT","the company's own site"),("ET19","The Economic Times' 2019 account")],
 3: [("ET19","The Economic Times' 2019 account"),("ET22","its 2022 report on the stake purchase")],
 4: [("OB20","Outlook Business's 2020 feature"),("ET22","The Economic Times on the 2017 purchase")],
 5: [("ET19","The Economic Times' 2019 account"),("STANFORD","Stanford's case study")],
 6: [("ET19","The Economic Times' 2019 account")],
 7: [("ET19","The Economic Times' 2019 account")],
 8: [("PRES","the company's consolidated summary in the Q2FY27 presentation")],
 9: [("PRES","the Q2FY27 presentation"),("BL_Q2","The Hindu BusinessLine's report of the quarter")],
 10: [("PIB","the PIB release"),("BHAV15","BSE's bhavcopy for 15 December")],
}


def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr72-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))

lr = {
 "title": "Forty-two rupees a share",
 "fact": ("A Slow Burn long read, Wednesday 16 December 2026. Gokaldas Exports was set up in Bengaluru in 1979, bought by Blackstone in 2007 at 275 rupees a share and sold by Blackstone in 2017 at 42, an 84 per cent write-down after a decade in which its dollar revenue halved. "
   "What happened next is the story: a new owner, a new chief executive hired from Idea Cellular, a list of ordinary industrial fixes, and a company that now earns four times the revenue it earned when it was written off, on the day an interim trade agreement promises Indian apparel a four-point tariff advantage over Vietnam."),
 "thumb": "photos/lr72-hero.jpg",
 "hero": {"img": "photos/lr72-hero.jpg",
          "alt": "Abstract plate: a garment factory floor at dusk, rows of sewing machines under fluorescent light and bolts of fabric in the foreground",
          "caption": "Gokaldas Exports dates itself as an apparel manufacturer since 1979, with 92 million pieces of annual capacity today."},
 "groups": groups,
 "audio": {"full": "audio/lr71-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["72"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
