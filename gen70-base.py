import json, re, sys

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "FED": "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm",
 "AP_FTA": "https://apnews.com/article/canada-india-modi-trade-0c29d2d0c4c480d482257a476b321ade",
 "HINDU_MODI": "https://www.thehindu.com/news/international/pm-narendra-modi-four-nation-tour-canada-toronto-rally-mark-carney-trade-deal-us-belgium-live-updates-december-12-2026/article71806755.ece",
 "PIB_ACTS": "https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=161045&lang=1&reg=3",
 "HINDU_ASSENT": "https://www.thehindu.com/news/national/president-murmu-gives-assent-to-delimitation-bills/article71807725.ece",
 "LIVELAW": "https://www.livelaw.in/top-stories/president-gives-assent-to-constitution-107th-amendment-delimitation-acts-562316",
 "PIB_CENSUS": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2133845&lang=1&reg=3",
 "DJ_BRENT": "https://www.morningstar.com/news/dow-jones/202612116081/front-month-ice-brent-crude-fell-749-this-week-to-settle-at-8477-data-talk",
 "REUT_OIL": "https://bunkerist.com/en/oil-prices-fell-on-friday-pressured-by-rising-inventories-and-concerns-over-a-potential-slowdown-in-the-u-s-economy/",
 "DTN": "https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/11/oil-futures-7-week-amid-middle-east",
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/large-caps-lead-recovery-as-falling-crude-lifts-sentiment-nifty-sensex-end-near-days-high/article71803992.ece",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/fiis-turn-net-sellers-at-%E2%82%B9444-crore-on-december-11-diis-buy-%E2%82%B91272-crore-20053072.htm",
 "BL_FX": "https://www.thehindubusinessline.com/markets/forex/rupee-gains-on-week-as-oil-prices-drop-ai-worries-draw-foreign-flows/article71803600.ece",
 "CM_AUTO": "https://www.capitalmarket.com/markets/news/post-session-news/quick-wrap-nifty-auto-index-records-a-surge-of-1-64/1754236",
 "STAR_US": "https://www.star.com.my/news/world/2026/12/12/us-stocks-close-mixed",
 "KITCO": "https://www.kitco.com/news/article/2026-12-11/gold-reclaims-3700-silver-recovers-falling-oil-prices-temper-inflation",
 "INVLIVE": "https://investinglive.com/stocks/nasdaq-rebounds-but-u-s-stocks-fall-for-the-week/",
 "EDGE_ASIA": "https://edgeconsultancykw.com/asia-market-wrap-11-december-2026/",
 "EDGE_EU": "https://edgeconsultancykw.com/europe-market-wrap-11-december-2026/",
 "BT_ANTH": "https://www.businesstimes.com.sg/companies-markets/anthropic-set-wall-streets-verdict-post-ipo-doubts-fade",
 "ANTHDAY1": "https://leverageshares.com/us/anthropic-stock-news/anthropic-stock-price-day-one/",
 "NSCALE": "https://finance.yahoo.com/technology/ai/articles/coreweave-oracle-nebius-stocks-fall-112210287.html",
 "BL_IPO_SUB": "https://www.thehindubusinessline.com/markets/incred-holdings-ipo-subscribed-over-2x-veritas-finance-booked-73-so-far-on-final-day/article71803508.ece",
 "BL_IPO_LIST": "https://www.thehindubusinessline.com/markets/ipo-listings-today-tmc-transformers-integris-medtech-and-travelstack-tech-make-contrasting-stock-market-debuts/article71802808.ece",
 "MINT_CA": "https://www.livemint.com/market/stock-market-news/upcoming-dividend-split-bonus-record-dates-in-december-just-3-stocks-have-record-dates-left-in-2026-do-you-own-11796972826590.html",
 "PF_BONUS": "https://filingreader.com/news-wire/mumbai/2026-12-12/update-prime-focus-announces-31-bonus-share-issue",
 "BHAV4": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261204_F_0000.CSV",
 "BHAV11": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
 "G20": "https://www.consilium.europa.eu/en/meetings/international-summit/2026/12/14-15/",
 "FXST_WEEK": "https://www.fxstreet.com/analysis/week-ahead-boe-ecb-and-boj-take-the-spotlight-after-fed-hike-202612110905",
 "COUNCIL": "https://www.consilium.europa.eu/en/press/press-releases/2026/12/09/eu-india-council-greenlights-signature-of-historic-free-trade-agreement/",
}

def link(m):
    label, url = m.group(1), m.group(2)
    return L(url, label)

def para(text):
    text = text.strip()
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = text.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
    # restore inside href attributes that got escaped
    text = re.sub(r'href="([^"]*?)&amp;([^"]*?)"', r'href="\1&\2"', text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

# ---------------- weekly movers (BSE closes 4 Dec -> 11 Dec)
JSW_SVG = ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Friday close marked">'
 '<text x="8" y="44" font-size="23">JSW Steel</text>'
 '<line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
 '<circle cx="512.6" cy="38" r="10" fill="#172b3c"/>'
 '<text x="204.5" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
 '<text x="591.3" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
 '<text x="512.6" y="18" font-size="19" text-anchor="middle">Fri close 1,312.20</text>'
 '<text x="397.9" y="82" font-size="19" text-anchor="middle" fill="#64748b">4.4% to the target</text></svg>')

def S(*pairs):
    return " (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ")."

def apply_suffixes(groups):
    for gi, grp in enumerate(groups):
        pi = 0
        for b in grp["blocks"]:
            if b["t"] != "p":
                continue
            sfx = SUFFIX.get((gi, pi))
            if sfx:
                h = b["html"]
                b["html"] = (h[:-1] + sfx) if h.endswith(".") else (h + sfx)
            pi += 1

groups = []
cur = None
for line in open("paper69-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur); continue
    if cur is None: continue
    if line.startswith("[CHART: movers]"):
        cur["blocks"].append(chart(MOVERS)); continue
    if line.startswith("[CHART: board]"):
        cur["blocks"].append(chart(SB_TEXT)); cur["blocks"].append(chart(JSW_SVG)); continue
    if line.startswith("[ROWS:"):
        cur["blocks"].append(BOARD_ROWS if "board scoring" in line else WEEK_ROWS); continue
    if line.startswith("[SOURCES LIST]"):
        cur["blocks"].append(NOTES); continue
    cur["blocks"].append(para(line))

apply_suffixes(groups)

txt = []
for grp in groups:
    for b in grp["blocks"]:
        for k in ("html", "svg"):
            if k in b: txt.append(re.sub(r"<[^>]+>", " ", b[k]))
        for it in b.get("items", []):
            if isinstance(it, dict): txt.append(it.get("title","") + " " + it.get("detail",""))
            else: txt.append(it)
words = len(" ".join(txt).split())

out = {"day": 69,
       "meta": {"date": "Sunday 13 December 2026", "short": "Sun 13 Dec", "longread": "69"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-69.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
