import json, re, sys

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "PIB_CEPA": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2348984&lang=1&reg=3",
 "CANADA_READOUT": "https://www.canada.ca/en/global-affairs/news/2026/12/minister-sidhu-meets-with-indias-minister-of-commerce-and-industry-and-welcomes-conclusion-of-negotiations-on-canada-india-comprehensive-economic-p.html",
 "PIB_FORCE": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349050&lang=1&reg=3",
 "DJ_GOLD": "https://www.morningstar.com/news/dow-jones/202612115679/comex-gold-ends-the-week-095-lower-at-372060-data-talk",
 "DJ_SILVER": "https://www.morningstar.com/news/dow-jones/202612115681/comex-silver-ends-the-week-523-lower-at-43292-data-talk",
 "ET_FII": "https://economictimes.indiatimes.com/markets/stocks/news/fii-sell-rs-1500-crore-worth-of-indian-shares-last-week-will-falling-oil-prices-offer-a-year-end-reprieve/articleshow/136694678.cms",
 "ET_IPO": "https://economictimes.indiatimes.com/markets/ipos/fpos/incred-holdings-veritas-finance-social-worth-technologies-ipo-check-subscription-status-price-band-and-brokerage-views/articleshow/136653900.cms",
 "ET_CA": "https://economictimes.indiatimes.com/markets/stocks/news/bonus-issues-and-reverse-stock-split-3-stocks-with-record-dates-this-week/articleshow/136694059.cms",
 "MOSPI": "https://www.mospi.gov.in/uploads/documents/releaseCalender/1774849665042-ADVANCE_RELEASE_CALENDAR_2026_27_FINAL.pdf",
 "OPEC_MOMR": "https://www.investing.com/news/stock-market-news/opec-monthly-report-among-economic-data-due-monday-93CH-5082521",
 "HINDU_EU": "https://www.thehindu.com/news/national/india-eu-fta-clears-final-hurdle-eu-council-confirms-december-16-as-signing-date/article71799546.ece",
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
MOVERS = "Sundram Fasteners+5.71%Apollo Tyres+4.89%Balkrishna Ind+2.16%Bata India+1.29%Titan+0.46%Bharat Forge+0.14%Page Industries-0.06%Arvind-2.46%Raymond-4.27%Trident-4.33%"
SB_TEXT = ("Open lines, BSE official closes, Friday 11 December (no exchange traded on Saturday or Sunday): <b>Kotak Mahindra Bank</b> 520.90 (+2.10%) - trigger holds, thirty-third session above 437.55; the close is 19.1% above it (day's low 504.05, 15.2% above); stop far away at 420, 19.4% below the close. "
 "<b>ONGC</b> 220.30 (-0.45%) - twenty-first session below the 228 breakout line; Friday's low of 218.00 pierced the 218.50 coil floor by 0.23% and the close recovered 0.82% above it; the breakout line is 3.5% away. "
 "<b>JSW Steel</b> 1,312.20 (-0.33%) - close equal to the day's high, the 1,370 target 4.4% away, worst-fill ratio unchanged at 2.33:1. "
 "<b>Hindalco</b> 908.00 (-0.38%) - 0.33% below the 911-912 zone, a watchlist line with no published stop. "
 "Ledger and shelved lines: HCLTech 1,535.00 (-1.57%), Infosys 1,205.00 (-1.63%), Voltas 1,237.25 (+1.05%), Tech Mahindra 955.00 (+0.74%). Nothing resolved and nothing re-scored: no target and no stop was hit, and no new setup is added while the exchanges are shut.")
JSW_SVG = ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Friday close marked">'
 '<text x="8" y="44" font-size="23">JSW Steel</text>'
 '<line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
 '<circle cx="512.6" cy="38" r="10" fill="#172b3c"/>'
 '<text x="204.5" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
 '<text x="591.3" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
 '<text x="512.6" y="18" font-size="19" text-anchor="middle">Fri close 1,312.20</text>'
 '<text x="397.9" y="82" font-size="19" text-anchor="middle" fill="#64748b">4.4% to the target</text></svg>')

BOARD_ROWS = rows([
 {"n": "1", "title": "No prior-day stop trade", "detail": "A setup activates only if the zone fills before any prior-day trade at or below the stop; a stop touched first kills the line before entry."},
 {"n": "2", "title": "Worst fill in the zone", "detail": "Entry is assumed at the worst price inside the published zone, not the best."},
 {"n": "3", "title": "R:R on the worst fill", "detail": "Reward-to-risk is computed from the worst fill to the published stop and target; lines that fail stay on the watchlist, not the board."},
 {"n": "4", "title": "Resolution only", "detail": "Every published setup stays on the board until its target or its stop resolves it; resolved lines move to the ledger with gross and net (0.3% cost convention)."},
])

WEEK_ROWS = rows([
  {"n": "1", "title": "Mon 14 Dec", "detail": "India's November consumer price index is due, per the statistics ministry's release calendar (" + L(SRC["MOSPI"], "MoSPI's advance release calendar") + "), and OPEC publishes its monthly report (" + L(SRC["OPEC_MOMR"], "Investing.com's data calendar") + "). The G20 leaders' summit opens in Miami and runs to 15 December (" + L(SRC["G20"], "the EU Council's meeting page") + ")."},
  {"n": "2", "title": "Tue 15 Dec", "detail": "Mittal Life Style's 10:1 reverse split has its record date (" + L(SRC["ET_CA"], "The Economic Times' corporate-action list") + "), and the G20 summit closes in Miami."},
  {"n": "3", "title": "Wed 16 Dec", "detail": "The European Union and India are due to sign their free trade agreement in Brussels; the Council authorised the signature on 9 December (" + L(SRC["COUNCIL"], "the Council's release") + ") and The Hindu reports the Council confirmed 16 December as the date (" + L(SRC["HINDU_EU"], "The Hindu's report") + "). InCred Holdings and Veritas Finance list in Mumbai the same day (" + L(SRC["ET_IPO"], "The Economic Times' IPO note") + ")."},
  {"n": "4", "title": "Thu 17 - Fri 18 Dec", "detail": "The European Central Bank and the Bank of England decide policy on Thursday and the Bank of Japan on Friday (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + "); United States producer prices and retail sales are due in the same stretch."},
])
NOTES = bullets([
 "Sources read for this edition: the Press Information Bureau's release of 13 December on the Canada agreement and its release of the same day on the One Hundred and Seventh Amendment Act coming into force; Global Affairs Canada's readout from Ottawa; the Associated Press and The Hindu on the announcement; the Federal Reserve's statement of 9 December; Dow Jones Market Data via Morningstar for the week's Brent, gold and silver settles, with the Reuters-fed account of inventories and the slowdown concerns; The Hindu BusinessLine, CNBC-TV18 and Capital Market for Friday's Indian session, the flows and the rupee; Xinhua's close report, Kitco and investinglive for the United States; The Economic Times for the weekly flow figures, the IPO subscription books and the corporate-action calendar; Livemint for the record dates; the statistics ministry's release calendar and Investing.com's data calendar for the week's scheduled events; the EU Council's release and meeting page and The Hindu for the Brussels signature; The Business Times for Anthropic; and the BSE bhavcopy for 11 December for every individual stock print in this paper, including the chart of the names the Canada deal touches.",
 "This is a Monday edition and the exchanges were shut on Saturday and Sunday. Every Indian and American price in this paper is Friday's print, and the paper says so wherever a reader might otherwise assume a weekend session. The chart of the Canada-exposed names is Friday's session measured name by name from the BSE bhavcopy, not a weekly series, and it is a reference level rather than a reaction, because the announcement came after the close.",
 "On the Canada agreement, two choices were deliberate. The tariff figures are printed as the government's release states them and in its future tense, because nothing has been signed and no tariff has moved; the paper does not describe the deal as completed liberalisation. And the 70 billion Canadian dollar figure is printed as what the two governments call a shared target for 2030, not as a forecast, because a target of that shape is a political commitment and this paper does not turn commitments into projections.",
 "The Brussels signature date is reported, not asserted. The Council of the European Union authorised the signing on 9 December, which is a primary document. The date of 16 December comes from The Hindu's report that the Council confirmed it, and the paper attributes it that way rather than printing it as though it were in the Council's release.",
 "Where sources disagreed, this is what was used. Brent's week is printed as the Dow Jones settlement of $84.77 and a 7.49 per cent fall; the same day's intraday quote of $85.86 that a wire carried at 3:30 in the afternoon in Mumbai is not used for the weekly number. The Dow close is printed at 48,993.88, down 154.71 points, the figure in Xinhua's and Kitco's reports; one wire has 48,998.91 and 155.02 and is not used. The rupee is printed at 92.42, the Reuters figure carried by The Hindu BusinessLine.",
 "This paper reports and explains; it does not predict. No target price, no listing price, no ratings outcome and no tariff date beyond the ones the governments have published is printed, because none has been published.",
])
def S(*pairs):
    return " (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ")."

SUFFIX = {}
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
for line in open("paper70-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 70. Monday 14 December 2026. This edition runs {:,} words. "
 "Canada and India concluded negotiations on a comprehensive economic partnership agreement, with Canada to eliminate tariffs on 97.77 per cent of tariff lines covering 99.64 per cent of trade value once it is in force, and both sides saying they will work towards signing in 2027; "
 "the Constitution (One Hundred and Seventh Amendment) Act, 2026 was brought into force on 12 December, the same day the President assented to it, an Act that PIB describes as building on Parliament's 2023 reservation amendment by providing the mechanism for it through a fresh delimitation that has not happened; "
 "the exchanges were shut at the weekend, so Friday's prints stand: the Nifty at 25,921.80, the Sensex at 84,605.19 and the rupee at 92.42; "
 "foreign investors sold Rs 1,590 crore of Indian equities in the week to 11 December while domestic institutions bought Rs 22,790 crore; "
 "Brent settled the week at $84.77, down 7.49 per cent, its largest one-week decline since the week ending 6 November, while gold fell 0.95 per cent to $3,720.60 and silver 5.23 per cent to $43.292; "
 "and Anthropic's post-listing quiet period ends on Monday, when the banks that sold its 119.5 billion dollar offering and concurrent private placement can publish ratings. "
 "The long read: Bharat Forge.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The long read: Bharat Forge - a forging shop registered in 1961 to make crankshafts for irrigation pumps and bus engines, a son who came back from MIT and spent two-thirds of a year's turnover on a German press, an export turn forced by a domestic slump, a crisis quarter that pushed the company out of auto parts and into artillery and landing gear, read against a September quarter where revenue rose 21 per cent and the American business ran a loss.")
out = {"day": 70,
       "meta": {"date": "Monday 14 December 2026", "short": "Mon 14 Dec", "longread": "70"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-70.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
