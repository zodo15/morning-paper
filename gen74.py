import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/sensex-claws-back-losses-it-slide-deepens/article71826867.ece",
 "BS_CLOSE": "https://www.business-standard.com/markets/news/stock-market-live-december-17-nse-bse-sensex-today-nifty50-gift-nifty-crude-oil-prices-ipo-listing-today-126121700093_1.html",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/fiis-extend-buying-streak-to-4-sessions-diis-also-turn-net-buyers-20056580.htm",
 "HINDU_RUPEE": "https://www.thehindu.com/business/markets/rupee-settles-15-paise-lower-at-9228-against-us-dollar/article71826894.ece",
 "CNBC_US": "https://www.cnbc.com/2026/12/16/stock-market-today-live-updates.html",
 "MW_US": "https://www.marketwatch.com/story/u-s-stocks-surge-as-ai-optimism-rekindles-e73e6852",
 "AP_US": "https://apnews.com/article/stocks-markets-ai-oil-rates-6594b5c3c6efd1493441d36fc1199bab",
 "MS_OIL": "https://www.morningstar.com/news/dow-jones/202612177810/front-month-ice-brent-crude-rose-404-to-settle-at-8966-data-talk",
 "NSQ_OIL": "https://www.newsquawk.com/headlines/crude-wrap-wti-g7-settles-usd-297-higher-at-usd-8091bbl-brent-g7-settles-usd-348-higher-at-usd-8966bbl",
 "AJ_ASIA": "https://www.aljazeera.com/economy/2026/12/17/asian-stock-markets-climb-amid-renewed-faith-in-ai-boom",
 "NSE_INDICES": "https://www.nseindia.com/api/allIndices",
 "BSE_SENSEX": "https://www.bseindia.com/",
 "BHAV17": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261217_F_0000.CSV",
 "DIXON_FILING": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/d7b8fffb-7a5f-4efa-9241-482c5d765f1d.pdf",
 "ET_PLI": "https://economictimes.indiatimes.com/industry/cons-products/electronics/dixon-has-1110-crore-pli-incentive-pending-chairmans-son-named-executive-director/articleshow/135364348.cms",
 "DIXON_SITE": "https://dixoninfo.com/",
 "PIB_PLI": "https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=200572",
 "FORBES": "https://www.forbesindia.com/article/2022-manufacturing-special/dixon-technologies-from-a-single-factory-in-1993-to-a-rs-10700-crore-electronic-manufacturer-for-the-world/77859/1",
 "FXST_WEEK": "https://www.fxstreet.com/analysis/week-ahead-boe-ecb-and-boj-take-the-spotlight-after-fed-hike-202612110905",
}

SUFFIX = {
 (0,0): [("NSE_INDICES","the NSE's index file for the session"),("BSE_SENSEX","the BSE's Sensex page")],
 (0,1): [("BL_CLOSE","BusinessLine on the sector split")],
 (0,2): [("CNBC_FLOWS","CNBC-TV18 on the provisional flows")],
 (0,3): [("CNBC_US","CNBC's close report"),("MW_US","MarketWatch"),("AP_US","the Associated Press")],
 (0,4): [("MS_OIL","the Dow Jones settle report carried by Morningstar"),("NSQ_OIL","Newsquawk's crude wrap")],
 (0,5): [("AJ_ASIA","Al Jazeera's Asia wrap"),("AP_US","the Associated Press")],
 (0,6): [("DIXON_FILING","Dixon's outcome filing on BSE"),("ET_PLI","The Economic Times' report of it")],
 (1,0): [("CNBC_US","CNBC"),("MW_US","MarketWatch")],
 (1,1): [("BL_CLOSE","BusinessLine")],
 (1,2): [("BL_CLOSE","BusinessLine")],
 (1,3): [("CNBC_FLOWS","CNBC-TV18's provisional data")],
 (1,4): [("HINDU_RUPEE","PTI's report carried by The Hindu")],
 (1,5): [("AP_US","the Associated Press")],
 (2,0): [("NSE_INDICES","the NSE's index file for the session"),("BSE_SENSEX","the BSE's Sensex page")],
 (2,1): [("NSE_INDICES","the NSE's index file")],
 (2,2): [("CNBC_FLOWS","CNBC-TV18")],
 (2,3): [("HINDU_RUPEE","PTI via The Hindu")],
 (2,4): [("CNBC_US","CNBC"),("MW_US","MarketWatch"),("AP_US","the Associated Press")],
 (2,5): [("MS_OIL","the Dow Jones settle report"),("NSQ_OIL","Newsquawk")],
 (2,6): [("AJ_ASIA","Al Jazeera"),("AP_US","the Associated Press")],
 (3,0): [("BL_CLOSE","BusinessLine's session blog")],
 (4,0): [("BHAV17","BSE's official bhavcopy for 17 December")],
 (4,1): [("BHAV17","the same bhavcopy")],
 (5,0): [("ET_PLI","The Economic Times' report of the filing"),("DIXON_FILING","Dixon's outcome filing on BSE")],
 (5,1): [("ET_PLI","the same report")],
 (6,0): [("MS_OIL","the Dow Jones settle report"),("NSQ_OIL","Newsquawk")],
 (6,1): [("HINDU_RUPEE","PTI via The Hindu")],
 (6,2): [("CNBC_FLOWS","CNBC-TV18")],
 (7,0): [("CNBC_US","CNBC"),("MW_US","MarketWatch")],
 (7,1): [("CNBC_US","CNBC"),("MW_US","MarketWatch")],
 (9,0): [("BHAV17","BSE's official bhavcopy for 17 December")],
 (9,1): [("BHAV17","the same bhavcopy")],
 (9,2): [("BHAV17","BSE's bhavcopy for 17 December")],
}

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

MOVERS = ("BLS International+12.56%INOX India+12.31%Raymond Lifestyle+12.08%"
          "Hubtown+8.26%Greaves Cotton+7.42%Swiggy-4.65%"
          "Patanjali-4.58%Shipping Corp-4.38%HFCL-4.14%")

SB_TEXT = ("Open lines, BSE official closes, Thursday 17 December: <b>Kotak Mahindra Bank</b> 519.00 (+0.56%) - trigger holds, thirty-seventh session above 437.55; the close is 18.62% above it (day's low 514.85, 17.67% above); stop far away at 420. "
 "<b>ONGC</b> 215.25 (+0.21%) - a third consecutive close below the 218.50 coil floor, so the coil stays broken and the line stays a watchlist name; the 228 breakout line is 5.92% away. "
 "<b>JSW Steel</b> 1,310.40 (-0.05%) - the 1,370 target 4.55% away, the 1,158.95 floor 11.56% below the close. "
 "<b>Hindalco</b> 913.45 (-1.56%) - traded below the 911-912 zone for the first time (day's low 910.50) and closed 0.16% above its top, still with no published stop. "
 "Ledger and shelved lines: HCLTech 1,435.00 (-1.95%), Infosys 1,097.80 (-2.51%), Voltas 1,213.00 (-1.53%), Tech Mahindra 933.35 (-1.17%). Nothing resolved and nothing re-scored.")

def jsw_svg():
    lo, hi, now, tgt = 1158.95, 1370.0, 1310.40, 1370.0
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (tgt - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Thursday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Thu close 1,310.40</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle" fill="#64748b">%.2f%% to the target</text></svg>') % (
      x0, x1, x(now), x0, x1, x(now), (x0+x1)/2, pct)
JSW_SVG = jsw_svg()

BOARD_ROWS = rows([
 {"n": "1", "title": "No prior-day stop trade", "detail": "A setup activates only if the zone fills before any prior-day trade at or below the stop; a stop touched first kills the line before entry."},
 {"n": "2", "title": "Worst fill in the zone", "detail": "Entry is assumed at the worst price inside the published zone, not the best."},
 {"n": "3", "title": "R:R on the worst fill", "detail": "Reward-to-risk is computed from the worst fill to the published stop and target; lines that fail stay on the watchlist, not the board."},
 {"n": "4", "title": "Resolution only", "detail": "Every published setup stays on the board until its target or its stop resolves it; resolved lines move to the ledger with gross and net (0.3% cost convention)."},
])

WEEK_ROWS = rows([
  {"n": "1", "title": "Fri 18 Dec", "detail": "The Bank of Japan decides policy (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + "). Mirae Asset's Nifty NBFC exchange-traded fund New Fund Offer opens the same day and runs to 24 December, with the scheme reopening for trading on 31 December (" + L(SRC["BL_CLOSE"], "BusinessLine's session blog") + ")."},
  {"n": "2", "title": "Thu 24 Dec", "detail": "The New Fund Offer closes; the scheme reopens for trading on 31 December."},
])

NOTES = bullets([
 "Sources read for this edition: The Hindu BusinessLine's session report for Thursday's closes, the sector split and the rupee; Business Standard's close report for the level disagreement and the small and mid-cap breadth; CNBC-TV18 for the provisional flows; PTI's report carried by The Hindu for the rupee; CNBC, MarketWatch and the Associated Press for the American session; the Dow Jones settle report carried by Morningstar and Newsquawk's crude wrap for the oil closes; Al Jazeera and the Associated Press for the Asian session; BSE's official bhavcopy for 17 December for every individual stock print in this paper; and Dixon Technologies' outcome filing on BSE, The Economic Times' report of it, the Press Information Bureau's release on the production-linked incentive scheme and Forbes India's 2022 profile for the long read.",
 "The index closes are the exchanges' own rather than a newspaper's rendering: the NSE's index file for the 17 December session gives the Nifty 50 at 25,660.25, down 6.45 points or 0.03 per cent, with the sector indices and the breadth count of 4,702 advances against 4,814 declines, and the BSE's Sensex page gives 83,586.55, up 49.23 points or 0.06 per cent from a previous close of 83,537.32. Two papers had disagreed by three points on the Nifty's level; the exchange settles it at the lower of the two figures.",
 "The American closes are the final-close wire prints of CNBC, MarketWatch and the Associated Press, used as one source for the session. The index providers' own pages were not reconciled against them, so no figure in this edition is a blend of two sources. The Associated Press adds two details used here: that it was the S&P 500's first back-to-back gain of at least 1 per cent since August, and that the index closed within 8 per cent of its record.",
 "Oil is printed as the settles and nothing more. Headlines attribute Thursday's 4.04 per cent move in Brent to Iran and tanker attacks; no owning or wire source for that attribution was read, so the reason is not printed. Gold is absent for a third session because no owning source for Wednesday's or Thursday's close was read, and that is a decision rather than a gap.",
 "The screen behind the setup board ran on Thursday's bhavcopy across 85 sessions and returned 33 names that pass its tests. None carried a setup with a defined entry zone, a published stop and a published target, so no line was added and no list of those names is printed: a screen is triage, not a recommendation, and ranking it would be presenting one as the other.",
 "This paper reports and explains; it does not predict. No target for the index, no view on whether the American rally continues or on what the Bank of Japan will decide, and no expectation about Dixon's next quarter is printed anywhere in this edition.",
])

def apply_suffixes(groups):
    for gi, grp in enumerate(groups):
        pi = 0
        for b in grp["blocks"]:
            if b["t"] != "p":
                continue
            pairs = SUFFIX.get((gi, pi))
            if pairs:
                sfx = " (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ")."
                h = b["html"]
                b["html"] = (h[:-1] + sfx) if h.endswith(".") else (h + sfx)
            pi += 1

groups = []
cur = None
for line in open("paper74-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 74. Friday 18 December 2026. This edition runs {:,} words. "
 "Indian equities closed almost exactly where they opened: the Sensex settled 49.23 points or 0.06 per cent higher at 83,586.55 and the Nifty 50 6.45 points or 0.03 per cent lower at 25,660.25, a third straight decline, with 4,814 stocks falling on the NSE against 4,702 that rose, after recovering more than 200 points from a low of 25,455.90, with information technology down 2.10 per cent and banking and pharmaceutical stocks up enough to offset it; "
 "foreign investors bought a net Rs 1,472.66 crore for a fourth consecutive session and domestic institutions Rs 1,350.49 crore, and the rupee settled at 92.28 to the dollar, 15 paise lower, after touching 92.43; "
 "in the United States the S&P 500 rose 222.52 points or 3.19 per cent to 7,196.60, the Nasdaq Composite 971.68 points or 4.14 per cent to 24,420.18 and the Dow 1,057.37 points or 2.21 per cent to 48,973.79, with Nvidia up 11.9 per cent; "
 "Brent settled at 89.66 dollars, up 4.04 per cent, and West Texas Intermediate at 80.91, up 2.97 dollars; "
 "and Dixon Technologies reported revenue from operations of 21,793.64 crore rupees, up 46.7 per cent, and net profit of 410.87 crore, down 44.9 per cent. "
 "The long read: Dixon Technologies.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The story this morning is a divergence: India closed flat while the S&P 500 had its second-best day of the year, because the two Indian sectors that moved most are tied to American rates and the money that left IT went into banks and pharma rather than out of the market. "
 "The long read: Dixon Technologies - thirty-three years of assembling other people's brands at a single-digit margin, and the quarter in which revenue rose by half and profit fell by half.")

out = {"day": 74,
       "meta": {"date": "Friday 18 December 2026", "short": "Fri 18 Dec", "longread": "74"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-74.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
