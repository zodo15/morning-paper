import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-16-december-2026/article71818164.ece",
 "BL_RUPEE": "https://www.thehindubusinessline.com/markets/forex/rupee-trips-to-9209-against-us-dollar-as-fed-rate-hike-bets-lift-greenback/article71822098.ece",
 "HINDU_RUPEE": "https://www.thehindu.com/business/rupee-sheds-12-paise-to-settle-at-9211-against-us-dollar/article71822251.ece",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/fiis-extend-buying-streak-infuse-rs1984-crore-into-equities-diis-sell-rs426-crore-20055831.htm",
 "NDTV_IT": "https://www.ndtvprofit.com/markets/it-stocks-in-red-tcs-wipro-hcl-tech-infosys-others-fall-nifty-it-down-for-fourth-straight-session-12470621",
 "IE_IT": "https://indianexpress.com/article/business/market/indian-it-stocks-crash-up-to-4-percent-as-us-fed-rate-outlook-ai-spending-shift-weigh-on-sector-11008443/",
 "FED": "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm",
 "SPDJI": "https://www.spglobal.com/spdji/en/indices/equity/sp-500/",
 "NASDAQ": "https://api.nasdaq.com/api/quote/COMP/info?assetclass=index",
 "AP_US": "https://apnews.com/article/stock-markets-ai-earnings-oil-d65efabbc76f71cb4bac8486137c0aaf",
 "STAR_OIL": "https://www.thestar.com.my/news/world/2026/12/17/crude-futures-settle-higher",
 "REUT_ASIA": "https://www.investing.com/news/economy-news/asian-stocks-fall-sharply-as-worries-over-ai-trade-us-rate-hikes-swirl-5088740",
 "BS_CLOSE": "https://www.business-standard.com/markets/news/stock-market-live-december-16-nse-bse-sensex-today-nifty50-gift-nifty-crude-oil-prices-ipo-today-126121600094_1.html",
 "RIOTINTO": "https://www.riotinto.com/en/news/releases/2026/hindalco-and-rio-tinto-sign-mou-to-explore-joint-venture-to-expand-smelting-capacity-in-india",
 "OAIF": "https://openaifoundation.org/news/high-burden-diseases",
 "OPENAI_NEWS": "https://openai.com/news/",
 "FXST_WEEK": "https://www.fxstreet.com/analysis/week-ahead-boe-ecb-and-boj-take-the-spotlight-after-fed-hike-202612110905",
 "BHAV16": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261216_F_0000.CSV",
}

SUFFIX = {
 (0,0): [("BL_CLOSE","The Hindu BusinessLine's report of the session")],
 (0,1): [("FED","the Federal Reserve's statement of 9 December"),("BL_CLOSE","BusinessLine on the January expectations")],
 (0,2): [("CNBC_FLOWS","CNBC-TV18 on the flows"),("BL_RUPEE","BusinessLine on the rupee")],
 (0,3): [("SPDJI","S&P Dow Jones Indices"),("NASDAQ","Nasdaq's own index data"),("AP_US","the Associated Press")],
 (0,4): [("STAR_OIL","Xinhua's settle report")],
 (0,5): [("RIOTINTO","Rio Tinto's release"),("OAIF","the OpenAI Foundation's own post")],
 (1,0): [("FED","the Federal Reserve's statement"),("BL_CLOSE","BusinessLine's account of the session")],
 (1,1): [("BL_CLOSE","BusinessLine")],
 (1,2): [("NDTV_IT","NDTV Profit"),("IE_IT","the Indian Express")],
 (1,3): [("BL_CLOSE","BusinessLine")],
 (1,4): [("CNBC_FLOWS","CNBC-TV18's provisional data")],
 (1,5): [("BL_RUPEE","BusinessLine"),("HINDU_RUPEE","PTI's report carried by The Hindu")],
 (2,0): [("BL_CLOSE","BusinessLine")],
 (2,1): [("CNBC_FLOWS","CNBC-TV18")],
 (2,2): [("BL_RUPEE","BusinessLine"),("HINDU_RUPEE","PTI via The Hindu")],
 (2,3): [("SPDJI","S&P Dow Jones Indices"),("NASDAQ","Nasdaq's own index data"),("AP_US","the Associated Press")],
 (2,4): [("STAR_OIL","Xinhua's settle report")],
 (2,5): [("REUT_ASIA","Reuters' Asia wrap")],
 (2,6): [("BS_CLOSE","Business Standard's close report")],
 (3,1): [("BL_CLOSE","BusinessLine's session blog")],
 (4,0): [("BHAV16","BSE's official bhavcopy for 16 December")],
 (4,2): [("BHAV16","BSE's bhavcopy for 16 December")],
 (5,0): [("RIOTINTO","Rio Tinto's release of 16 December")],
 (5,1): [("BL_CLOSE","BusinessLine's session blog")],
 (6,0): [("STAR_OIL","Xinhua's settle report")],
 (6,1): [("STAR_OIL","the same report")],
 (6,2): [("BL_CLOSE","BusinessLine")],
 (6,3): [("BL_RUPEE","BusinessLine on the rupee")],
 (7,0): [("OAIF","the OpenAI Foundation's post")],
 (7,2): [("OPENAI_NEWS","OpenAI's own news index")],
 (9,0): [("BHAV16","BSE's official bhavcopy for 16 December")],
 (9,1): [("BHAV16","the same bhavcopy")],
 (9,2): [("BHAV16","the same bhavcopy")],
}

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

MOVERS = ("Bank of Maharashtra-9.26%Syngene-7.99%Bank of India-6.19%Laurus Labs-5.87%"
          "Union Bank of India-4.81%HCL Technologies-4.10%MapMyIndia+9.07%"
          "Data Patterns+9.03%Kirloskar Engines+8.29%")
SB_TEXT = ("Open lines, BSE official closes, Wednesday 16 December: <b>Kotak Mahindra Bank</b> 516.10 (+0.10%) - trigger holds, thirty-sixth session above 437.55; the close is 17.96% above it (day's low 513.00, 17.26% above); stop far away at 420. "
 "<b>ONGC</b> 214.80 (-1.47%) - a second close below the 218.50 coil floor, so the coil stays broken and the line stays a watchlist name; the 228 breakout line is 6.14% away. "
 "<b>JSW Steel</b> 1,311.10 (+0.57%) - the 1,370 target 4.49% away, the 1,158.95 floor 11.60% below the close. "
 "<b>Hindalco</b> 927.95 (+0.25%) - 1.75% above the 911-912 zone after a 913.05 low that stayed inside it, still with no published stop. "
 "Ledger and shelved lines: HCLTech 1,463.60 (-4.10%), Infosys 1,126.10 (-3.42%), Voltas 1,231.80 (-0.57%), Tech Mahindra 944.40 (-1.54%). Nothing resolved and nothing re-scored.")

def jsw_svg():
    lo, hi, now, tgt = 1158.95, 1370.0, 1311.10, 1370.0
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (tgt - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Wednesday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Wed close 1,311.10</text>'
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
  {"n": "1", "title": "Thu 17 Dec", "detail": "The Bank of England and the European Central Bank decide policy, the Sensex weekly contract expires, and United States producer prices and retail sales are due (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + ")."},
  {"n": "2", "title": "Fri 18 Dec", "detail": "Mirae Asset's Nifty NBFC ETF New Fund Offer opens and runs to 24 December, reopening for trading on 31 December (" + L(SRC["BL_CLOSE"], "BusinessLine's session blog") + "). The Bank of Japan decides policy the same day (" + L(SRC["FXST_WEEK"], "FXStreet") + ")."},
  {"n": "3", "title": "Thu 24 Dec", "detail": "The New Fund Offer closes; the scheme reopens on 31 December. No mainboard initial public offering is scheduled to open or list in between."},
])

NOTES = bullets([
 "Sources read for this edition: The Hindu BusinessLine's session blog for Wednesday's closes, the sector split and the rupee; the Federal Reserve's statement of 9 December for the policy rate and the vote; NDTV Profit and the Indian Express for the IT session and the CLSA downgrades; CNBC-TV18 for the provisional flows; S&P Dow Jones Indices for the S&P 500 close and Nasdaq's own index data for the composite; the Associated Press for the Dow and the account of the American session; Xinhua's settle report for the oil closes; Reuters for the Asian session; Business Standard for the two sectors that did not fall; the OpenAI Foundation's own post for its grants; Rio Tinto's release for the Mahan memorandum; and BSE's official bhavcopy for 16 December for every individual stock print in this paper.",
 "The framing this edition uses is a rotation, not a rout, and the evidence for it is stated rather than implied: fourteen of sixteen sectors fell, but the two worst are the two most exposed to American rates, and foreign investors bought a net Rs 1,984.41 crore on the same session. Where the paper says why the IT sector fell, it reports what the sources said and does not assert a cause of its own.",
 "Where sources disagreed, this is what was used. The rupee is printed at 92.09 from BusinessLine's close line, with PTI's provisional 92.11 recorded in the same paragraph rather than blended into it. The Dow's Wednesday move is printed as 202 points or 0.4 per cent from the Associated Press, because the index provider's page for the Dow was still serving Tuesday's data when this edition was built; the S&P 500 and the Nasdaq figures are the providers' own. The gold price is absent again: no owning source was read for Wednesday's close, so no number is printed.",
 "The board's ONGC line carries the same status as yesterday and is described the same way: a second close below the published coil floor, a watchlist name, and no new coil published on it. The board's two IT ledger names, HCLTech and Infosys, are the same names that drove Wednesday's sector fall, which is why the board section cross-references the front page.",
 "This paper reports and explains; it does not predict. No target for the index, no view on whether the IT decline continues, and no expectation of a central bank decision beyond what the central banks have published is printed anywhere in this edition.",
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
for line in open("paper73-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 73. Thursday 17 December 2026. This edition runs {:,} words. "
 "Indian equities fell for a second session as the market priced a January Federal Reserve increase after the central bank raised its target range to 4 to 4.25 per cent on 9 December; the Sensex settled 922.59 points or 1.09 per cent lower at 83,537.32 and the Nifty 50 233.90 points or 0.90 per cent lower at 25,666.70, with fourteen of sixteen sectors down, state-owned banks 3.8 per cent lower and information technology 2.7 per cent lower in a fourth straight decline; "
 "foreign investors bought a net Rs 1,984.41 crore and domestic institutions sold Rs 426.36 crore, and the rupee ended at 92.09 to the dollar against a previous close of 91.99; "
 "in the United States the S&P 500 rose 1.17 per cent to 6,974.08, the Nasdaq Composite 1.48 per cent to 23,448.50 and the Dow 202 points or 0.4 per cent; "
 "Brent settled at 86.18 dollars, up 3.62 per cent, and West Texas Intermediate at 78.34, up 2.97 per cent, a session after both hit four-month lows; "
 "Hindalco and Rio Tinto signed a memorandum of understanding to explore a joint venture adding about 375,000 tonnes of smelting capacity at Mahan, and the OpenAI Foundation committed its first 200 million dollars of research grants to high-burden diseases. "
 "The long read: Hindalco.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The story this morning is a rate story wearing Indian clothes: the Federal Reserve raised in December and the market moved its expectation to January, and the two Indian sectors most exposed to American rates, IT and the state-owned banks, took the loss while foreign investors kept buying. "
 "The long read: Hindalco - a company that bought something larger than itself in 2007, spent a decade paying for it, and signed a memorandum this week that asks it to build rather than buy.")

out = {"day": 73,
       "meta": {"date": "Thursday 17 December 2026", "short": "Thu 17 Dec", "longread": "73"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-73.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
