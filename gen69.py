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
MOVERS = "Swiggy+21.06%Eternal+9.81%HCLTech+6.71%Titan+5.18%Tech Mahindra+4.50%Kotak Bank-1.72%Trent-3.91%Adani Power-4.04%Reliance-4.38%"

SB_TEXT = ("Open lines, BSE official closes, Friday 11 December (no exchange traded on Saturday): <b>Kotak Mahindra Bank</b> 520.90 (+2.10%) - trigger holds, thirty-third session above 437.55; the close is 19.1% above it (day's low 504.05, 15.2% above); stop far away at 420, 19.4% below the close. "
 "<b>ONGC</b> 220.30 (-0.45%) - twenty-first session below the 228 breakout line (high 221.50, 3.5% short of it); the 218.50 coil floor was pierced intraday for the first time, the low of 218.00 sitting 0.23% below it before the close recovered to 0.82% above. "
 "<b>JSW Steel</b> 1,312.20 (-0.33%) - target 1,370 untouched and 4.4% away (close equals the day's high); the low of 1,296.15 held 11.8% above the 1,158.95 floor, and the published worst-fill ratio is unchanged at 2.33:1. "
 "<b>Hindalco</b> 908.00 (-0.38%) - the close has slipped below the 911-912 zone, 0.33% under its lower edge; no stop was published, so nothing ends. "
 "Ledger: <b>HCLTech</b> 1,535.00 (-1.57%); <b>Infosys</b> 1,205.00 (-1.63%). Shelved: <b>Voltas</b> 1,237.25 (+1.05%); <b>Tech Mahindra</b> 955.00 (+0.74%).")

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
 {"n": "1", "title": "Mon 14 Dec", "detail": "The G20 leaders' summit opens in Miami and runs to 15 December (" + L(SRC["G20"], "the EU Council's meeting page") + "). Shreeji Global FMCG trades ex-bonus, one new share for every one held (" + L(SRC["MINT_CA"], "Livemint's corporate-action calendar") + "), and Anthropic's underwriting banks come out of their research quiet period (" + L(SRC["BT_ANTH"], "The Business Times' report") + ")."},
 {"n": "2", "title": "Tue 15 Dec", "detail": "The G20 summit's second day in Miami (" + L(SRC["G20"], "the EU Council's meeting page") + ")."},
 {"n": "3", "title": "Wed 16 Dec", "detail": "The EU-India free trade agreement is due to be signed in Brussels (" + L(SRC["COUNCIL"], "the Council's release") + "), and InCred Holdings and Veritas Finance list on the exchanges (" + L(SRC["BL_IPO_SUB"], "The Hindu BusinessLine's subscription report") + ")."},
 {"n": "4", "title": "Thu 17 - Fri 18 Dec", "detail": "The European Central Bank and the Bank of England decide policy on Thursday and the Bank of Japan on Friday (" + L(SRC["FXST_WEEK"], "FXStreet's week-ahead note") + "); United States producer prices and retail sales are due in the same week (" + L(SRC["KITCO"], "Kitco's PM report") + ")."},
])

NOTES = bullets([
 "Sources read for this edition: the Associated Press report from Ottawa and The Hindu's live file on the Canada-India announcement; the Press Information Bureau's note of 12 December on the three Acts and its release of 4 June 2025 on the 2027 census; The Hindu and LiveLaw on the President's assent; Dow Jones Market Data via Morningstar for the week's Brent settlement, with the Reuters-fed account of inventories and slowdown concerns and DTN's week summary; The Hindu BusinessLine, CNBC-TV18 and Capital Market for Friday's Indian session, the flows, the rupee and the auto index; Xinhua via The Star, Kitco and investinglive for the United States close; Kitco for gold and silver; The Edge's Asia and Europe wraps, taken from the exchanges' own pages; The Business Times and Leverage Shares for Anthropic; GuruFocus via Yahoo Finance for Nscale and the neocloud moves; The Hindu BusinessLine for the two IPO books; Livemint for the corporate-action calendar; Filing Reader for Saturday's Prime Focus board decision; and the BSE bhavcopy for 4 and 11 December for every individual stock print in this paper, including the week's movers, which are computed from those two files and not taken from a report.",
 "This is a Sunday edition and the exchanges were shut on Saturday. Every Indian and American price in this paper is Friday's print, and the paper says so wherever a reader might otherwise assume a Saturday session. The week's movers are the only figures here that span five sessions: they compare the BSE's official close on 4 December with its close on 11 December, for the same fixed list of names the paper has tracked all month.",
 "Where sources disagreed, this is what was used. The Dow close is printed at 48,993.88, down 154.71 points, the figure in Xinhua's and Kitco's reports; one wire has 48,998.91 and 155.02 and is not used. The rupee is printed at 92.42, the Reuters figure carried by The Hindu BusinessLine. Brent's week is printed as the Dow Jones settlement of $84.77 and a 7.49 per cent fall; the same day's intraday quote of $85.86 that a wire carried at 3:30 in the afternoon in Mumbai is not used for the weekly number. The Acts are named as PIB names them on assent, and the Bill that became the 107th Amendment Act is described as the 132nd Amendment Bill, which is what it was called when it was introduced.",
 "The oil item carries two causes rather than one. The political de-escalation is dated and sourced to the House vote and the change of prime minister in Israel; the physical picture, rising inventories and concern about a slowing American economy, is attributed to the Reuters-fed report that put them in the same session. Neither is presented as the whole explanation.",
 "This paper reports and explains; it does not predict. No signing date, ratification timetable or census publication date is printed, because none has been published.",
])

def S(*pairs):
    return " (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ")."

SUFFIX = {
 (0,0): S(("AP_FTA","the Associated Press report"),("HINDU_MODI","The Hindu's live file")),
 (0,1): S(("PIB_ACTS","PIB's note on the three Acts"),("HINDU_ASSENT","The Hindu's report")),
 (0,2): S(("DJ_BRENT","Dow Jones Market Data via Morningstar"),("REUT_OIL","the Reuters-fed report"),("FED","the Fed's statement of 9 December")),
 (0,3): S(("BL_CLOSE","The Hindu BusinessLine"),("CNBC_FLOWS","CNBC-TV18")),
 (0,4): S(("STAR_US","Xinhua's close report"),("INVLIVE","investinglive")),
 (0,5): S(("BT_ANTH","The Business Times"),("INVLIVE","investinglive")),
 (0,6): S(("G20","the EU Council's meeting page"),("FXST_WEEK","FXStreet"),("COUNCIL","the Council's release")),
 (1,0): S(("AP_FTA","the Associated Press"),("HINDU_MODI","The Hindu")),
 (1,1): S(("PIB_ACTS","PIB's note"),("HINDU_ASSENT","The Hindu")),
 (1,2): S(("PIB_ACTS","PIB's note on the Acts"),("PIB_CENSUS","PIB's release on the 2027 census")),
 (1,3): S(("DJ_BRENT","Dow Jones Market Data"),("REUT_OIL","the Reuters-fed report")),
 (1,4): S(("BL_CLOSE","The Hindu BusinessLine"),("CNBC_FLOWS","CNBC-TV18")),
 (1,5): S(("STAR_US","Xinhua's close report"),("INVLIVE","investinglive")),
 (1,6): S(("INVLIVE","investinglive"),("NSCALE","GuruFocus' report via Yahoo Finance")),
 (2,0): S(("BL_CLOSE","The Hindu BusinessLine's session report"),("CM_AUTO","Capital Market")),
 (2,1): S(("BL_CLOSE","The Hindu BusinessLine"),("CM_AUTO","Capital Market")),
 (2,2): S(("CNBC_FLOWS","CNBC-TV18's provisional data")),
 (2,3): S(("BL_FX","Reuters' rupee report via The Hindu BusinessLine")),
 (2,4): S(("STAR_US","Xinhua's close report"),("INVLIVE","investinglive"),("FED","the Fed's statement of 9 December")),
 (2,5): S(("EDGE_ASIA","The Edge's Asia wrap"),("EDGE_EU","The Edge's Europe wrap")),
 (2,6): S(("DJ_BRENT","Dow Jones Market Data"),("KITCO","Kitco's PM report")),
 (3,0): S(("BL_IPO_SUB","The Hindu BusinessLine's subscription report")),
 (3,1): S(("BL_IPO_LIST","The Hindu BusinessLine's listing report")),
 (3,2): S(("BL_IPO_LIST","The Hindu BusinessLine's listing report")),
 (4,0): S(("BHAV4","BSE's bhavcopy for 4 December"),("BHAV11","BSE's bhavcopy for 11 December")),
 (4,2): S(("BHAV4","BSE's bhavcopy for 4 December"),("BHAV11","BSE's bhavcopy for 11 December")),
 (5,0): S(("MINT_CA","Livemint's corporate-action calendar"),("PF_BONUS","Filing Reader's report of the Prime Focus board decision")),
 (5,1): S(("MINT_CA","Livemint's corporate-action calendar")),
 (6,0): S(("AP_FTA","the Associated Press report")),
 (6,1): S(("PIB_ACTS","PIB's note on the Acts")),
 (6,2): S(("PIB_ACTS","PIB's note on the Acts")),
 (6,3): S(("REUT_OIL","the Reuters-fed report"),("DJ_BRENT","Dow Jones Market Data")),
 (7,0): S(("BT_ANTH","The Business Times"),("ANTHDAY1","Leverage Shares' day-one table")),
 (7,1): S(("INVLIVE","investinglive's movers")),
 (7,2): S(("INVLIVE","investinglive"),("NSCALE","GuruFocus' report of the Nscale delay")),
 (8,0): S(("PIB_ACTS","PIB's note on the Acts"),("PIB_CENSUS","PIB's release of 4 June 2025")),
 (8,1): S(("PIB_CENSUS","PIB's release of 4 June 2025")),
 (8,2): S(("PIB_ACTS","PIB's note on the Acts")),
 (9,0): S(("BHAV11","BSE's official bhavcopy")),
}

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

fact = ("Edition 69. Sunday 13 December 2026. This edition runs {:,} words. "
 "Canada and India concluded negotiations on a free trade agreement covering more than 95 per cent of their trade, two years after each expelled the other's diplomats; "
 "President Droupadi Murmu gave assent to the three-act package on delimitation and women's reservation, so the 132nd Amendment Bill is now the 107th Amendment Act; "
 "Brent fell 7.49 per cent over the week to settle at $84.77, its lowest since August; "
 "the exchanges were shut on Saturday, leaving Friday's prints: the Nifty at 25,921.80, the Sensex at 84,605.19 and the rupee at 92.42; "
 "Wall Street lost between 2.4 and 3.5 per cent over the week; "
 "and the Delimitation Commission will redraw the map on 2011 census figures, because the next count has a reference date of March 2027. "
 "The long read: Wipro.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The long read: Wipro - a hydrogenated-oil business in Amalner incorporated in 1945, a 21-year-old chairman told at his first annual meeting to resign, "
 "IBM's departure from India in 1977, a minicomputer built with IISc in 1981, a New York listing in 2000, "
 "and a company now reporting flat growth and a fifth fewer bookings, read against the decision Premji made when he was 21.")

out = {"day": 69,
       "meta": {"date": "Sunday 13 December 2026", "short": "Sun 13 Dec", "longread": "69"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-69.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
