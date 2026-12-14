import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "ABOUT": "https://www.britannia.co.in/about-us",
 "LHI": "https://www.livehistoryindia.com/story/eras/britannia",
 "BS09": "https://www.business-standard.com/article/companies/tiger-issue-tamed-wadias-get-britannia-from-danone-109041500022_1.html",
 "IE09": "https://indianexpress.com/article/news-archive/web/danone-to-sell-25-48-stake-in-britannia-to-wadia-group/",
 "MINT25": "https://www.livemint.com/companies/varun-berry-resignation-britannia-industries-rakshit-hargave-11762784919253.html",
 "BS26": "https://www.business-standard.com/markets/capital-market-news/britannia-industries-appoints-rakshit-hargave-as-ceo-md-126031600339_1.html",
 "FORBES": "https://www.forbesindia.com/article/real-issue/britannias-biggest-story-is-margin-md-varun-berry/62137/1",
 "CNBC26": "https://www.cnbctv18.com/market/britannia-q4-profit-rises-21-6-board-recommends-rs-90-5-final-dividend-ws-l-19901409.htm",
 "ET_Q2": "https://economictimes.indiatimes.com/markets/stocks/earnings/britannia-industries-q2-results-profit-rises-11-yoy-to-rs-726-crore-revenue-grows-16/articleshow/135575248.cms",
 "FORTUNE": "https://www.fortuneindia.com/business-news/inflation-is-here-to-stay-says-britannia-ceo-more-price-hikes-in-the-works-as-35-increase-falls-short/169583",
 "S18": "https://www.storyboard18.com/brand-marketing/britannia-signals-further-price-hikes-as-input-costs-remain-elevated-114277.htm",
 "CALL": "https://compoundingai.in/market-news/britannia-q2-fy27-earnings-call",
 "ET_REL": "https://m.economictimes.com/industry/cons-products/fmcg/the-great-indian-biscuit-battle-begins-can-reliance-crack-the-code/amp_articleshow/135632040.cms",
 "MINT_PARLE": "https://www.livemint.com/companies/company-results/india-parle-biscuits-mondelez-fy25-results-market-leader-britannia-industries-11768469446380.html",
 "BHAV14": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261214_F_0000.CSV",
}

LINKS = {
 1: [("ABOUT","the company's own account of its founding"),("LHI","Live History India's history")],
 2: [("LHI","Live History India's history")],
 3: [("BS09","Business Standard's report of the 2009 settlement"),("IE09","The Indian Express on its mechanics")],
 4: [("FORBES","Forbes India's 2020 interview with Varun Berry"),("ABOUT","the company's about page")],
 5: [("MINT25","Mint's report of the resignation"),("BS26","Business Standard on the appointment")],
 6: [("CNBC26","CNBC-TV18's report of the annual results"),("ET_Q2","The Economic Times on the September quarter"),("CALL","the earnings-call summary")],
 7: [("CALL","the earnings-call summary"),("FORTUNE","Fortune India's account of the call"),("S18","Storyboard18's report")],
 8: [("ET_REL","The Economic Times on Reliance's entry"),("MINT_PARLE","Livemint on Parle's and Mondelez's FY25 results")],
 9: [("BHAV14","BSE's official bhavcopy for 14 December"),("ET_Q2","The Economic Times"),("CALL","the earnings call")],
 10: [("CALL","the earnings call"),("FORTUNE","Fortune India"),("BHAV14","BSE's bhavcopy for 14 December")],
}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr71-draft.md", encoding="utf-8").read().split("\n"):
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
 "title": "Two hundred and ninety-five rupees",
 "fact": ("A Slow Burn long read, Tuesday 15 December 2026. Britannia was founded in Calcutta in 1892 with 295 rupees. "
   "A century later it nearly lost the right to its own Tiger brand in a French joint venture, bought control back in 2009 for about 893 crore rupees, "
   "and then spent twelve years being turned into a machine for taking cost out of everything, until its architect resigned in a week in November 2025. "
   "On Monday its food costs printed 9.04 per cent higher than a year earlier. This is the story of what happens when the cost machine meets the cost."),
 "thumb": "photos/lr71-hero.jpg",
 "hero": {"img": "photos/lr71-hero.jpg",
          "alt": "Abstract plate: a biscuit factory line at a low angle, rows of round biscuits on a conveyor and a worker's flour-dusted hands in the foreground",
          "caption": "Britannia was established in Calcutta in 1892; packaged sliced bread did not arrive until 1954."},
 "groups": groups,
 "audio": {"full": "audio/lr71-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["71"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
