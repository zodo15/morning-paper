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

MOVERS = ("Union Bank of India-4.81%Punjab National Bank-3.72%Canara Bank-3.25%ITC-1.48%"
          "Britannia-1.55%Bank of Baroda-1.39%HDFC Bank+0.75%Hindalco+1.79%"
          "Sun Pharmaceutical+3.06%Patanjali+5.73%")
SB_TEXT = ("Open lines, BSE official closes, Monday 14 December: <b>Kotak Mahindra Bank</b> 522.50 (+0.31%) - trigger holds, thirty-fourth session above 437.55; the close is 19.4% above it (day's low 515.60, 17.9% above); stop far away at 420, 19.4% below the close. "
 "<b>ONGC</b> 220.25 (-0.02%) - Monday's low of 218.35 pierced the 218.50 coil floor by 0.07% and the close recovered 0.80% above it; the 228 breakout line is 3.52% away. "
 "<b>JSW Steel</b> 1,309.90 (-0.18%) - the 1,370 target 4.59% away, the 1,158.95 floor 11.52% below the close. "
 "<b>Hindalco</b> 924.25 (+1.79%) - 1.40% above the 911-912 zone after a 908.20 low inside it, a watchlist line with no published stop. "
 "Ledger and shelved lines: HCLTech 1,521.00, Infosys 1,189.45, Voltas 1,235.00, Tech Mahindra 950.25. Nothing resolved and nothing re-scored.")

def jsw_svg():
    lo, hi, now, tgt = 1158.95, 1370.0, 1309.90, 1370.0
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (tgt - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Monday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Mon close 1,309.90</text>'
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
  {"n": "1", "title": "Tue 15 Dec", "detail": "Mittal Life Style's 10:1 reverse split has its record date (" + L(SRC["ET_CA"], "The Economic Times' corporate-action list") + "); the Anthropic lockup on up to 303 million shares ends (" + L(SRC["ANTH"], "StockAnalysis' account of the offering") + ")."},
  {"n": "2", "title": "Wed 16 Dec", "detail": "The European Union and India are due to sign their free trade agreement in Brussels; the Council authorised the signature on 9 December (" + L(SRC["COUNCIL"], "the Council's release") + "). InCred Holdings and Veritas Finance list in Mumbai the same day (" + L(SRC["ET_IPO"], "The Economic Times' IPO note") + ")."},
  {"n": "3", "title": "Thu 17 Dec", "detail": "The Bank of England and the European Central Bank decide policy (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + "), and United States producer prices and retail sales are due in the same stretch."},
  {"n": "4", "title": "Fri 18 Dec", "detail": "The Bank of Japan decides policy (" + L(SRC["FXST_WEEK"], "FXSTreet's week-ahead note") + "), closing a week in which three central banks and one trade agreement carry the calendar."},
])
NOTES = bullets([
 "Sources read for this edition: the statistics ministry's National Statistical Office release of 14 December for every inflation figure, on its own 2024=100 base, with the PIB page that carries it; The Hindu BusinessLine and Marketcalls for Monday's Indian session and its sector board; CNBC-TV18 for the provisional flows; Business Standard for the rupee and the trade deficit and the Reserve Bank's own statements of 4 December and 7 October for the rate decisions; The Indian Express for the revised basket and the linking factor; Reuters and Yahoo Finance for Anthropic's initiations, Citigroup's target and the lockup; Investing.com and the Associated Press for the United States close; Xinhua's oil settle and CNBC's metals report for oil and gold; StockAnalysis and CNBC for Anthropic's initiations and its lockup; The Economic Times and Livemint for the IPO books and the corporate-action calendar; the Council of the European Union's release and FXStreet's week-ahead note for the scheduled week; Ben Thompson's Stratechery post for the One Concept; and the BSE bhavcopy for 14 December for every individual stock print in this paper.",
 "This edition is built on a new statistical base. The consumer price index series published on Monday is on base 2024=100, which the release states in its own title and tables, and every inflation number here comes from that release. Because the base changed, the new series is not the old one continued at a different level, so the paper makes no comparison with numbers a reader may remember from the previous base, and prints no claim about records, highs or longest runs. The October figure quoted beside November is the release's own final October reading on the same base.",
 "Where sources disagreed, this is what was used. The silver price is absent from this edition: two reports on Monday's session gave moves of 2.01 and 5.60 per cent for the same metal on the same day, and no owning source was read to settle it, so no number is printed. Gold is printed from the wire report as a spot move of 1.8 per cent to 3,661 dollars and a February futures settle of 3,689.60 dollars; a separate data line carried a different Comex settle for a different contract, and it is not used. The rupee is printed at 92.19, the closing figure both Business Standard and CNBC-TV18 carry, with the paise move taken from Business Standard's account.",
 "The Anthropic items are kept apart on purpose. The analyst initiations are opinion published on the first day the quiet period allowed it; the end of the lockup is a supply event with a date. They happened on adjacent days and this paper does not join them into a single story.",
 "This paper reports and explains; it does not predict. No price target, listing price, ratings outcome or policy decision beyond the ones already published is printed, and where a company states its own expectation it is printed as the company's expectation.",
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
for line in open("paper71-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 71. Tuesday 15 December 2026. This edition runs {:,} words. "
 "India's retail inflation was 6.17 per cent in November against 6.09 per cent in October, with food inflation at 9.04 per cent against 8.94, published at four in the afternoon on Monday on a series with a new base year, 2024=100, whose basket has grown from 299 items to 358; "
 "the session that preceded the release was flat, the Sensex at 84,602.55 down 2.64 points and the Nifty at 25,931.50 down 9.70 points, with the PSU Bank index the worst sector at 2.59 per cent lower and realty and healthcare each up about 1.5 per cent; "
 "foreign investors bought Rs 1,742 crore and domestic institutions Rs 812 crore, and the rupee closed at 92.19 to the dollar, its highest since 11 March, even after a record November trade deficit of 49.63 billion dollars; "
 "in the United States the S&P 500 fell 1.16 per cent, the Dow 1.01 per cent and the Nasdaq 1.18 per cent; "
 "West Texas Intermediate settled at 77.52 dollars and Brent at 84.78, while spot gold fell 1.8 per cent to 3,661 dollars an ounce; "
 "Anthropic's quiet period ended with buy ratings from the banks that sold its listing, targets from 145 dollars at Mizuho to 185 at Citigroup against a 121.64 dollar close, and a lockup on up to 303 million of its shares ends today. "
 "The long read: Britannia.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The story this morning is a number with a footnote: retail inflation at 6.17 per cent on a series the statistics ministry has rebased to 2024=100, which makes the print comparable with October and not with the numbers a reader remembers. "
 "The long read: Britannia - founded in Calcutta in 1892 on 295 rupees, taken to the edge of losing its own Tiger brand in a French joint venture, then turned for twelve years into a machine for taking cost out of everything, a machine whose architect resigned in a week in November 2025, on the morning after food inflation printed 9.04 per cent.")

out = {"day": 71,
       "meta": {"date": "Tuesday 15 December 2026", "short": "Tue 15 Dec", "longread": "71"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-71.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
