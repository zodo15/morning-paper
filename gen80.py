import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE80": "https://www.thehindubusinessline.com/markets/equities-rebound-on-easing-crude-prices-snapping-two-session-losing-streak/article71849309.ece",
 "CNBC_FLOWS80": "https://www.cnbctv18.com/market/fiis-turn-marginal-buyers-at-rs-14-crore-as-diis-add-rs-161-crore-20059764.htm",
 "FE_FLOWS80": "https://www.financialexpress.com/market/muted-dalal-street-flows-fiis-net-buy-rs-14-crore-diis-pump-in-rs-160-crore-on-december-23-4417921/",
 "PTI_RUPEE80": "https://www.ptinews.com/detail/business/Rupee-ends-1-paisa-lower-at-92-83-against-US-dollar/4387004",
 "XINHUA_OIL80": "https://english.news.cn/20261224/3de92415c1114dfea629fc0a35b0b4a1/c.html",
 "REUTERS_OIL80": "https://www.investing.com/news/commodities-news/oil-prices-fall-slightly-after-trump-says-no-iran-attack-plan-5101838",
 "CNBC_US80": "https://www.cnbc.com/2026/12/22/stock-market-today-live-updates.html",
 "AP_US80": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-e391baec6e3ee0bff2bbeaaaa1f896dd",
 "OPENAI_SC": "https://openai.com/index/openai-safety-cases-update/",
 "NASDAQ_HOL": "https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79",
 "BHAV22": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261222_F_0000.CSV",
 "BHAV23": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261223_F_0000.CSV",
}
SUFFIX = [
 ("Oil is the lead", [("XINHUA_OIL80","Xinhua's settle report"),("REUTERS_OIL80","Reuters on the reason")]),
 ("The Indian market read that as permission", [("BL_CLOSE80","BusinessLine's closing report")]),
 ("Two readings of that move", [("BL_CLOSE80","the same report")]),
 ("The counterweight was information technology", [("BL_CLOSE80","the same report")]),
 ("The flows were almost nothing", [("CNBC_FLOWS80","CNBC-TV18's provisional data")]),
 ("The rupee closed at 92.83, one paisa lower", [("PTI_RUPEE80","PTI's report")]),
 ("In the United States the news was in a document", [("CNBC_US80","CNBC's close report"),("AP_US80","the Associated Press")]),
 ("Wednesday was a rebound in the index", [("BL_CLOSE80","BusinessLine's closing report")]),
 ("The flows repeated the pattern of the week", [("CNBC_FLOWS80","CNBC-TV18's provisional data"),("FE_FLOWS80","the Financial Express")]),
 ("The rupee closed at 92.83 to the dollar, one paisa weaker", [("PTI_RUPEE80","PTI's report")]),
 ("The extremes were in the mid caps", [("BHAV23","BSE's bhavcopy for 23 December"),("BHAV22","the file for 22 December")]),
 ("The chart is computed from BSE", [("BHAV22","the two bhavcopies")]),
 ("In the United States the exchanges close early today", [("NASDAQ_HOL","Nasdaq's holiday alert")]),
 ("Crude did the week's work", [("XINHUA_OIL80","Xinhua's settle report")]),
 ("Three things pushed in the same direction", [("REUTERS_OIL80","Reuters")]),
 ("The supply side is not quiet", [("REUTERS_OIL80","the same report")]),
 ("The rupee is the transmission belt", [("PTI_RUPEE80","PTI's report")]),
 ("The American data added a note", [("CNBC_US80","CNBC's close report")]),
 ("OpenAI published an account", [("OPENAI_SC","OpenAI's own update of 22 December")]),
 ("Kotak Mahindra Bank closed at 509.60", [("BHAV23","BSE's bhavcopy for 23 December")]),
 ("ONGC closed at 217.25", [("BHAV23","the same file")]),
 ("JSW Steel closed at 1,308.10", [("BHAV23","the same file")]),
 ("Hindalco closed at 919.10", [("BHAV23","the same file")]),
 ("Thursday 24 December, today", [("NASDAQ_HOL","Nasdaq's holiday alert")]),
]
def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}
def chart(svg): return {"t": "chart", "svg": svg}

MOVERS = ("Jamna Auto+20.00%Olectra Greentech+14.90%CGCL+13.43%Manappuram Finance+6.90%"
          "Shakti Pumps+6.66%Bank of Maharashtra+6.39%IREDA+6.38%SJVN+6.03%"
          "JSW Holdings-8.27%Shipping Corp of India-6.18%Blue Star-3.88%BBOX-3.15%"
          "Adani Energy-3.05%Crompton Greaves-3.02%Tech Mahindra-2.80%")

SB_TEXT = ("<p>Official BSE closes, Wednesday 23 December: <b>Kotak Mahindra Bank</b> 509.60 (-0.95% on the session) - trigger holds, a forty-first session above 437.55; the close is 16.47% above it; the 420 stop is 17.58% below. "
 "<b>ONGC</b> 217.25 (+0.58%) - a seventh consecutive close below the 218.50 coil floor, 0.57% beneath it, with the session high of 217.35 short of the floor; the 228 breakout line is 4.95% away. "
 "<b>JSW Steel</b> 1,308.10 (-0.43%) - the 1,370 target is 4.73% away, the 1,158.95 floor 11.40% below the close; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 919.10 (-0.49%) - traded to 909.00, below the 911-912 zone, and closed 0.78% above the top of it; still no published stop.</p>")

BOARD = {
 "caption": "Open lines, BSE official closes, session to Wednesday 23 December",
 "options": [{"number":1,"name":"Kotak Mahindra Bank"},{"number":2,"name":"ONGC"},{"number":3,"name":"JSW Steel"},{"number":4,"name":"Hindalco"}],
 "rows": [
  {"label":"Status","best":0,"values":["Watchlist - trigger held","Watchlist - coil broken on a seventh close","Watchlist - target in reach","Watchlist - zone tested and reclaimed, no stop"]},
  {"label":"Entry / trigger","values":[
    "Rs 437.55 is the price that would activate the line - held for a forty-first session without triggering; close Rs 509.60 (-0.95% on the day) sits 16.47% above it",
    "Breakout above 228 with crude holding - close Rs 217.25 (+0.58% on the day), a seventh close below the 218.50 coil floor, 0.57% beneath it",
    "Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,308.10 (-0.43% on the day), the 1,370 target untouched and 4.73% away",
    "No verified entry zone yet - close Rs 919.10 (-0.49% on the day), 0.78% above the 911-912 zone after trading below it"]},
  {"label":"Stop / invalidation","values":["Below Rs 420 shelves it","Coil floor Rs 218.50, broken on the close","Under 1,158.95 breaks the floor","n/a (not a setup)"]},
  {"label":"Target / objective","values":["Structured-setup candidate","Coil top Rs 238.75","5 November swing high near Rs 1,370","n/a"]},
  {"label":"R:R at worst fill","values":["n/a (not a setup)","below the screen","2.33 to 1 at the worst fill","n/a"]},
  {"label":"Reference price","values":["Rs 509.60 (Wednesday close)","Rs 217.25 (Wednesday close)","Rs 1,308.10 (Wednesday close)","Rs 919.10 (Wednesday close)"]},
 ],
 "range": {"label":"JSW Steel in rupees: floor to target, marker at Wednesday's close, 4.73 per cent to the target",
           "row":{"label":"JSW Steel","low":1158.95,"now":1308.10,"high":1370.0,"highlight":True},
           "range":[1158.95,1370.0],"scaleLabels":["1,158.95","1,370"]},
}
def jsw_svg():
    lo, hi, now = 1158.95, 1370.0, 1308.10
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (hi - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Wednesday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Wed close 1,308.10</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle" fill="#64748b">%.2f%% to the target</text></svg>') % (
      x0, x1, x(now), x0, x1, x(now), (x0+x1)/2, pct)

def apply_suffixes(groups):
    for grp in groups:
        for b in grp["blocks"]:
            if b["t"] != "p": continue
            h = b["html"]
            for marker, pairs in SUFFIX:
                if h.startswith(marker) or marker in h[:140]:
                    sfx = " (" + "; ".join(L(SRC[k], l) for k, l in pairs) + ")."
                    b["html"] = (h[:-1] + sfx) if h.endswith(".") else (h + sfx)
                    break

groups = []; cur = None
for line in open("paper80-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); continue
    if cur is None: continue
    cur["blocks"].append(para(line))
apply_suffixes(groups)
for grp in groups:
    if grp["heading"].startswith("Top movers"): grp["blocks"].append(chart(MOVERS))
    if grp["heading"] == "Setup board":
        grp["blocks"].append(chart(SB_TEXT)); grp["blocks"].append(chart(jsw_svg()))

txt = []
for grp in groups:
    for b in grp["blocks"]:
        for k in ("html","svg"):
            if k in b: txt.append(re.sub(r"<[^>]+>"," ",b[k]))
words = len(" ".join(txt).split())
fact = ("Edition 80. Thursday 24 December 2026. This edition runs {:,} words. "
 "Wednesday snapped a two-session fall: the Sensex at 82,965.33, up 0.16 per cent, and the Nifty 50 at 25,526.00, up 0.24 per cent, with realty, autos and state-owned banks leading and information technology down 1.28 per cent. "
 "Brent settled at 90.65 dollars, down 3.46 per cent, after President Trump said there was no immediate plan for military action against Iran; the rupee closed at 92.83, one paisa weaker, a sixth straight decline. "
 "Foreign investors bought 14 crore rupees net and domestic institutions 161 crore. "
 "In the United States the Dow closed above 50,000 at 50,106.46 after Washington and Beijing extended their trade truce to 10 July. "
 "The long read: Eternal.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "Oil did the week's work before the Indian open, and the market read it as permission to buy what it had sold on Monday and Tuesday. "
 "The long read: Eternal, the company that used to be called Zomato - a food delivery business growing 21.5 per cent, a quick commerce business growing 79.3 per cent and now profitable, and a management argument that a ten-minute delivery window is the one thing artificial intelligence cannot take away.")
out = {"day": 80,
       "meta": {"date": "Thursday 24 December 2026", "short": "Thu 24 Dec", "longread": "80"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-80.json","w"), indent=1, ensure_ascii=False)
json.dump(BOARD, open("editions-src/board-80.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
