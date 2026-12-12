import json, re, sys

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/large-caps-lead-recovery-as-falling-crude-lifts-sentiment-nifty-sensex-end-near-days-high/article71803992.ece",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/fiis-turn-net-sellers-at-%E2%82%B9444-crore-on-december-11-diis-buy-%E2%82%B91272-crore-20053072.htm",
 "BL_FX": "https://www.thehindubusinessline.com/markets/forex/rupee-gains-on-week-as-oil-prices-drop-ai-worries-draw-foreign-flows/article71803600.ece",
 "CM_AUTO": "https://www.capitalmarket.com/markets/news/post-session-news/quick-wrap-nifty-auto-index-records-a-surge-of-1-64/1754236",
 "STAR_US": "https://www.thestar.com.my/news/world/2026/12/12/us-stocks-close-mixed",
 "KITCO": "https://www.kitco.com/news/article/2026-12-11/gold-reclaims-3700-silver-recovers-falling-oil-prices-temper-inflation",
 "INVLIVE": "https://investinglive.com/stocks/nasdaq-rebounds-but-u-s-stocks-fall-for-the-week/",
 "AP_US": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-33be69a04075b597a0b49321d8698ea1",
 "TOI_PM": "https://www.timesofisrael.com/gadi-eisenkot-sworn-in-as-israels-15th-prime-minister-ending-netanyahu-era/",
 "GUARD_PM": "https://www.theguardian.com/world/2026/dec/10/gadi-eisenkot-sworn-in-as-israel-pm-ousting-benjamin-netanyahu",
 "AP_PM": "https://apnews.com/article/israel-eisenkot-government-knesset-vote-netanyahu-8058feabbbbea403437d9d1872545ffa",
 "HOUSE": "https://www.cbsnews.com/news/house-war-powers-iran-resolution-vote/",
 "ROLLCALL": "https://www.congress.gov/votes/house/119-2/354",
 "EDGE_ASIA": "https://edgeconsultancykw.com/asia-market-wrap-11-december-2026/",
 "EDGE_EU": "https://edgeconsultancykw.com/europe-market-wrap-11-december-2026/",
 "BT_ANTH": "https://www.businesstimes.com.sg/companies-markets/anthropic-set-wall-streets-verdict-post-ipo-doubts-fade",
 "MINT_CA": "https://www.livemint.com/market/stock-market-news/upcoming-dividend-split-bonus-record-dates-in-december-just-3-stocks-have-record-dates-left-in-2026-do-you-own-11796972826590.html",
 "BL_IPO_LIST": "https://www.thehindubusinessline.com/markets/ipo-listings-today-tmc-transformers-integris-medtech-and-travelstack-tech-make-contrasting-stock-market-debuts/article71802808.ece",
 "BL_IPO_SUB": "https://www.thehindubusinessline.com/markets/incred-holdings-ipo-subscribed-over-2x-veritas-finance-booked-73-so-far-on-final-day/article71803508.ece",
 "BS_AUTO": "https://www.business-standard.com/markets/news/auto-stocks-outperform-eicher-motors-hits-new-tata-motors-pv-m-m-gain-2-126121100281_1.html",
 "BHAV": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
 "COUNCIL": "https://www.consilium.europa.eu/en/press/press-releases/2026/12/09/eu-india-council-greenlights-signature-of-historic-free-trade-agreement/",
 "NSCALE": "https://finance.yahoo.com/technology/ai/articles/coreweave-oracle-nebius-stocks-fall-112210287.html",
 "ANTHDAY1": "https://leverageshares.com/us/anthropic-stock-news/anthropic-stock-price-day-one/",
 "Q2FY27": "https://www.infosys.com/investors/reports-filings/quarterly-results/2026-2027/q2/documents/ifrs-usd-press-release.pdf",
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

# ---------------- movers chart data (BSE bhavcopy 2026-12-11)
MOVERS = "Swiggy+11.40%TVS Motor+3.71%M&M+2.42%Asian Paints+2.31%Kotak Bank+2.10%Bajaj Auto+1.68%Wipro-1.25%HCLTech-1.57%Infosys-1.63%"

SB_TEXT = ("Open lines, BSE official closes, Friday 11 December: <b>Kotak Mahindra Bank</b> 520.90 (+2.10%) - trigger holds, thirty-third session above 437.55; the close is 19.1% above it (day's low 504.05, 15.2% above); stop far away at 420, 19.4% below the close. "
 "<b>ONGC</b> 220.30 (-0.45%) - twenty-first session below the 228 breakout line (high 221.50, 3.5% short of it); the 218.50 coil floor was pierced intraday for the first time, the low of 218.00 sitting 0.23% below it before the close recovered to 0.82% above. "
 "<b>JSW Steel</b> 1,312.20 (-0.33%) - target 1,370 untouched and 4.4% away (close equals the day's high); the low of 1,296.15 held 11.8% above the 1,158.95 floor, and the published worst-fill ratio is unchanged at 2.33:1. "
 "<b>Hindalco</b> 908.00 (-0.38%) - the close has slipped below the 911-912 zone, 0.33% under its lower edge, and the day's high of 911.00 only touched it; no stop was published, so nothing ends. "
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
 {"n": "1", "title": "Mon 14 Dec", "detail": "Shreeji Global FMCG trades ex-bonus in the ratio of one new share for every one held (" + L(SRC["MINT_CA"], "Livemint's corporate-action calendar") + "), and the banks that led Anthropic's listing come out of their research quiet period and publish their first reports on the company (" + L(SRC["BT_ANTH"], "The Business Times' report") + ")."},
 {"n": "2", "title": "Wed 16 Dec", "detail": "The EU-India free trade agreement is due to be signed in Brussels (" + L(SRC["COUNCIL"], "the Council's release") + "), and InCred Holdings and Veritas Finance list on the exchanges (" + L(SRC["BL_IPO_SUB"], "The Hindu BusinessLine's subscription report") + ")."},
 {"n": "3", "title": "Thu 17 - Fri 18 Dec", "detail": "The Bank of Japan meets on 17 and 18 December, and the European Central Bank and the Bank of England also decide policy next week (" + L(SRC["INVLIVE"], "investinglive's calendar note") + "; " + L(SRC["KITCO"], "Kitco's PM report") + ")."},
 {"n": "4", "title": "Next week", "detail": "United States producer prices and retail sales are due (" + L(SRC["KITCO"], "Kitco's PM report") + "), and Bosch's 3:1 bonus and its split from Rs 10 to Rs 2, with Bambino Agro Industries' final dividend of Rs 1.60 a share, have a record date of 23 December (" + L(SRC["MINT_CA"], "Livemint's corporate-action calendar") + ")."},
])

NOTES = bullets([
 "Sources read for this edition: The Hindu BusinessLine's session, forex and IPO reports; CNBC-TV18 for the provisional flows and the Nifty constituents; Capital Market for the Nifty Auto close; the BSE bhavcopy for every individual stock print and percentage in this paper; Xinhua via The Star, Kitco's PM report and investinglive for the United States close and its sector detail; Kitco for the gold, silver and crude settlements; The Edge's Asia and Europe wraps, taken from the exchanges' own pages; the Times of Israel, The Guardian and the Associated Press for the change of prime minister in Israel, and CBS News and the House's roll call 354 for Thursday's war-powers vote; The Business Times for Anthropic's quiet period and the pre-listing research forecasts; Livemint for what is left of the corporate-action calendar; Business Standard for the auto session and the Connected Vehicle Security Act; and The Hindu BusinessLine's subscription report for InCred Holdings and Veritas Finance.",
 "Where sources disagreed, this is what was used. The Dow close is printed at 48,993.88, down 154.71 points, the figure in Xinhua's and Kitco's reports; one wire has 48,998.91 and 155.02, which does not reconcile with the same day's other figures, and is not used. The rupee is printed at 92.42, up 0.4 per cent, the Reuters figure carried by The Hindu BusinessLine; a domestic agency's 92.64 and 92.9850 do not reconcile with Thursday's 92.75 and are not used. Gold is printed as the spot price late on Friday, $3,727.10, and not as a Comex settlement, because the two available settlement tables disagree; the word spot is used wherever the figure appears. Friday's Brent is printed as the settlement of $84.77 rather than the intraday quote of $85.86 that a wire carried at 3:30 in the afternoon in Mumbai, and the difference is explained in Finance Goldmine.",
 "Breadth is printed as the BSE's advance-decline ratio of 0.83 alongside 36 of 50 Nifty constituents higher, because the two measure different universes: the index counts its largest companies, the ratio counts every share that traded on the BSE. The smallcap index is printed at -0.40 per cent from the same report. No NSE surface was fetched for this edition; every price is the BSE's own print.",
 "The setup board's reference prices are unchanged from the edition that published them and are re-scored against Friday's official closes only. ONGC remains a watchlist line and not a board line because at a 228 fill it pays 1.13:1, under the 1:2 screen. Hindalco has no published stop, so its close is stated and nothing is inferred from it.",
 "This paper reports and explains; it does not predict. No forecast, target or outlook from any analyst or agency is presented as a fact about the future.",
])

# ---------------- parse the draft
groups = []
cur = None
for line in open("paper68-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip():
        continue
    if line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur)
        continue
    if cur is None:
        continue
    if line.startswith("[CHART: movers]"):
        cur["blocks"].append(chart(MOVERS)); continue
    if line.startswith("[CHART: board]"):
        cur["blocks"].append(chart(SB_TEXT)); cur["blocks"].append(chart(JSW_SVG)); continue
    if line.startswith("[ROWS:"):
        cur["blocks"].append(BOARD_ROWS if "board scoring" in line else WEEK_ROWS); continue
    if line.startswith("[SOURCES LIST]"):
        cur["blocks"].append(NOTES); continue
    cur["blocks"].append(para(line))

# ---------------- inline source links, by (group index, paragraph index)
def S(*pairs):
    out = []
    for href, label in pairs:
        out.append(L(SRC[href], label))
    return " (" + "; ".join(out) + ")."

SUFFIX = {
 (0,0): S(("KITCO","Kitco's settlement report"),("TOI_PM","the Times of Israel's report"),("HOUSE","CBS News' report of the vote")),
 (0,1): S(("BL_CLOSE","The Hindu BusinessLine's session report"),("CNBC_FLOWS","CNBC-TV18's close")),
 (0,2): S(("BL_CLOSE","The Hindu BusinessLine's report"),("CNBC_FLOWS","CNBC-TV18's flow data"),("BL_FX","Reuters' rupee report via The Hindu BusinessLine")),
 (0,3): S(("STAR_US","Xinhua's close report"),("INVLIVE","investinglive's closing levels")),
 (0,4): S(("EDGE_ASIA","The Edge's Asia wrap, from the exchanges' own pages")),
 (0,5): S(("BT_ANTH","The Business Times' report")),
 (0,6): S(("KITCO","Kitco's PM report"),("BT_ANTH","The Business Times' report"),("COUNCIL","the Council's release")),
 (1,0): S(("KITCO","Kitco's settlement report"),("HOUSE","CBS News"),("TOI_PM","the Times of Israel")),
 (1,1): S(("BL_CLOSE","The Hindu BusinessLine"),("CNBC_FLOWS","CNBC-TV18")),
 (1,2): S(("BL_CLOSE","The Hindu BusinessLine's breadth data"),("CNBC_FLOWS","CNBC-TV18")),
 (1,3): S(("CNBC_FLOWS","CNBC-TV18's provisional data"),("BL_FX","Reuters' rupee report")),
 (1,4): S(("STAR_US","Xinhua's close report"),("INVLIVE","investinglive's weekly table")),
 (1,5): S(("INVLIVE","investinglive's movers")),
 (1,6): S(("BT_ANTH","The Business Times' report")),
 (2,0): S(("BL_CLOSE","The Hindu BusinessLine's session report"),("CNBC_FLOWS","CNBC-TV18"),("CM_AUTO","Capital Market's index wrap")),
 (2,1): S(("BL_CLOSE","The Hindu BusinessLine"),("CM_AUTO","Capital Market")),
 (2,2): S(("CNBC_FLOWS","CNBC-TV18's provisional data")),
 (2,3): S(("BL_FX","Reuters' rupee report via The Hindu BusinessLine")),
 (2,4): S(("STAR_US","Xinhua's close report"),("INVLIVE","investinglive")),
 (2,5): S(("EDGE_ASIA","The Edge's Asia wrap"),("EDGE_EU","The Edge's Europe wrap")),
 (2,6): S(("KITCO","Kitco's PM report")),
 (3,0): S(("BL_IPO_LIST","The Hindu BusinessLine's listing report")),
 (3,1): S(("BL_IPO_SUB","The Hindu BusinessLine's subscription report")),
 (3,2): S(("BL_IPO_LIST","The Hindu BusinessLine's listing report")),
 (4,0): S(("BHAV","BSE's official bhavcopy")),
 (4,2): S(("BHAV","BSE's official bhavcopy"),("BS_AUTO","Business Standard's report of the auto session")),
 (5,0): S(("MINT_CA","Livemint's corporate-action calendar")),
 (5,1): S(("MINT_CA","Livemint's corporate-action calendar")),
 (6,0): S(("BL_CLOSE","The Hindu BusinessLine's breadth data")),
 (6,1): S(("Q2FY27","Infosys's September-quarter release")),
 (6,2): S(("BT_ANTH","The Business Times' report of Goldman's pre-listing forecast")),
 (6,3): S(("KITCO","Kitco's PM report"),("BL_FX","Reuters' report of the intraday quote")),
 (7,0): S(("BT_ANTH","The Business Times' report"),("ANTHDAY1","Leverage Shares' day-one table")),
 (7,1): S(("INVLIVE","investinglive's movers"),("ANTHDAY1","Leverage Shares' day-one table")),
 (7,2): S(("INVLIVE","investinglive"),("NSCALE","GuruFocus' report of the Nscale delay via Yahoo Finance"),("BT_ANTH","The Business Times")),
 (8,0): S(("KITCO","Kitco's PM report"),("HOUSE","CBS News"),("GUARD_PM","The Guardian")),
 (8,1): S(("KITCO","Kitco's PM report"),("GUARD_PM","The Guardian's report")),
 (8,2): S(("KITCO","Kitco's PM report")),
 (9,0): S(("BHAV","BSE's official bhavcopy")),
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
                if h.endswith("."):
                    b["html"] = h[:-1] + sfx
                else:
                    b["html"] = h + sfx
            pi += 1

apply_suffixes(groups)

# ---------------- word count
txt = []
for grp in groups:
    for b in grp["blocks"]:
        for k in ("html", "svg"):
            if k in b:
                txt.append(re.sub(r"<[^>]+>", " ", b[k]))
        for it in b.get("items", []):
            if isinstance(it, dict):
                txt.append(it.get("title", "") + " " + it.get("detail", ""))
            else:
                txt.append(it)
words = len(" ".join(txt).split())

fact = ("Edition 68. Saturday 12 December 2026. This edition runs {:,} words. "
 "Oil had its worst session since August, with Brent settling at $84.77 a barrel and West Texas Intermediate at $77.20, both down about 6 per cent, after the House passed another resolution to constrain action against Iran and Gadi Eisenkot replaced Benjamin Netanyahu as Israel's prime minister; "
 "the Nifty rose 202.35 points to 25,921.80 and the Sensex 765.42 points to 84,605.19 on a day when more BSE shares fell than rose; "
 "Wall Street closed mixed but lost 3.2 per cent on the S&P 500 over the week; "
 "foreign investors sold Rs 444.45 crore of Indian shares and domestic institutions bought Rs 1,272.32 crore; "
 "the rupee closed at 92.42; "
 "three companies listed, with TMC Transformers closing at its upper circuit and Travelstack Tech below its issue price, and InCred Holdings and Veritas Finance closed their books at 4.41 and 1.06 times. "
 "The long read: Infosys, and the January 1990 lunch at which its founders turned down two crore rupees.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The long read: Infosys - seven men who started in a Bombay room in July 1981 with about two hundred and fifty dollars, "
 "a joint venture that collapsed in 1989 and left the company close to winding up, "
 "a two-crore-rupee offer in January 1990 that most of the founders wanted to accept, "
 "an issue that the Controller of Capital Issues had capped at a one-rupee premium, "
 "a Nasdaq listing at thirty-four dollars a share in 1999, and a Friday close of 1,205 rupees with growth guided to 1 to 2 per cent.")

out = {"day": 68,
       "meta": {"date": "Saturday 12 December 2026", "short": "Sat 12 Dec", "longread": "68"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}

json.dump(out, open("editions-src/day-68.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], len(g["blocks"]), [b["t"] for b in g["blocks"]])
