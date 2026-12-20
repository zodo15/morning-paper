import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "SEBI_BS": "https://www.business-standard.com/markets/news/sebi-board-to-take-up-fpi-relief-sme-ipo-reforms-fund-use-norms-on-dec-22-126121801126_1.html",
 "SEBI_ET": "https://economictimes.indiatimes.com/markets/stocks/news/sebi-likely-to-consider-plan-to-scrap-additional-disclosures-for-fpis/articleshow/136868203.cms",
 "SEBI_BL": "https://www.thehindubusinessline.com/markets/sebi-panel-backs-scrapping-additional-disclosure-norms-for-fpis/article71814565.ece",
 "NCPCR": "https://newsonair.gov.in/centre-releases-draft-guidelines-for-safe-use-of-social-media-and-online-gaming-platforms-by-children/",
 "CHINAKURI": "https://indianexpress.com/article/india/india-news-live-updates-19-december-2026-delhi-mumbai-lucknow-weather-up-punjab-election-cm-kamal-yojana-up-aadhaar-11012419/",
 "INDIGO_TOI": "https://timesofindia.indiatimes.com/business/india-business/days-after-us-trade-deal-indigo-board-approves-execution-of-record-cfm-order/articleshow/136882222.cms",
 "INDIGO_MOU": "https://www.goindigo.in/press-releases/indigo-cfm-sign-mou-for-1000-leap-1a-engines.html",
 "INDIGO_FY26": "https://www.goindigo.in/press-releases/indigo-fy2026-capacity-and-income-growth.html",
 "INDIGO_AR": "https://www.goindigo.in/content/dam/s6web/in/en/assets/investor-relations/policies/2026/annual_report_FY26.pdf",
 "BL_PSU": "https://www.thehindubusinessline.com/markets/psu-banks-lead-late-rally-as-nifty-ends-above-25700/article71830767.ece",
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-18th-december-2026/article71829641.ece",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/five-straight-sessions-of-fii-buying-foreign-investors-add-rs-4126-crore-on-friday-20057268.htm",
 "PTI_RUPEE": "https://theprint.in/economy/rupee-falls-11-paise-to-close-at-92-38-against-us-dollar/3130754/",
 "CNBC_US": "https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html",
 "FED_STMT": "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm",
 "ECB_DEC": "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html",
 "BOE_DEC": "https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026",
 "BOJ_DEC": "https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf",
 "MS_OIL": "https://www.morningstar.com/news/dow-jones/202612186341/front-month-ice-brent-crude-rose-619-this-week-to-settle-at-9002-data-talk",
 "XINHUA_OIL": "https://www.thestar.com.my/news/world/2026/12/19/crude-futures-settle-mixed",
 "BHAV11": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
 "BHAV18": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261218_F_0000.CSV",
}

SUFFIX = [
 ("There was no trading session", [("BHAV18","BSE's official bhavcopy for 18 December"),("BL_PSU","BusinessLine's weekly wrap")]),
 ("The week's event is on Tuesday", [("SEBI_BS","Business Standard on the board's agenda"),("SEBI_ET","The Economic Times")]),
 ("That item is not the same", [("BL_PSU","BusinessLine's report of the session")]),
 ("The National Commission", [("NCPCR","the government's news service")]),
 ("In West Bengal the Chinakuri", [("CHINAKURI","the Indian Express live file citing PTI")]),
 ("On Saturday IndiGo's board", [("INDIGO_TOI","The Times of India's report"),("INDIGO_MOU","IndiGo's July release on the memorandum")]),
 ("Inside the week, the rotation", [("BL_PSU","BusinessLine's weekly wrap"),("CNBC_FLOWS","CNBC-TV18 on the flows")]),
 ("The long read is IndiGo", [("INDIGO_FY26","IndiGo's results release for the year ended 31 March 2026")]),
 ("Start with what Tuesday is and is not", [("SEBI_BS","Business Standard"),("SEBI_ET","The Economic Times")]),
 ("The distinction that will be lost", [("BL_PSU","BusinessLine")]),
 ("The rest of the agenda", [("SEBI_BS","Business Standard on the board's agenda")]),
 ("The human story of the weekend", [("CHINAKURI","the Indian Express live file citing PTI")]),
 ("On the regulatory side away from markets", [("NCPCR","the government's news service")]),
 ("The market's own week", [("BL_PSU","BusinessLine's weekly wrap")]),
 ("What comes next is a calendar", [("SEBI_BS","Business Standard"),("BL_PSU","BusinessLine on the expiry and the holiday")]),
 ("The index: the Nifty 50 closed the week", [("BHAV18","BSE's official bhavcopy for 18 December"),("BL_PSU","BusinessLine's weekly wrap")]),
 ("The sector week:", [("BL_PSU","BusinessLine")]),
 ("The flows: foreign investors bought a net", [("CNBC_FLOWS","CNBC-TV18's provisional data")]),
 ("The rupee's week:", [("PTI_RUPEE","PTI's report of the rupee's close and its week")]),
 ("The oil week:", [("MS_OIL","the Dow Jones settle report"),("XINHUA_OIL","Xinhua")]),
 ("The American week:", [("CNBC_US","CNBC's close report")]),
 ("The primary market's week ahead", [("SEBI_BS","Business Standard on the board's agenda")]),
 ("That is a gate, not a listing", [("SEBI_ET","The Economic Times")]),
 ("The week's dispersion", [("BHAV11","BSE's bhavcopies for 11 and 18 December"),("BHAV18","the same two files")]),
 ("The week's losers", [("BHAV18","the same two bhavcopies")]),
 ("The corporate action of the weekend", [("INDIGO_TOI","The Times of India"),("INDIGO_MOU","IndiGo's July release")]),
 ("The other dated item", [("BL_CLOSE","BusinessLine's session blog")]),
 ("The rupee's week is the clearest", [("PTI_RUPEE","PTI's report")]),
 ("Oil went the other way", [("MS_OIL","the Dow Jones settle report"),("XINHUA_OIL","Xinhua")]),
 ("Behind both is the dollar", [("PTI_RUPEE","PTI on the dollar index"),("FED_STMT","the Federal Reserve's statement of 9 December"),("ECB_DEC","the ECB's decisions of 17 December"),("BOJ_DEC","the Bank of Japan's decision of 18 December"),("BOE_DEC","the Bank of England's summary of 17 December")]),
 ("The fiscal side closed the week", [("PTI_RUPEE","PTI's report of the direct tax data")]),
 ("The week in artificial intelligence", [("CNBC_US","CNBC's close report")]),
 ("The strongest group on Friday", [("CNBC_US","CNBC")]),
 ("The board was not re-scored", [("BHAV18","BSE's official bhavcopy for 18 December")]),
 ("Kotak Mahindra Bank closed the week", [("BHAV11","BSE's bhavcopies for 11 and 18 December"),("BHAV18","the same two files")]),
 ("The screen did not run", [("BHAV18","BSE's bhavcopy for 18 December")]),
]

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

MOVERS = ("Bajaj Healthcare+39.56%SETL+34.34%Quick Heal+29.86%BLS International+22.61%"
          "Centum+22.38%Unichem Labs+20.89%Solara Active+18.37%"
          "Shipping Corp-16.46%Remagnet-15.76%Bank of Maharashtra-12.24%"
          "Waaree Energies-10.79%Premier Energies-10.36%")

SB_TEXT = ("Open lines, BSE official closes, week to Friday 18 December: <b>Kotak Mahindra Bank</b> 521.10 (+0.04% over the week) - trigger holds, thirty-eighth session above 437.55; the close is 19.09% above it; stop far away at 420. "
 "<b>ONGC</b> 217.30 (-1.36% over the week) - a fourth consecutive close below the 218.50 coil floor, 0.55% beneath it, though Friday's high of 218.60 traded above the floor; the 228 breakout line is 4.93% away. "
 "<b>JSW Steel</b> 1,325.00 (+0.98% over the week) - the 1,370 target 3.40% away, the 1,158.95 floor 12.52% below the close. "
 "<b>Hindalco</b> 925.45 (+1.92% over the week) - 1.47% above the top of the 911-912 zone, still with no published stop. "
 "Ledger and shelved lines: HCLTech 1,445.95, Infosys 1,098.00, Voltas 1,201.20, Tech Mahindra 960.00. No session on Saturday or Sunday, so nothing was re-scored.")

def jsw_svg():
    lo, hi, now, tgt = 1158.95, 1370.0, 1325.00, 1370.0
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (tgt - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Friday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Fri close 1,325.00</text>'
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
  {"n": "1", "title": "Tue 22 Dec", "detail": "SEBI's board meets, with the additional disclosure framework for foreign portfolio investors, SME listing rules, oversight of how companies use issue proceeds, and governance norms for market infrastructure institutions on the agenda (" + L(SRC["SEBI_BS"], "Business Standard") + "). The Nifty contract for the week expires the same day (" + L(SRC["BL_PSU"], "BusinessLine") + ")."},
  {"n": "2", "title": "Fri 25 Dec", "detail": "The market is closed for Christmas, so the week has four trading sessions."},
])

NOTES = bullets([
 "Sources read for this edition: Business Standard and The Economic Times for SEBI's board agenda on 22 December, and BusinessLine's earlier report that a SEBI panel backed scrapping the additional disclosure norms; the government's news service for the draft guidelines on children's use of social media and gaming; The Indian Express's live file, citing PTI, for the Chinakuri mine disaster and the official bulletin's numbers; The Times of India and IndiGo's own July release for the CFM agreements; BusinessLine for the week's market numbers, the BSE transaction-charge change and the expiry and holiday calendar; CNBC-TV18 for the provisional flows; PTI's report carried by ThePrint for the rupee, the dollar index and the direct tax data; the Dow Jones settle report carried by Morningstar and Xinhua for the oil closes; CNBC for the American week and the artificial-intelligence items; and BSE's official bhavcopies for 11 and 18 December for every individual stock print and every weekly calculation in this paper.",
 "There was no trading on Saturday or Sunday, so every market number in this edition is the week to Friday 18 December and is described as the week. Friday's closes are carried as Friday's, not as a new session. The weekly movers are computed from the two Friday bhavcopies, and the chart excludes bond rows, rights entitlements, illiquid tickers and Choice International's 48.56 per cent corporate-action fall, because a move of that kind is not a verdict from the market.",
 "The regulatory items are printed at the level of certainty their sources support. SEBI's board is expected to consider a set of proposals on 22 December and has decided nothing, so every verb about it stays conditional. The child rights commission has published draft guidelines and invited comments, which is a consultation. Friday's public sector bank rally followed a report that the government is considering raising the foreign investment limit in state-owned lenders, which is a report about a consideration. The edition keeps those three levels apart and says which is which.",
 "The Chinakuri mine disaster is printed with the toll the official bulletin gives as of writing, 42 dead with 34 bodies recovered and eight still to be retrieved, and no cause is asserted. If the bulletin's numbers move before publication, the later set is the one that prints.",
 "The long read's peg is handled carefully: the CFM order was announced in July, Saturday's filing was a general update with no press release, and the only new fact is that the agreements became definitive. The edition says that rather than presenting Saturday as news of an order.",
 "This paper reports and explains; it does not predict. No view on what SEBI's board will decide, no forecast for the rupee or for IndiGo's next quarter, and no expectation about the year-end rally is printed anywhere in this edition.",
])

def apply_suffixes(groups):
    for grp in groups:
        for b in grp["blocks"]:
            if b["t"] != "p":
                continue
            h = b["html"]
            for marker, pairs in SUFFIX:
                if h.startswith(marker) or marker in h[:120]:
                    sfx = " (" + "; ".join(L(SRC[k], l) for k, l in pairs) + ")."
                    b["html"] = (h[:-1] + sfx) if h.endswith(".") else (h + sfx)
                    break

groups = []
cur = None
for line in open("paper76-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 76. Sunday 20 December 2026. This edition runs {:,} words. "
 "There was no trading session on Saturday or Sunday; over the week to Friday 18 December the Nifty 50 fell 0.75 per cent and the Sensex about 950 points, while pharmaceutical and healthcare indices gained nearly 5 per cent each and public sector banks fell more than 4 per cent, and foreign investors bought on all five sessions. "
 "SEBI's board meets on Tuesday 22 December and is expected to consider scrapping the additional disclosure framework for foreign portfolio investors, along with SME listing reforms, oversight of how companies use issue proceeds and governance norms for market infrastructure institutions; nothing has been decided. "
 "The National Commission for Protection of Child Rights has published draft guidelines on children's use of social media and gaming and invited comments, and the Chinakuri coal mine disaster in West Bengal stands at 42 dead with 34 bodies recovered, per an official bulletin cited by PTI. "
 "On Saturday IndiGo's board approved execution of its CFM agreements for more than 1,000 LEAP-1A engines and a dedicated engine MRO facility in India, on an order announced in July. "
 "The long read: IndiGo.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "There was no session this weekend, so the paper measures the week to Friday and looks at what Tuesday will decide: SEBI's board takes up the foreign portfolio investor disclosure framework, which is a different rule from the report that moved public sector banks on Friday. "
 "The long read: IndiGo - a hundred aircraft ordered before the first flight, one type of aeroplane for twenty years, a thousand engines signed for on Saturday, and a year in which the rupee took more out of the reported result than the operations put in.")

out = {"day": 76,
       "meta": {"date": "Sunday 20 December 2026", "short": "Sun 20 Dec", "longread": "76"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-76.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
