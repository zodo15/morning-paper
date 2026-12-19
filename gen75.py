import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-18th-december-2026/article71829641.ece",
 "BL_PSU": "https://www.thehindubusinessline.com/markets/psu-banks-lead-late-rally-as-nifty-ends-above-25700/article71830767.ece",
 "BS_CLOSE": "https://www.business-standard.com/markets/news/stock-market-live-december-18-nse-bse-sensex-today-nifty50-gift-nifty-oyo-share-price-atomberg-technologies-share-126121800062_1.html",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/five-straight-sessions-of-fii-buying-foreign-investors-add-rs-4126-crore-on-friday-20057268.htm",
 "PTI_RUPEE": "https://theprint.in/economy/rupee-falls-11-paise-to-close-at-92-38-against-us-dollar/3130754/",
 "CNBC_US": "https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html",
 "AP_US": "https://apnews.com/article/stocks-markets-rates-oil-nvidia-a75a8821396d828af35003cb0aafb3b7",
 "AP_INDEX": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-d4b680a5fa081093dd08a4b022ae55ac",
 "MS_OIL": "https://www.morningstar.com/news/dow-jones/202612186341/front-month-ice-brent-crude-rose-619-this-week-to-settle-at-9002-data-talk",
 "XINHUA_OIL": "https://www.thestar.com.my/news/world/2026/12/19/crude-futures-settle-mixed",
 "NSE_INDICES": "https://www.nseindia.com/api/allIndices",
 "BHAV18": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261218_F_0000.CSV",
 "CIPLA_Q2": "https://www.cipla.com/sites/default/files/Cipla_Q2FY27-Press-Release.pdf",
 "CIPLA_IP": "https://www.cipla.com/sites/default/files/Q2-FY27-Investor-Presentation.pdf",
 "CIPLA_AR": "https://www.cipla.com/sites/default/files/Cipla-Annual-Report-FY2025-26.pdf",
 "MSF_2001": "https://www.msf.org/aids-triple-therapy-less-1-day",
 "MC_CIPLA": "https://www.moneycontrol.com/news/business/earnings/cipla-q2-results-net-profit-plunges-35-to-rs-878-crore-revenue-falls-2-4-yoy-14061203.html",
}

SUFFIX = [
 ("The Indian market ended the week", [("BL_CLOSE","The Hindu BusinessLine's report of the session"),("BS_CLOSE","Business Standard's close report")]),
 ("Public sector banks led", [("NSE_INDICES","the NSE's index file for the session"),("BL_PSU","BusinessLine on the report behind the PSU bank rally")]),
 ("Foreign investors bought a net Rs 4,126.17 crore", [("CNBC_FLOWS","CNBC-TV18 on the provisional flows")]),
 ("The week as a whole went the other way", [("BL_PSU","BusinessLine's weekly wrap")]),
 ("The macro event of the day was in Tokyo", [("CNBC_US","CNBC on the Bank of Japan's decision"),("BL_CLOSE","BusinessLine's session blog")]),
 ("In the United States the rebound ran a third day", [("CNBC_US","CNBC's close report"),("AP_US","the Associated Press")]),
 ("Brent settled at 90.02", [("MS_OIL","the Dow Jones settle report carried by Morningstar"),("XINHUA_OIL","Xinhua's settle report")]),
 ("The long read is Cipla", [("CIPLA_Q2","Cipla's September-quarter release"),("CIPLA_AR","its annual report for the year ended 31 March 2026")]),
 ("Start with the shape of the week", [("BL_PSU","BusinessLine's weekly wrap")]),
 ("The reason the banks moved is a report", [("BL_PSU","BusinessLine")]),
 ("The macro story is now global", [("CNBC_US","CNBC"),("BL_CLOSE","BusinessLine's session blog")]),
 ("The flows tell a different story", [("CNBC_FLOWS","CNBC-TV18's provisional data")]),
 ("The rupee is the number that carries the cost", [("PTI_RUPEE","PTI's report of the rupee's close")]),
 ("What the American tape is doing", [("AP_US","the Associated Press"),("AP_INDEX","its index scorecard")]),
 ("What to watch next week is a calendar", [("BL_PSU","BusinessLine's session report")]),
 ("India, Friday: the Sensex closed at 83,654.40", [("NSE_INDICES","the NSE's index file for the session")]),
 ("The sector split, exchange closes", [("NSE_INDICES","the NSE's index file for the session")]),
 ("Flows, provisional: foreign investors bought a net Rs 4,126.17 crore", [("CNBC_FLOWS","CNBC-TV18")]),
 ("Rupee: 92.38 to the dollar", [("PTI_RUPEE","PTI via ThePrint"),("CNBC_FLOWS","CNBC-TV18 for the intraday low")]),
 ("United States, Friday: the S&P 500 rose 1.46 per cent", [("CNBC_US","CNBC"),("AP_US","the Associated Press")]),
 ("Oil: Brent settled at 90.02 dollars", [("MS_OIL","the Dow Jones settle report"),("XINHUA_OIL","Xinhua")]),
 ("Asia, Friday: Japan's Nikkei 225 rose", [("CNBC_US","CNBC's Asia coverage")]),
 ("The listing of the week was Oyo's parent", [("BL_CLOSE","BusinessLine's session blog")]),
 ("One thing a reader who checks the exchange file", [("BHAV18","BSE's official bhavcopy for 18 December")]),
 ("Friday's index number was 0.08 per cent", [("BHAV18","BSE's official bhavcopy for 18 December")]),
 ("The losers were concentrated in the energy-transition names", [("BHAV18","the same bhavcopy")]),
 ("The Bombay Stock Exchange, whose own shares rose", [("BL_CLOSE","BusinessLine's session blog")]),
 ("Black Box has won an additional order", [("BL_CLOSE","BusinessLine's session blog")]),
 ("The oil week is the one to read carefully", [("MS_OIL","the Dow Jones settle report"),("XINHUA_OIL","Xinhua")]),
 ("For India the arithmetic runs through the import bill", [("PTI_RUPEE","PTI's report of the rupee")]),
 ("The other money story is fiscal", [("PTI_RUPEE","PTI's report of the direct tax data")]),
 ("The flows complete the picture", [("CNBC_FLOWS","CNBC-TV18")]),
 ("Friday's American session was led by hardware again", [("CNBC_US","CNBC's close report")]),
 ("Micron fell more than 6 per cent", [("CNBC_US","CNBC")]),
 ("Two structural items landed after or around the close", [("CNBC_US","CNBC")]),
 ("The board was scored on Friday's session", [("BHAV18","BSE's official bhavcopy for 18 December")]),
 ("ONGC closed at 217.30 rupees", [("BHAV18","the same bhavcopy")]),
 ("The screen ran on Friday's prints", [("BHAV18","BSE's bhavcopy for 18 December")]),
]

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

MOVERS = ("Krsnaa Diagnostics+15.11%Protean eGov+10.22%Jaro Institute+9.48%"
          "Parag Milk Foods+9.32%Urban Company+7.87%Black Box+7.50%"
          "Waaree Energies-8.36%Premier Energies-7.24%Usha Martin-4.84%JK Tyre-4.07%")

SB_TEXT = ("Open lines, BSE official closes, Friday 18 December: <b>Kotak Mahindra Bank</b> 521.10 (+0.41%) - trigger holds, thirty-eighth session above 437.55; the close is 19.09% above it (day's low 517.10, 18.18% above); stop far away at 420. "
 "<b>ONGC</b> 217.30 (+0.95%) - a fourth consecutive close below the 218.50 coil floor, 0.55% beneath it, though the day's high of 218.60 traded above the floor; the 228 breakout line is 4.93% away. "
 "<b>JSW Steel</b> 1,325.00 (+1.11%) - the 1,370 target 3.40% away, the 1,158.95 floor 12.52% below the close. "
 "<b>Hindalco</b> 925.45 (+1.31%) - 1.47% above the top of the 911-912 zone after a 920.25 low that stayed above it, still with no published stop. "
 "Ledger and shelved lines: HCLTech 1,445.95 (+0.76%), Infosys 1,098.00 (+0.02%), Voltas 1,201.20 (-0.97%), Tech Mahindra 960.00 (+2.86%). Nothing resolved and nothing re-scored.")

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
  {"n": "1", "title": "Tue 22 Dec", "detail": "SEBI's board meets, with foreign investor rules on the agenda, and the Nifty contract for the week expires (" + L(SRC["BL_PSU"], "BusinessLine's session report") + ")."},
  {"n": "2", "title": "Fri 25 Dec", "detail": "The market is closed for Christmas, so the week has four trading sessions."},
])

NOTES = bullets([
 "Sources read for this edition: The Hindu BusinessLine's session blog and its close report for Friday's closes, the sector split, the PSU bank report and the week's numbers; Business Standard's close report for the level corroboration and the broader market; CNBC-TV18 for the provisional flows, the rupee's intraday low and the Bank of Japan's decision; PTI's report carried by ThePrint for the rupee's close, the direct tax numbers and the week's currency arithmetic; CNBC's live file and the Associated Press for the American session and Asia; the Dow Jones settle report carried by Morningstar and Xinhua's settle report for the oil closes; BSE's official bhavcopy for 18 December for every individual stock print; and for the long read, Cipla's September-quarter release and investor presentation, its annual report for the year ended 31 March 2026, its own history and 90-years pages, Medecins Sans Frontieres' release of 7 February 2001, and Moneycontrol's report of the quarter for the year-on-year framing.",
 "Every index figure in this edition is the exchange's own: the NSE's index file for the 18 December session, stamped 15:40, gives the Nifty 50 at 25,728.55, the sector indices with their levels and the breadth count of 5,478 advances against 4,071 declines and 36 unchanged, and the BSE's Sensex page gives 83,654.40. The two newspapers agree with both closes, which is corroboration rather than the source. Where the papers' prose and the exchange's numbers differed, the exchange won: BusinessLine described financial services excluding banks as gaining more than 1 per cent, and the exchange has Nifty Financial Services up 0.54 per cent while Nifty Private Bank fell 0.46 per cent, so the edition prints the two indices separately.",
 "Oil is printed as the settles and the week's arithmetic, and nothing more: the reason for the week's 6.19 per cent gain in Brent is attributed in headlines to West Asia, and no owning source for that was read. Gold is absent because no owning source for Friday's close was read, which is a decision rather than a gap.",
 "The screen behind the setup board ran on Friday's bhavcopy across 85 sessions and returned 29 names that pass its tests. None carried a setup with a defined entry zone, a published stop and a published target, so no line was added and no list of those names is printed: a screen is triage, not a recommendation.",
 "Two rows in this edition are handled carefully for a reason. Oyo's parent is printed at its listing price from BusinessLine, with the bhavcopy's mismatched new-listing ticker named so a reader who checks the file is not misled. And Choice International's 48.78 per cent fall is left out of the movers entirely, because a move of that size is a corporate action rather than a session.",
 "This paper reports and explains; it does not predict. No target for the index, no view on whether the American rebound continues or on what the Bank of Japan's next move will be, and no expectation about Cipla's next quarter is printed anywhere in this edition.",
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
for line in open("paper75-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 75. Saturday 19 December 2026. This edition runs {:,} words. "
 "Indian equities closed a losing week with a gaining session: the Sensex settled 67.85 points or 0.08 per cent higher at 83,654.40 and the Nifty 50 68.30 points or 0.27 per cent higher at 25,728.55, after recovering nearly 260 points from the low, with Nifty PSU Bank up 3.13 per cent on reports that the government is considering raising the foreign investment limit in state-owned lenders to 49 per cent, Nifty Pharma up 1.48 per cent and Nifty IT up 1.35 per cent while Nifty Private Bank fell 0.46 per cent and Nifty Realty 1.83 per cent for a fourth session, with 5,478 stocks advancing on the exchange against 4,071 declining; "
 "foreign investors bought a net Rs 4,126.17 crore for a fifth consecutive session and domestic institutions sold Rs 150.79 crore, and the rupee fell 11 paise to 92.38 to the dollar, a third straight decline; "
 "the Bank of Japan raised its policy rate 25 basis points to 1.5 per cent, a 31-year high; "
 "in the United States the S&P 500 rose 1.46 per cent to 7,301.33, the Nasdaq Composite 1.92 per cent to 24,888.18 and the Dow 600.84 points or 1.23 per cent to 49,574.63, a third straight session that left the S&P 500 5.9 per cent higher over three days; "
 "Brent settled at 90.02 dollars, up 0.40 per cent on the day and 6.19 per cent on the week; "
 "and for the week the Nifty lost 0.75 per cent while pharma and healthcare gained nearly 5 per cent each. "
 "The long read: Cipla.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The story this morning is the difference between a day and a week: Friday's session was a recovery led by public sector banks, and the week was a loss in which pharma gained nearly 5 per cent and banks lost more than 4. "
 "The long read: Cipla - ninety years from a bungalow in Mumbai to 28,163 crore rupees of revenue, an inhaler started in 1972 and approved in America in 2026, a dollar-a-day offer in 2001, and two years in which the profit line went the other way from the revenue line.")

out = {"day": 75,
       "meta": {"date": "Saturday 19 December 2026", "short": "Sat 19 Dec", "longread": "75"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-75.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
