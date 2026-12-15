import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "MOSPI": "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/dec/doc_10748_20261214_15531201.pdf",
 "RBI_DEC": "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64117",
 "RBI_OCT": "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742",
 "IE_BASE": "https://indianexpress.com/article/upsc-current-affairs/upsc-essentials/knowledge-nugget-consumer-price-index-cpi-base-year-2024-upsc-10530122/",
 "REUT_ANTH": "https://www.investing.com/news/stock-market-news/wall-street-bullish-on-anthropic-as-analysts-initiate-coverage-after-ipo-5084729",
 "YAHOO_CITI": "https://finance.yahoo.com/markets/stocks/articles/anthropic-rises-5-banks-initiate-161004840.html",
 "PIB_CPI": "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2349348&lang=2&reg=48",
 "HINDU_CPI": "https://www.thehindu.com/business/Economy/retail-inflation-rises-to-617-in-november/article71813746.ece",
 "BS_CPI": "https://www.business-standard.com/economy/news/india-retail-inflation-november-2026-cpi-food-inflation-onion-prices-126121400775_1.html",
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/sensex-nifty-end-flat-as-retail-inflation-rises-over-6-in-november/article71813777.ece",
 "MC_PSU": "https://www.marketcalls.in/futures-and-options/post-market-report-14-december-2026.html",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/fiis-diis-data-buy-rs-2554-crore-worth-of-indian-equities-on-monday-20054374.htm",
 "BS_RUPEE": "https://www.business-standard.com/finance/news/rupee-closes-at-9-month-high-emerges-as-best-performing-asian-currency-126121401211_1.html",
 "INVEST_US": "https://www.investing.com/news/stock-market-news/us-stocks-lower-at-close-of-trade-dow-jones-industrial-average-down-101-5085935",
 "AP_US": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-e3bcc15def76e6735c90f45b11f08d9e",
 "STAR_OIL": "https://www.thestar.com.my/news/world/2026/12/15/crude-futures-settle-higher",
 "CNBC_GOLD": "https://www.cnbc.com/2026/12/14/gold-price-today-metals-federal-reserve.html",
 "ANTH": "https://stockanalysis.com/news/anthropic-ipo-underwriters-start-coverage-buy-ratings/",
 "CNBC_ANTH": "https://www.cnbc.com/2026/12/14/anthropic-stock-analyst-ratings-price-targets.html",
 "ET_IPO": "https://economictimes.indiatimes.com/markets/ipos/fpos/incred-holdings-veritas-finance-social-worth-technologies-ipo-check-subscription-status-price-band-and-brokerage-views/articleshow/136653900.cms",
 "ET_CA": "https://economictimes.indiatimes.com/markets/stocks/news/bonus-issues-and-reverse-stock-split-3-stocks-with-record-dates-this-week/articleshow/136694059.cms",
 "MINT_CA": "https://www.livemint.com/market/stock-market-news/upcoming-bonus-issue-and-reverse-stock-split-record-dates-next-week-dec-14-18-shreeji-global-and-mittal-lifestyle-11797047874651.html",
 "COUNCIL": "https://www.consilium.europa.eu/en/press/press-releases/2026/12/09/eu-india-council-greenlights-signature-of-historic-free-trade-agreement/",
 "FXST_WEEK": "https://www.fxstreet.com/analysis/week-ahead-boe-ecb-and-boj-take-the-spotlight-after-fed-hike-202612110905",
 "STRAT": "https://stratechery.com/2026/ai-computers/",
 "BHAV14": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261214_F_0000.CSV",
}

SUFFIX = {
 (0,0): [("MOSPI","the statistics ministry's release")],
 (0,1): [("BL_CLOSE","The Hindu BusinessLine's report of the session")],
 (0,2): [("CNBC_FLOWS","CNBC-TV18 on the flows"),("BS_RUPEE","Business Standard on the rupee")],
 (0,3): [("INVEST_US","Investing.com's close report"),("AP_US","the Associated Press account")],
 (0,4): [("STAR_OIL","Xinhua's oil settle"),("CNBC_GOLD","the Reuters-fed gold report")],
 (0,5): [("ANTH","StockAnalysis on the initiations"),("REUT_ANTH","Reuters' survey of them"),("YAHOO_CITI","Yahoo Finance on Citi's target")],
 (0,6): [("COUNCIL","the EU Council's release"),("FXST_WEEK","FXStreet's week-ahead note")],
 (1,0): [("MOSPI","the statistics ministry's release"),("PIB_CPI","the PIB page carrying it")],
 (1,1): [("MOSPI","the release, whose title carries the base"),("IE_BASE","The Indian Express on the revised basket and the linking factor")],
 (1,2): [("MOSPI","the release's index table"),("RBI_DEC","the Governor's statement of 4 December"),("RBI_OCT","October's statement")],
 (1,3): [("MOSPI","the release's rural and urban table")],
 (1,4): [("BL_CLOSE","The Hindu BusinessLine on the sector board")],
 (1,5): [("BS_RUPEE","Business Standard's currency report")],
 (1,6): [("COUNCIL","the Council's release"),("ET_IPO","The Economic Times on the two listings")],
 (2,0): [("BL_CLOSE","The Hindu BusinessLine")],
 (2,1): [("BL_CLOSE","The Hindu BusinessLine"),("MC_PSU","Marketcalls' post-market report")],
 (2,2): [("CNBC_FLOWS","CNBC-TV18")],
 (2,3): [("BS_RUPEE","Business Standard")],
 (2,4): [("INVEST_US","Investing.com"),("AP_US","the Associated Press")],
 (2,5): [("INVEST_US","Investing.com's close table")],
 (2,6): [("STAR_OIL","Xinhua"),("CNBC_GOLD","CNBC's metals report")],
 (3,0): [("ET_IPO","The Economic Times")],
 (3,1): [("ET_IPO","The Economic Times' subscription table")],
 (3,2): [("ET_IPO","The Economic Times")],
 (4,0): [("BHAV14","BSE's official bhavcopy for 14 December")],
 (4,1): [("BHAV14","BSE's official bhavcopy for 14 December")],
 (5,0): [("ET_CA","The Economic Times' corporate-action list"),("MINT_CA","Livemint's record-date list")],
 (5,1): [("ET_CA","The Economic Times")],
 (6,0): [("CNBC_GOLD","CNBC's metals report")],
 (6,1): [("CNBC_GOLD","the same report")],
 (6,2): [("BS_RUPEE","Business Standard")],
 (6,3): [("BS_RUPEE","Business Standard"),("CNBC_GOLD","CNBC")],
 (7,0): [("ANTH","StockAnalysis' table of initiations"),("REUT_ANTH","Reuters"),("YAHOO_CITI","Yahoo Finance on Citi")],
 (7,1): [("ANTH","StockAnalysis"),("INVEST_US","Investing.com's close table")],
 (7,2): [("REUT_ANTH","Reuters on the lockup and the staged expiries")],
 (8,0): [("STRAT","Thompson's post")],
 (8,1): [("STRAT","the same post")],
 (8,2): [("STRAT","the same post")],
 (9,0): [("BHAV14","BSE's official bhavcopy for 14 December")],
 (9,1): [("BHAV14","BSE's official bhavcopy for 14 December")],
}

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

MOVERS = ("Patanjali-6.92%GAIL-6.87%Balrampur Chini-5.19%Tata Chemicals-4.80%"
          "Gokaldas Exports+1.11%Welspun Living+2.03%Arvind+2.07%Kitex Garments+4.82%"
          "Sun Pharmaceutical+2.57%Hindalco+0.15%")
SB_TEXT = ("Open lines, BSE official closes, Tuesday 15 December: <b>Kotak Mahindra Bank</b> 515.60 (-1.32%) - trigger holds, thirty-fifth session above 437.55; the close is 17.84% above it (day's low 513.20, 17.29% above); stop far away at 420. "
 "<b>ONGC</b> 218.00 (-1.02%) - closed 0.23% below the 218.50 coil floor, the day's low being the close, so the coil is broken and the line is a watchlist name, not a setup; the 228 breakout line is 4.59% away. "
 "<b>JSW Steel</b> 1,303.65 (-0.48%) - the 1,370 target 5.09% away, the 1,158.95 floor 11.10% below the close. "
 "<b>Hindalco</b> 925.60 (+0.15%) - 1.49% above the 911-912 zone after a 911.45 low inside it, still with no published stop. "
 "Ledger and shelved lines: HCLTech 1,526.10, Infosys 1,166.00, Voltas 1,238.80, Tech Mahindra 959.15. Nothing resolved and nothing re-scored.")

def jsw_svg():
    lo, hi, now, tgt = 1158.95, 1370.0, 1303.65, 1370.0
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (tgt - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Tuesday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Tue close 1,303.65</text>'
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
  {"n": "1", "title": "Wed 16 Dec", "detail": "The European Union and India are due to sign their free trade agreement in Brussels; the Council authorised the signature on 9 December (" + L(SRC["COUNCIL"], "the Council's release") + "). InCred Holdings and Veritas Finance list in Mumbai the same day (" + L(SRC["ET_IPO"], "The Economic Times' IPO note") + ")."},
  {"n": "2", "title": "Thu 17 Dec", "detail": "The Bank of England and the European Central Bank decide policy (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + "), the Sensex weekly contract expires, and United States producer prices and retail sales are due."},
  {"n": "3", "title": "Fri 18 Dec", "detail": "The Bank of Japan decides policy (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + "), the last of the three central bank decisions this week."},
])

NOTES = bullets([
 "Sources read for this edition: the Press Information Bureau's release of 15 December on the India-US interim trade agreement, the US Trade Representative's statement of 14 December and the US Embassy's release of 15 December for every term of the deal; Business Standard for the 17 per cent rate the commerce department states and the three-to-four month timeline; The Hindu BusinessLine for Tuesday's session, the tariff comparison with Bangladesh, Indonesia, Vietnam and China, the early move in the exporters and the Petronet LNG contract cut; CNBC-TV18 for the provisional flows; Business Standard for the rupee's close; the Associated Press and its index table for the United States close; Reuters for the oil settles and the reason given for them; OpenAI's Skydive announcement and TechCrunch's reporting on it for the AI section; The Economic Times and Livemint for the corporate-action calendar and the two listings; the Council of the European Union's release and FXStreet's week-ahead note for the scheduled week; and the BSE bhavcopy for 15 December for every individual stock print in this paper.",
 "The trade agreement is reported as an announcement, not a completion. The owning documents say the two sides reached the substantial conclusion of negotiations, and the PIB release states that entry into force takes effect only upon signing the final text and completion of domestic legal procedures. One wire account describes the agreement as signed; the owning documents do not support that description and this paper does not use it. The purchase intention is printed with the government's own qualifier, subject to availability, technical feasibility and commercial terms, because that qualifier is part of the commitment.",
 "Where sources disagreed, this is what was used. The rupee is printed at 92 to the dollar from Business Standard's close report, with the day's gain taken from the same report; a second report quotes an intraday 91.98 and is not used for the close. The gold price is absent from this edition: the reports that carry one disagree on the day's move and none of them is the owning source, so no number is printed. The oil settles come from the Reuters close report, which is the wire record.",
 "The board's ONGC line changed status this edition. It closed below its published coil floor, so the paper says the coil is broken rather than repeating the previous edition's description of the floor being pierced intraday. The line stays on the board as a watchlist name and no new coil is published on it.",
 "This paper reports and explains; it does not predict. No target price, listing price, ratings outcome, tariff date or policy decision beyond the ones already published is printed, and where a company states its own expectation it is printed as the company's expectation.",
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
for line in open("paper72-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 72. Wednesday 16 December 2026. This edition runs {:,} words. "
 "India and the United States announced the substantial conclusion of negotiations on an interim bilateral trade agreement at the G20 summit in Miami, with India to eliminate or reduce tariffs on all US industrial goods, to keep dairy, meat, poultry, genetically modified foods, maize, cereals, millets, fuel ethanol and tobacco out of the liberalisation, and to intend to buy 500 billion dollars of US energy, aircraft, technology products and coal over five years, subject to availability, technical feasibility and commercial terms; the PIB release states that entry into force takes effect only upon signing the final text and completion of domestic legal procedures; "
 "the Nifty closed at 25,900.60, down 30.90 points or 0.12 per cent, after touching 26,048 on the news, and the Sensex at 84,459.91, down 142.64 points; "
 "foreign investors bought Rs 1,068.20 crore and domestic institutions sold Rs 2,475.95 crore, and the rupee settled at 92 to the dollar, its highest since 10 March; "
 "in the United States the S&P 500 fell 1.3 per cent, the Dow 786 points and the Nasdaq 0.9 per cent, leaving the Nasdaq down for the year; "
 "Brent settled at 83.17 dollars and West Texas Intermediate at 76.08, both four-month lows; "
 "and OpenAI released Skydive, which drives a Mac by voice at more than ten times the speed of its existing computer use. "
 "The long read: Gokaldas Exports.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The story this morning is an announcement that is not yet an agreement: India and the United States reached the substantial conclusion of negotiations on an interim trade agreement in Miami, and the government's own release says it enters into force only after the final text is signed and domestic procedures are done. The market gave the news one morning and then went back to inflation. "
 "The long read: Gokaldas Exports - an apparel exporter that Blackstone bought in 2007 at 275 rupees a share and sold in 2017 at 42, a decade in which its dollar revenue halved, and the seven years since in which a new owner and a new managing director rebuilt it into a business that earns 4,000 crore rupees and has just had its best quarter in years.")

out = {"day": 72,
       "meta": {"date": "Wednesday 16 December 2026", "short": "Wed 16 Dec", "longread": "72"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-72.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
