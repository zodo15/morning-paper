import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "FOMC": "https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm",
 "BHAV30": "https://www.bseindia.com/download/Bhavcopy/Equity/BhavCopy_BSE_CM_0_0_0_20261230_F_0000.CSV",
 "NDTV": "https://www.ndtvprofit.com/markets/stock-market-today-sensex-nifty-50-gold-rate-today-silver-prices-bitcoin-crude-oil-prices-us-treasury-yields-30-december-2026-12528765",
 "FLOWS": "https://www.cnbctv18.com/market/fiis-turn-net-sellers-at-rs369-crore-on-december-30-diis-buy-rs2479-crore-20063038.htm",
 "REUT": "https://www.investing.com/news/commodities-news/oil-prices-dip-despite-fresh-houthi-strikes-on-saudi-energy-facilities-5107009",
 "SOLAR": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/57e3bcd7-c966-4856-bf8a-fbf52b7d2d58.pdf",
 "SOLAR_AR": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/83d2a209-44e0-4b21-8585-4905541a7832.pdf",
 "MC": "https://www.moneycontrol.com/news/business/markets/patanjali-foods-shares-crash-record-30-ahead-of-board-meeting-on-jan-4-here-s-what-investors-should-do-14113691.html",
 "CNBC": "https://www.cnbc.com/2026/12/29/stock-market-today-live-updates.html",
 "APTAB": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-452fc0f1432ad4cb4c2f33d1ca5b34a4",
 "SEBI_SHRI": "https://www.sebi.gov.in/sebi_data/commondocs/dec-2026/Shriram%20Food%20Industry%20Limited%20%20-%20AP_p.pdf",
 "REUT_NYT": "https://finance.yahoo.com/technology/ai/articles/spacex-covertly-used-anthropic-ai-165400431.html",
 "BSE_HOL": "https://www.bseindia.com/downloads/UploadDocs/Notices/20261222-8/20261222-8.html",
}
CITE = [
 ("FOMC","the Federal Reserve's minutes of the 9 December meeting, published 30 December"),
 ("FOMC","the same minutes"),
 ("BHAV30","BSE's equity bhavcopy for 30 December"),
 ("NDTV","NDTV Profit's market report of 30 December"),
 ("FLOWS","CNBC-TV18's provisional flow data for 30 December"),
 ("REUT","Reuters's settle report, datelined 30 December"),
 ("SOLAR","Solar Industries' filing of 29 December"),
 ("MC","Moneycontrol's report of 30 December"),
 ("NDTV","NDTV Profit's market report of 30 December"),
 ("CNBC","CNBC's market coverage, updated 30 December"),("APTAB","the Associated Press's index table for 30 December"),
 ("SEBI_SHRI","the abridged prospectus filed with the securities regulator"),
 ("BHAV30","BSE's equity bhavcopy for 30 December"),
 ("BHAV30","BSE's equity bhavcopy for 30 December"),
 ("BHAV30","BSE's equity bhavcopy for 30 December"),
 ("SOLAR","Solar Industries' filing of 29 December"),
 ("MC","Moneycontrol's report of 30 December"),
 ("REUT","Reuters's settle report"),("NDTV","NDTV Profit's market report"),
 ("FOMC","the Federal Reserve's minutes"),
 ("REUT","Reuters's settle report"),
 ("REUT_NYT","Reuters's report of 30 December"),
 ("REUT_NYT","the same Reuters report"),
 ("SOLAR","the company's filing of 29 December"),("SOLAR_AR","its annual report for 2025-26"),
 ("BHAV30","BSE's equity bhavcopy for 30 December"),
 ("BSE_HOL","BSE's 2027 trading holiday notice"),
 ("MC","Moneycontrol's report of 30 December"),
 ("FOMC","the Federal Reserve's published minutes"),
]
LABELS = {"the company's filing of 29 December": [("SOLAR","Solar Industries' filing of 29 December")],"the Federal Reserve's minutes of the 9 December meeting, published 30 December": [('FOMC', "the Federal Reserve's minutes of the 9 December meeting, published 30 December")], 'the same minutes': [('FOMC', 'the same minutes')], "BSE's equity bhavcopy for 30 December": [('BHAV30', "BSE's equity bhavcopy for 30 December")], "NDTV Profit's market report of 30 December": [('NDTV', "NDTV Profit's market report of 30 December")], "CNBC-TV18's provisional flow data for 30 December": [('FLOWS', "CNBC-TV18's provisional flow data for 30 December")], "Reuters's settle report, datelined 30 December": [('REUT', "Reuters's settle report, datelined 30 December")], "Solar Industries' filing of 29 December": [('SOLAR', "Solar Industries' filing of 29 December")], "Moneycontrol's report of 30 December; the board meeting date is the report's, and the paper has not read the company's own notice": [('MC', "Moneycontrol's report of 30 December")], "CNBC's market coverage, updated 30 December; the Associated Press's index table for 30 December": [('CNBC', "CNBC's market coverage, updated 30 December"), ('APTAB', "the Associated Press's index table for 30 December")], 'the abridged prospectus filed with the securities regulator': [('SEBI_SHRI', 'the abridged prospectus filed with the securities regulator')], 'the filing of 29 December': [('SOLAR', "Solar Industries' filing of 29 December")], "Moneycontrol's report of 30 December": [('MC', "Moneycontrol's report of 30 December")], "Reuters's settle report; NDTV Profit's market report": [('REUT', "Reuters's settle report"), ('NDTV', "NDTV Profit's market report")], "the Federal Reserve's minutes": [('FOMC', "the Federal Reserve's minutes")], "Reuters's settle report": [('REUT', "Reuters's settle report")], "the company's filing of 29 December and its annual report for 2025-26": [('SOLAR', "the company's filing of 29 December"), ('SOLAR_AR', 'its annual report for 2025-26')], "BSE's 2027 trading holiday notice": [('BSE_HOL', "BSE's 2027 trading holiday notice")], "the Federal Reserve's published minutes": [('FOMC', "the Federal Reserve's published minutes")], "Reuters's report of 30 December": [('REUT_NYT', "Reuters's report of 30 December")], 'the same Reuters report': [('REUT_NYT', 'the same Reuters report')]}
def linkify(groups):
    unmatched = []
    for grp in groups:
        for b in grp["blocks"]:
            if b["t"] != "p": continue
            def rep(m):
                lab = m.group(1)
                pairs = LABELS.get(lab)
                if not pairs:
                    unmatched.append(lab); return m.group(0)
                return " (" + "; ".join(L(SRC[k], l) for k, l in pairs) + ")."
            h = re.sub(r"\s*\( ([^()]{3,160}?) \)\.", rep, b["html"])
            b["html"] = re.sub(r"\s{2,}", " ", h)
    if unmatched:
        print("UNMATCHED CITATIONS:", unmatched)
SUFFIX = []
def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}
def chart(svg): return {"t": "chart", "svg": svg}
SB_TEXT = ("<p>Official BSE closes, Wednesday 30 December: <b>Kotak Mahindra Bank</b> 507.00 - a forty-fifth consecutive close above the 437.55 trigger, 15.87% above it, with the 420 stop 17.16% below. "
 "<b>ONGC</b> 217.00 - an eleventh consecutive close below the 218.50 coil floor, 0.69% beneath it; the 228 breakout line is 5.07% away. "
 "<b>JSW Steel</b> 1,294.50 - the 1,370 target is 5.83% away and the 1,158.95 floor 10.47% below; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 872.50 - 4.23% below the 911 floor of its zone; no published stop, so no exit rule.</p>")
BOARD = json.load(open("editions-src/board-87.json", encoding="utf-8"))
BOARD["range"] = {"label":"JSW Steel in rupees: floor to target, marker at Monday's close, 4.58 per cent to the target",
                  "row":{"label":"JSW Steel","low":1158.95,"now":1310.00,"high":1370.0,"highlight":True},
                  "range":[1158.95,1370.0],"scaleLabels":["1,158.95","1,370"]}
def jsw_svg():
    lo, hi, now = 1158.95, 1370.0, 1294.50
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (hi - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Monday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Wed close 1,294.50</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle" fill="#64748b">%.2f%% to the target</text></svg>') % (
      x0, x1, x(now), x0, x1, x(now), (x0+x1)/2, pct)
def apply_suffixes(groups):
    for grp in groups:
        for b in grp["blocks"]:
            if b["t"] != "p": continue
            h = b["html"]
            for marker, pairs in SUFFIX:
                if h.startswith(marker) or marker in h[:150]:
                    sfx = " (" + "; ".join(L(SRC[k], l) for k, l in pairs) + ")."
                    b["html"] = (h[:-1] + sfx) if h.endswith(".") else (h + sfx)
                    break
groups = []; cur = None
for line in open("paper87-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); continue
    if cur is None: continue
    cur["blocks"].append(para(line))
apply_suffixes(groups)
linkify(groups)
for grp in groups:
    if grp["heading"] == "Setup board":
        grp["blocks"].append(chart(SB_TEXT)); grp["blocks"].append(chart(jsw_svg()))
txt = []
for grp in groups:
    for b in grp["blocks"]:
        for k in ("html","svg"):
            if k in b: txt.append(re.sub(r"<[^>]+>"," ",b[k]))
words = len(" ".join(txt).split())
fact = ("Edition 87. Thursday 31 December 2026. This edition runs {:,} words. "
 "The Federal Reserve's December minutes say most participants thought progress on inflation had stalled and almost all expected further increases to be appropriate; Wall Street fell a third day and the Dow closed below 50,000 at 49,962.51. "
 "The Sensex fell 0.77 per cent to 81,546.42 and the Nifty 0.78 per cent to 25,078.65, with 3,542 BSE names down against 1,300 up. "
 "The rupee closed at 93.68, eleven paise weaker, on a day Brent settled 2.62 per cent lower at 87.03 dollars. "
 "Patanjali Foods fell 23.92 per cent ahead of a 4 January board meeting on revised buyback terms. "
 "Solar Industries filed for 3,400 crore rupees of defence export orders to be delivered over five years. "
 "The long read: Solar Industries.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The lead is the Federal Reserve's own account of its December meeting, quoted from the minutes rather than summarised, and the three-day fall in American equities that followed it. "
 "India sold off harder in percentage terms, and the rupee weakened on a day oil fell, which is the detail in this edition that does not fit the usual explanation. "
 "The long read: Solar Industries, an explosives maker that became an arms exporter, and the 3,400 crore rupee order it filed on 29 December.")
out = {"day": 87, "meta": {"date": "Thursday 31 December 2026", "short": "Thu 31 Dec", "longread": "87"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-87.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
