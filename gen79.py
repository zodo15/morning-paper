import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_SEBI": "https://www.thehindubusinessline.com/markets/sebi-scraps-additional-fpi-disclosures-overhauls-sme-ipo-norms/article71846017.ece",
 "HINDU_SEBI": "https://www.thehindu.com/business/markets/sebi-board-removes-additional-disclosure-framework-for-fpis-eases-sme-ipo-playbook/article71846088.ece",
 "BS_SEBI": "https://www.business-standard.com/markets/news/sebi-scraps-additional-fpi-disclosures-shifts-compliance-onus-to-promoters-126122201260_1.html",
 "PTI_SEBI": "https://www.ptinews.com/story/business/sebi-board-clears-easier-fpi-disclosure-rules;-cuts-sme-ipo-application-size-to-rs-1-lakh=/4383651",
 "BL_CLOSE79": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-22nd-december-2026/article71842764.ece",
 "CNBC_FLOWS79": "https://www.cnbctv18.com/market/fiis-sell-rs2534-crore-worth-of-equities-diis-buy-rs3331-crore-as-sensex-nifty-extends-losses-20059062.htm",
 "FE_FLOWS79": "https://www.financialexpress.com/market/fiis-sell-rs-2534-crore-on-december-22-diis-infuse-rs-3331-crore-4417078/",
 "MS_OIL79": "https://www.morningstar.com/news/dow-jones/202612224803/front-month-ice-brent-crude-rose-363-to-settle-at-9390-data-talk",
 "CNBC_US79": "https://www.cnbc.com/2026/12/21/stock-market-today-live-updates.html",
 "AP_US79": "https://apnews.com/article/stock-markets-ai-earnings-oil-chips-c6868dc9f41bfd4c81ebe09fdf5faa8b",
 "ANTHROPIC_MODELS": "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6",
 "ANTHROPIC_SAFE": "https://www.anthropic.com/news/expanding-safeguards-ai-research",
 "ANTHROPIC_PILOT": "https://www.anthropic.com/news/piloting-a-speed-limit",
 "MITNC": "https://github.com/the-shop/mitnc",
 "BHAV21": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261221_F_0000.CSV",
 "BHAV22": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261222_F_0000.CSV",
}

SUFFIX = [
 ("Start with what the regulator actually did", [("BL_SEBI","BusinessLine"),("HINDU_SEBI","The Hindu"),("BS_SEBI","Business Standard"),("PTI_SEBI","PTI")]),
 ("Oil is the second story", [("MS_OIL79","the Dow Jones settle report"),("BL_CLOSE79","BusinessLine's closing file")]),
 ("The market's own day was a second consecutive fall", [("BL_CLOSE79","BusinessLine's closing file")]),
 ("In the United States the cause was specific", [("CNBC_US79","CNBC's close report"),("AP_US79","the Associated Press")]),
 ("A second down day, with the damage narrower", [("BL_CLOSE79","BusinessLine's closing file")]),
 ("The flows repeated Monday's pattern", [("CNBC_FLOWS79","CNBC-TV18's provisional data"),("FE_FLOWS79","the Financial Express")]),
 ("The rupee closed at 92.57", [("BL_CLOSE79","BusinessLine's closing file")]),
 ("The SME market got its rule change", [("HINDU_SEBI","The Hindu"),("PTI_SEBI","PTI")]),
 ("The session's extremes were in the small", [("BHAV22","BSE's bhavcopy for 22 December"),("BHAV21","the file for 21 December")]),
 ("The chart is computed from BSE", [("BHAV21","the two bhavcopies")]),
 ("Oil is the week's number now", [("MS_OIL79","the Dow Jones settle report")]),
 ("The rupee is the transmission belt", [("BL_CLOSE79","BusinessLine's closing file")]),
 ("The American side is worth watching", [("CNBC_US79","CNBC's close report")]),
 ("Anthropic released Claude Opus 5.6", [("ANTHROPIC_MODELS","Anthropic's own release")]),
 ("The same week, the same company restricted", [("ANTHROPIC_SAFE","Anthropic's note of 18 December"),("ANTHROPIC_PILOT","its note on the pilot")]),
 ("Those two facts belong in one paragraph", [("MITNC","the MITNC-1.0 repository")]),
 ("SEBI withdrew the additional disclosure requirements", [("BS_SEBI","Business Standard"),("PTI_SEBI","PTI")]),
 ("Kotak Mahindra Bank closed at 514.50", [("BHAV22","BSE's bhavcopy for 22 December")]),
 ("ONGC closed at 216.00", [("BHAV22","the same file")]),
 ("JSW Steel closed at 1,313.75", [("BHAV22","the same file")]),
 ("Hindalco closed at 923.60", [("BHAV22","the same file")]),
 ("Wednesday 23 and Thursday 24 December", [("BL_CLOSE79","BusinessLine's closing file")]),
]

def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}

def chart(svg): return {"t": "chart", "svg": svg}

MOVERS = ("SJVN+19.99%JSW Holdings+16.61%Shipping Corp of India+12.91%Laurus Labs+6.28%"
          "Redington+4.68%LTTS+4.18%PTC Industries+3.50%"
          "TFCILTD-7.13%Cupid-6.63%South Indian Bank-6.15%BLS International-6.05%"
          "Vikram Solar-5.66%Balu Forge-5.26%Welspun Living-5.21%")

SB_TEXT = ("<p>Official BSE closes, Tuesday 22 December: <b>Kotak Mahindra Bank</b> 514.50 (-1.47% on the session) - trigger holds, a fortieth session above 437.55; the close is 17.59% above it; the 420 stop is 22.50% below. "
 "<b>ONGC</b> 216.00 (-0.55%) - a sixth consecutive close below the 218.50 coil floor, 1.14% beneath it; the 228 breakout line is 5.56% away. "
 "<b>JSW Steel</b> 1,313.75 (+0.34%) - the 1,370 target is 4.28% away, the 1,158.95 floor 13.36% below the close; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 923.60 (unchanged) - 1.27% above the top of the 911-912 zone, still with no published stop.</p>")

BOARD = {
 "caption": "Open lines, BSE official closes, session to Tuesday 22 December",
 "options": [
   {"number": 1, "name": "Kotak Mahindra Bank"},
   {"number": 2, "name": "ONGC"},
   {"number": 3, "name": "JSW Steel"},
   {"number": 4, "name": "Hindalco"},
 ],
 "rows": [
  {"label": "Status", "best": 0, "values": ["Watchlist - trigger held", "Watchlist - coil broken on a sixth close", "Watchlist - target in reach", "Watchlist - above the zone, no stop"]},
  {"label": "Entry / trigger", "values": [
     "Rs 437.55 is the price that would activate the line - held for a fortieth session without triggering; close Rs 514.50 (-1.47% on the day) sits 17.59% above it",
     "Breakout above 228 with crude holding - close Rs 216.00 (-0.55% on the day), a sixth close below the 218.50 coil floor, 1.14% beneath it",
     "Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,313.75 (+0.34% on the day), the 1,370 target untouched and 4.28% away",
     "No verified entry zone yet - close Rs 923.60 (unchanged), 1.27% above the 911-912 zone"]},
  {"label": "Stop / invalidation", "values": ["Below Rs 420 shelves it", "Coil floor Rs 218.50, broken on the close", "Under 1,158.95 breaks the floor", "n/a (not a setup)"]},
  {"label": "Target / objective", "values": ["Structured-setup candidate", "Coil top Rs 238.75", "5 November swing high near Rs 1,370", "n/a"]},
  {"label": "R:R at worst fill", "values": ["n/a (not a setup)", "below the screen", "2.33 to 1 at the worst fill", "n/a"]},
  {"label": "Reference price", "values": ["Rs 514.50 (Tuesday close)", "Rs 216.00 (Tuesday close)", "Rs 1,313.75 (Tuesday close)", "Rs 923.60 (Tuesday close)"]},
 ],
 "range": {"label": "JSW Steel in rupees: floor to target, marker at Tuesday's close, 4.28 per cent to the target",
           "row": {"label": "JSW Steel", "low": 1158.95, "now": 1313.75, "high": 1370.0, "highlight": True},
           "range": [1158.95, 1370.0], "scaleLabels": ["1,158.95", "1,370"]},
}

def jsw_svg():
    lo, hi, now = 1158.95, 1370.0, 1313.75
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (hi - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Tuesday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Tue close 1,313.75</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle" fill="#64748b">%.2f%% to the target</text></svg>') % (
      x0, x1, x(now), x0, x1, x(now), (x0+x1)/2, pct)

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
for line in open("paper79-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur); continue
    if cur is None: continue
    cur["blocks"].append(para(line))

apply_suffixes(groups)

for grp in groups:
    if grp["heading"].startswith("Top movers"):
        grp["blocks"].append(chart(MOVERS))
    if grp["heading"] == "Setup board":
        grp["blocks"].append(chart(SB_TEXT))
        grp["blocks"].append(chart(jsw_svg()))

txt = []
for grp in groups:
    for b in grp["blocks"]:
        for k in ("html", "svg"):
            if k in b: txt.append(re.sub(r"<[^>]+>", " ", b[k]))
words = len(" ".join(txt).split())

fact = ("Edition 79. Wednesday 23 December 2026. This edition runs {:,} words. "
 "Tuesday's session fell for a second day: the Sensex at 82,831.56, down 0.54 per cent, and the Nifty 50 at 25,465.20, down 0.38 per cent, with Nifty Media the worst sector at 2.40 per cent lower and information technology, pharma, state-owned banks and oil and gas higher. "
 "SEBI's board met on Tuesday and withdrew the additional disclosure framework for foreign portfolio investors, halved the minimum application for an SME initial public offering to one lakh rupees and capped the tenure of market-infrastructure chiefs at twelve years. "
 "Brent settled at 93.90 dollars, up 3.63 per cent, after attacks on tankers in Iraqi and UAE waters; the rupee closed at 92.57; foreign investors sold 2,534.31 crore rupees net and domestic institutions bought 3,331.44 crore. "
 "The long read: the Shipping Corporation of India.").format(words)

intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The regulator decided on Tuesday, and the decision was the one it had been circling for a week: the additional disclosure framework on foreign portfolio investors is withdrawn and the compliance burden moves to Indian promoters. "
 "The market fell for a second day and the internals were better than the index, while crude did the week's real damage at 93.90 dollars. "
 "The long read: the Shipping Corporation of India - a national carrier created in 1961, put up for sale by a Cabinet decision in 2019, taken off the block this year in the name of national shipping capacity, and up 12.91 per cent on Tuesday.")

out = {"day": 79,
       "meta": {"date": "Wednesday 23 December 2026", "short": "Wed 23 Dec", "longread": "79"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-79.json", "w"), indent=1, ensure_ascii=False)
json.dump(BOARD, open("editions-src/board-79.json", "w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups:
    print("  ", g["heading"], [b["t"] for b in g["blocks"]])
