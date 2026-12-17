import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "RIOTINTO": "https://www.riotinto.com/en/news/releases/2026/hindalco-and-rio-tinto-sign-mou-to-explore-joint-venture-to-expand-smelting-capacity-in-india",
 "MAHAN": "https://www.hindalco.com/about-us/manufacturing/mahan",
 "LEGACY": "https://www.hindalco.com/about-us/legacy",
 "ICSOBA": "https://icsoba.org/assets/files/publications/2024/Papers/KN07%20-%20Journey%20of%20Hindalco%20as%20an%20Integrated%20Aluminium%20Producer.pdf",
 "NOVELIS_PM": "https://investors.novelis.com/news-events/press-releases/detail/427/hindalco-industries-ltd-and-novelis-inc-announce-an-agreement-for-hindalcos-acquisition-of-novelis-for-approximately-6-0-billion",
 "MINT_REFIN": "https://www.livemint.com/Companies/LwopDJqtvV3XBRVycqh8jP/Hindalco-borrows-982-mn-to-refinance-Novelis-buyout.html",
 "ET09": "https://www.adityabirla.com/media/media-reports/buying-novelis-was-the-right-decision/",
 "ALERIS": "https://www.hindalco.com/media/press-releases/hindalco-novelis-completes-acquisition-of-aleris",
 "IPO_WD": "https://www.renaissancecapital.com/IPO-Center/News/107144/us-based-aluminum-company-novelis-withdraws-878-million-ipo",
 "Q4FY26": "https://www.hindalco.com/media/press-releases/hindalco-results-q4-fy26",
 "Q2FY27": "https://www.hindalco.com/media/press-releases/hindalco-results-q2fy27",
}

LINKS = {
 1: [("RIOTINTO","Rio Tinto's release"),("MAHAN","Hindalco's page for the plant")],
 2: [("ICSOBA","the ICSOBA paper"),("LEGACY","the company's own history")],
 3: [("LEGACY","the company's own history"),("ICSOBA","the ICSOBA paper")],
 4: [("NOVELIS_PM","the joint announcement of 11 February 2007"),("LEGACY","Hindalco's own history")],
 5: [("MINT_REFIN","Reuters' report of the refinancing, carried by Livemint"),("ET09","The Economic Times interview of 20 May 2009")],
 6: [("ICSOBA","the ICSOBA paper"),("MAHAN","Hindalco's page for Mahan")],
 7: [("ALERIS","Hindalco's completion announcement"),("IPO_WD","Renaissance Capital's record of the withdrawal")],
 8: [("Q4FY26","Hindalco's results release for the year ended 31 March 2026")],
 9: [("Q2FY27","Hindalco's results release for the quarter ended 30 September 2026")],
 10: [("RIOTINTO","Rio Tinto's release of 16 December"),("MAHAN","Hindalco's Mahan page")],
}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr73-draft.md", encoding="utf-8").read().split("\n"):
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
 "title": "Forty years of paying for it",
 "fact": ("A Slow Burn long read, Thursday 17 December 2026. Hindalco and Rio Tinto signed a memorandum of understanding on 16 December to explore a joint venture adding about 375,000 tonnes a year of aluminium smelting capacity at Hindalco's Mahan plant. "
   "The memorandum is small and commits nobody. The company behind it is the story: G.D. Birla's 1958 smelter at Renukoot, a 6 billion dollar purchase in 2007 that was larger than the buyer, a refinancing negotiated in the wreckage of 2008, a rights issue the founders had to cover, a second acquisition in 2020 at a seventh of the multiple, a fire year, and last month the best quarter in its history."),
 "thumb": "photos/lr73-hero.jpg",
 "hero": {"img": "photos/lr73-hero.jpg",
          "alt": "Abstract plate: a smelter potline at night, rows of cells under amber light with a cooling tower behind",
          "caption": "Hindalco's Mahan smelter in Singrauli runs 371,000 tonnes a year on Aluminium Pechiney's AP-36 technology and 900 megawatts of captive power."},
 "groups": groups,
 "audio": {"full": "audio/lr73-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["73"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
