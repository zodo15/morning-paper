import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE78": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-21st-december-2026/article71839937.ece",
 "IT_TODAY": "https://www.indiatoday.in/business/market/story/stock-market-closing-sensex-ends-nearly-500-points-lower-nifty-below-25600-psu-bank-stocks-tumble-3065892-2026-12-21",
 "MC_CLOSE": "https://www.moneycontrol.com/news/business/markets/sensex-falls-350-pts-nifty-near-25-600-rising-crude-prices-among-key-reasons-behind-market-decline-14108165.html",
 "CNBC_FLOWS": "https://www.cnbctv18.com/market/fiis-turn-net-sellers-at-rs-9430-crore-diis-buy-rs-7655-crore-as-sensex-nifty-end-at-one-month-low-20058351.htm",
 "HINDU_RUPEE": "https://www.thehindu.com/business/markets/rupee-falls-4-paise-to-close-at-9242-against-us-dollar/article71840989.ece",
 "MS_OIL": "https://www.morningstar.com/news/dow-jones/202612215520/front-month-ice-brent-crude-rose-066-to-settle-at-9061-data-talk",
 "CNBC_US": "https://www.cnbc.com/2026/12/20/stock-market-today-live-updates.html",
 "BOM_ET": "https://economictimes.indiatimes.com/industry/banking/finance/banking/bank-of-maharashtra-reports-cybersecurity-incident-says-no-material-operational-impact-is-expected/articleshow/136872741.cms",
 "BOM_BL": "https://www.thehindubusinessline.com/money-and-banking/bank-of-maharastrareports-cyber-security-incident/article71835427.ece",
 "BOM_IE": "https://indianexpress.com/article/explained/bcci-targeted-inside-bank-of-maharashtra-cyberattack-11013560/",
 "BOM_ET2": "https://economictimes.indiatimes.com/industry/banking/finance/banking/bank-of-maharashtra-restores-rs-90-crore-siphoned-off-in-cyber-fraud-state-govt-and-bcci-suffer-no-loss/articleshow/136897704.cms",
 "BL_SEBI": "https://www.thehindubusinessline.com/markets/sebi-board-may-scrap-additional-fpi-disclosures-halve-sme-ipo-entry-size/article71838348.ece",
 "MINT_PARL": "https://www.livemint.com/economy/parliament-winter-session-sensex-rejig-ipo-rush-11797707970772.html",
 "OPENAI_CYBER": "https://openai.com/index/introducing-gpt-6-2-cyber",
 "AZURE": "https://azure.microsoft.com/en-us/blog/gpt-ada-joins-6-3-astra-in-microsoft-foundry-frontier-intelligence-for-the-worlds-hardest-problems-from-the-cloud-customers-trust/",
 "ANTHROPIC56": "https://www.cnbc.com/2026/12/21/anthropic-claude-opus-sonnet-5-6-models.html",
 "BHAV18": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261218_F_0000.CSV",
 "BHAV21": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261221_F_0000.CSV",
 "MINT_HOLIDAY": "https://www.livemint.com/market/stock-market-news/stock-market-holiday-next-week-nifty-sensex-to-remain-closed-on-christmas-day-dec-25-check-mcx-holiday-schedule-11797686760609.html",
}

SUFFIX = [
 ("Start with what the PSU bank fall was", [("BOM_ET","the bank's exchange disclosure of 19 December"),("BOM_IE","The Indian Express on the accounts and the amount"),("BOM_ET2","The Economic Times on the restoration")]),
 ("The other drag was crude", [("MS_OIL","the Dow Jones settle report"),("MC_CLOSE","Moneycontrol on the reported cause")]),
 ("The flows explain why the fall", [("CNBC_FLOWS","CNBC-TV18's provisional data")]),
 ("Today belongs to the regulator", [("BL_SEBI","BusinessLine")]),
 ("Two mechanical items fill out the calendar", [("MINT_PARL","Mint on the week's calendar")]),
 ("In the United States, the S&P 500's fourth straight gain", [("CNBC_US","CNBC's close report")]),
 ("The sector table was almost entirely red", [("IT_TODAY","India Today's closing report")]),
 ("The broader market was weaker", [("IT_TODAY","India Today")]),
 ("The flows: foreign investors sold", [("CNBC_FLOWS","CNBC-TV18's provisional data")]),
 ("The primary market's own rulebook", [("BL_SEBI","BusinessLine")]),
 ("The rupee closed at 92.42", [("HINDU_RUPEE","The Hindu")]),
 ("Oil is the number that matters this week", [("MS_OIL","the Dow Jones settle report"),("MC_CLOSE","Moneycontrol on the reported cause")]),
 ("The American side is the unusual part", [("CNBC_US","CNBC's close report"),("MC_CLOSE","Moneycontrol on the Treasury yield and the dollar index")]),
 ("Two model releases on Monday", [("OPENAI_CYBER","OpenAI's own release"),("ANTHROPIC56","CNBC's report of Anthropic's release")]),
 ("OpenAI also opened a programme called Voyager", [("AZURE","Microsoft's own post")]),
 ("Kotak Mahindra Bank closed at 522.20", [("BHAV21","BSE's bhavcopy for 21 December")]),
 ("ONGC closed at 217.20", [("BHAV21","the same file")]),
 ("JSW Steel closed at 1,309.25", [("BHAV21","the same file")]),
 ("Hindalco closed at 923.60", [("BHAV21","the same file")]),
]

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}

MOVERS = ("JSW Holdings+19.90%BEL Rise+15.55%Affle India+9.26%Paras Defence+8.51%"
          "Engineers India+7.51%Nazara Technologies+6.35%Tejas Networks+5.73%"
          "IIFL-12.30%Vikram Solar-7.84%CGCL-7.72%City Union Bank-7.56%"
          "Bank of Maharashtra-6.47%")

SB_TEXT = ("Official BSE closes, Monday 21 December: <b>Kotak Mahindra Bank</b> 522.20 (+0.21% on the session) - trigger holds, thirty-ninth session above 437.55; the close is 19.35% above it; the 420 stop is 24.33% below. "
 "<b>ONGC</b> 217.20 (-0.05%) - a fifth consecutive close below the 218.50 coil floor, 0.59% beneath it, and the session high of 217.90 did not reach it; the 228 breakout line is 4.97% away. "
 "<b>JSW Steel</b> 1,309.25 (-1.19%) - the 1,370 target is 4.64% away, the 1,158.95 floor 12.97% below the close; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 923.60 (-0.20%) - 1.27% above the top of the 911-912 zone, still with no published stop. "
 "Ledger and shelved lines: HCLTech 1,445.95, Infosys 1,098.00, Voltas 1,201.20, Tech Mahindra 960.00. Nothing resolved on Monday.")

def jsw_svg():
    lo, hi, now, tgt = 1158.95, 1370.0, 1309.25, 1370.0
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (tgt - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Friday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Mon close 1,309.25</text>'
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
  {"n": "1", "title": "Tue 22 Dec", "detail": "SEBI's board meets, with the foreign portfolio investor disclosure framework, the SME listing rules, oversight of issue proceeds and governance norms for market infrastructure institutions on the agenda; nothing was decided when this edition went to press (" + L(SRC["BL_SEBI"], "BusinessLine") + "). The Nifty's weekly contract expires today, and the United Kingdom publishes revised third-quarter GDP figures (" + L(SRC["MINT_PARL"], "Mint") + ")."},
  {"n": "2", "title": "Wed 23 and Thu 24 Dec", "detail": "The last two full sessions before the holiday. November's core sector output is due during the week and this paper has no confirmed release date for it."},
  {"n": "3", "title": "Fri 25 Dec", "detail": "The market is closed for Christmas (" + L(SRC["MINT_HOLIDAY"], "Mint") + ")."},
  {"n": "4", "title": "Mon 28 Dec", "detail": "The first session after the holiday, and the first clean read on whether Monday's PSU bank selling was one bank's incident or something broader."},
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
for line in open("paper78-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("Edition 78. Tuesday 22 December 2026. This edition runs {:,} words. "
 "Monday's session closed lower: the Sensex at 83,277.82, down 0.45 per cent, and the Nifty 50 at 25,562.55, down 0.65 per cent, both one-month lows, with the Nifty PSU Bank index down 4.30 per cent after Bank of Maharashtra disclosed a cybersecurity incident and foreign investors sold 9,429.67 crore rupees net against domestic buying of 7,654.64 crore. "
 "SEBI's board meets today on the additional disclosure framework for foreign portfolio investors and the SME listing rules, and nothing was decided when this edition went to press; the Nifty's weekly contract expires today. "
 "The rupee closed at 92.42 and Brent settled at 90.61 dollars. "
 "The long read: Sun Pharma.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "Monday traded and fell, with the damage in state-owned banks after one bank's cyber incident and the rest of the market holding. Today belongs to the regulator: SEBI's board decides on the disclosure framework for foreign portfolio investors and on the SME listing rules, and this edition goes to press before it does. "
 "The long read: Sun Pharma - a company that began in 1983, bought Ranbaxy for four billion dollars in 2014 and spent a decade making its factories legal, and is now paying nearly three times as much in cash for Organon.")

out = {"day": 78,
       "meta": {"date": "Tuesday 22 December 2026", "short": "Tue 22 Dec", "longread": "78"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-78.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
