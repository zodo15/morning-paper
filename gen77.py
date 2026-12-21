import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "RBI": "https://www.rbi.org.in/ScriptS/BS_PressReleaseDisplay.aspx",
 "RBI_VRR": "https://www.cnbctv18.com/business/finance/rbi-1-trillion-28-day-vrr-auction-december-21-2026-20057668.htm",
 "PIB_IDBI": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2323318&lang=1&reg=3",
 "BS_DISINV": "https://www.business-standard.com/economy/news/psu-disinvestment-hits-8-year-high-at-60-262-crore-idbi-bank-sale-leads-126122000131_1.html",
 "HINDU_IDBI": "https://www.thehindu.com/business/Industry/cabinet-approves-fairfaxs-52878-cr-bid-for-idbi-bank-largest-fdi-ever-in-indias-financial-sector/article71583489.ece",
 "BL_SEBI": "https://www.thehindubusinessline.com/markets/sebi-board-may-scrap-additional-fpi-disclosures-halve-sme-ipo-entry-size/article71838348.ece",
 "HINDU_MINE": "https://www.thehindu.com/news/national/west-bengal/west-bengal-asansol-chinakuri-mine-asansol-blast-live-updates-search-rescue-operation-death-toll-news/article71837352.ece",
 "ET_ARRESTS": "https://economictimes.indiatimes.com/news/india/two-more-arrested-rescue-slows-as-waterlogging-hampers-operations/articleshow/136903288.cms",
 "ANTHROPIC": "https://www.anthropic.com/news/expanding-safeguards-ai-research",
 "TECHCRUNCH": "https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/",
 "MINT_PARL": "https://www.livemint.com/economy/parliament-winter-session-sensex-rejig-ipo-rush-11797707970772.html",
 "ET_CONGRESS": "https://economictimes.indiatimes.com/news/politics-and-nation/congress-to-oppose-bill-raising-foreign-investment-cap-in-public-sector-banks-to-49/articleshow/136893328.cms",
 "BL_BILL": "https://www.thehindubusinessline.com/economy/govt-plans-to-raise-foreign-investment-cap-in-sbi-11-psbs-to-49-mandate-woman-directors/article71831170.ece",
 "BSE_INDEX": "https://www.bseindices.com/Downloads/MediaRelease/Reconstitutionofindices20112026_20262011.pdf",
 "BT_IPO": "https://www.businesstoday.in/markets/ipo-corner/story/ipos-this-week-9-issues-worth-rs-10500-crore-to-close-carlsberg-sagar-defence-among-key-names-574554-2026-12-20",
 "CARLSBERG": "https://carlsberggroup.com/newsroom/carlsberg-india-limited-announces-initial-public-offering/",
 "HINDU_BRICS": "https://www.thehindu.com/news/international/india-hands-over-brics-chairship-to-china/article71838048.ece",
 "MINT_HOLIDAY": "https://www.livemint.com/market/stock-market-news/stock-market-holiday-next-week-nifty-sensex-to-remain-closed-on-christmas-day-dec-25-check-mcx-holiday-schedule-11797686760609.html",
 "BL_PSU": "https://www.thehindubusinessline.com/markets/psu-banks-lead-late-rally-as-nifty-ends-above-25700/article71830767.ece",
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-18th-december-2026/article71829641.ece",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/five-straight-sessions-of-fii-buying-foreign-investors-add-rs-4126-crore-on-friday-20057268.htm",
 "PTI_RUPEE": "https://theprint.in/economy/rupee-falls-11-paise-to-close-at-92-38-against-us-dollar/3130754/",
 "CNBC_US": "https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html",
 "MS_OIL": "https://www.morningstar.com/news/dow-jones/202612186341/front-month-ice-brent-crude-rose-619-this-week-to-settle-at-9002-data-talk",
 "XINHUA_OIL": "https://www.thestar.com.my/news/world/2026/12/19/crude-futures-settle-mixed",
 "BHAV11": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
 "BHAV18": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261218_F_0000.CSV",
 "FED_STMT": "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm",
 "ECB_DEC": "https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html",
 "BOE_DEC": "https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/december-2026",
 "BOJ_DEC": "https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf",
}

SUFFIX = [
 ("The banking bill is the item", [("BL_BILL","BusinessLine on the bill's scope"),("ET_CONGRESS","The Economic Times on the Congress's opposition"),("MINT_PARL","Mint on the session's length")]),
 ("The second dated event is smaller", [("RBI_VRR","CNBC-TV18 on the Reserve Bank's release of 18 December")]),
 ("The fiscal story underneath both", [("BS_DISINV","PTI's report carried by Business Standard")]),
 ("The large item, though, has not been paid for", [("PIB_IDBI","the government's release of 14 October"),("HINDU_IDBI","The Hindu's report of it")]),
 ("The human story of the weekend", [("HINDU_MINE","The Hindu's live file"),("ET_ARRESTS","The Economic Times")]),
 ("In technology, Anthropic's own note", [("ANTHROPIC","Anthropic's note of 18 December")]),
 ("And a diplomatic item", [("HINDU_BRICS","The Hindu")]),
 ("The index change at the open", [("BSE_INDEX","the index provider's reconstitution notice")]),
 ("The calendar for the week is short", [("MINT_HOLIDAY","Mint on the holiday")]),
 ("The primary market has a heavier week", [("BT_IPO","Business Today's calendar"),("CARLSBERG","Carlsberg's own announcement of the issue")]),
 ("The SME part of that calendar", [("BL_SEBI","BusinessLine")]),
 ("The rupee closed Friday", [("PTI_RUPEE","PTI's report of the close and the week")]),
 ("The domestic answer to a tight money market", [("RBI_VRR","CNBC-TV18 on the Reserve Bank's release")]),
 ("Oil is where the week's real move was", [("MS_OIL","the Dow Jones settle report"),("XINHUA_OIL","Xinhua")]),
 ("Behind the currency and the crude price", [("PTI_RUPEE","PTI on the dollar index"),("FED_STMT","the Federal Reserve's statement of 9 December"),("ECB_DEC","the ECB's decisions of 17 December"),("BOJ_DEC","the Bank of Japan's decision of 18 December"),("BOE_DEC","the Bank of England's summary of 17 December")]),
 ("Anthropic's note of 18 December is the substantive", [("ANTHROPIC","Anthropic's note of 18 December")]),
 ("The criticism is real", [("TECHCRUNCH","TechCrunch's report of 19 December")]),
 ("The Reserve Bank is holding one this morning", [("RBI","the Reserve Bank's press releases")]),
 ("Kotak Mahindra Bank closed the week", [("BHAV11","BSE's bhavcopies for 11 and 18 December"),("BHAV18","the same two files")]),
 ("The board was not re-scored", [("BHAV18","BSE's bhavcopy for 18 December")]),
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
  {"n": "1", "title": "Mon 21 Dec", "detail": "Parliament's Winter Session opens, with seven sitting days to 30 December; the Reserve Bank's one lakh crore rupee 28-day variable rate repo auction runs from 9:30 to 10:00; and Shriram Finance replaces Trent in the Sensex from the open (" + L(SRC["BSE_INDEX"], "the index provider") + ")."},
  {"n": "2", "title": "Tue 22 Dec", "detail": "SEBI's board meets, with the foreign portfolio investor disclosure framework and the SME listing rules on the agenda and nothing decided in advance (" + L(SRC["BL_SEBI"], "BusinessLine") + "); the Nifty's weekly contract expires the same day; and the United Kingdom publishes revised third-quarter GDP figures (" + L(SRC["MINT_PARL"], "Mint") + ")."},
  {"n": "3", "title": "Wed 23 and Thu 24 Dec", "detail": "The last two full sessions before the holiday. November's core sector output is due during the week and this paper has no confirmed release date for it."},
  {"n": "4", "title": "Fri 25 Dec", "detail": "The market is closed for Christmas, which leaves four trading sessions this week (" + L(SRC["MINT_HOLIDAY"], "Mint") + ")."},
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
for line in open("paper77-draft.md", encoding="utf-8").read().split("\n"):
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
        continue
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

fact = ("Edition 77. Monday 21 December 2026. This edition runs {:,} words. "
 "There was no trading session on Saturday or Sunday; the last print is Friday 18 December, when the Nifty 50 closed at 25,728.55 and the Sensex at 83,654.40, down 0.75 per cent and about 950 points over the week, with pharmaceutical and healthcare indices up nearly 5 per cent each and public sector banks down more than 4. "
 "Parliament's Winter Session opens today with seven sitting days to 30 December, and the government has said it will bring a bill raising the foreign investment ceiling in public sector banks to 49 per cent; the Reserve Bank holds a one lakh crore rupee 28-day variable rate repo auction this morning, with repayment on 18 January 2027. "
 "SEBI's board meets tomorrow and is expected to consider withdrawing the additional disclosure requirements for foreign portfolio investors and halving the minimum investment in SME initial public offerings; nothing has been decided. "
 "Shriram Finance replaces Trent in the Sensex from today's open, and the Chinakuri mine disaster in West Bengal now stands at 42 dead with 35 bodies recovered. "
 "The long read: IDBI Bank.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "There was no session at the weekend, so the paper's prices are Friday's and the news is the weekend's: Parliament opens with a banking bill, the Reserve Bank supplies a lakh crore of 28-day money this morning, and SEBI's board decides tomorrow. "
 "The long read: IDBI Bank - a development finance institution created by statute in 1964, converted into a commercial bank in 2004, put into the central bank's corrective framework in 2017, repaired at public expense, and now being sold to Fairfax at the top of its own recovery.")

out = {"day": 77,
       "meta": {"date": "Monday 21 December 2026", "short": "Mon 21 Dec", "longread": "77"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-77.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
