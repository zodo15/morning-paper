import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "MC_CLOSE81": "https://www.moneycontrol.com/news/business/stocks/taking-stock-no-santa-rally-on-d-st-sensex-plunges-786-pts-nifty-below-25-300-14110859.html",
 "CNBC_FLOWS81": "https://www.cnbctv18.com/market/fiis-sell-rs1855-crore-worth-of-equities-on-december-24-diis-buy-rs2211-crore-20060521.htm",
 "PTI_RUPEE81": "https://www.ptinews.com/story/business/rupee-falls-21-paise-to-close-at-93-00-against-us-dollar/4390964",
 "CNBC_US81": "https://www.cnbc.com/2026/12/23/stock-market-today-live-updates.html",
 "AP_US81": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-dcbd87ad2f33878336d558458af1d023",
 "XINHUA_OIL81": "https://english.news.cn/20261225/39d6d3c45d07483d8a887ca413649aa3/c.html",
 "METR": "https://metr.org/blog/2026-12-22-anthropic-control-assessment/",
 "BHAV23": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261223_F_0000.CSV",
 "BHAV24": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261224_F_0000.CSV",
}
SUFFIX = [
 ("Start with what happened on Thursday", [("MC_CLOSE81","Moneycontrol's report of the session")]),
 ("The reported reason was American rather than Indian", [("MC_CLOSE81","the same report")]),
 ("That reading fits the flows", [("CNBC_FLOWS81","CNBC-TV18's provisional data")]),
 ("The breadth was worse than the index", [("MC_CLOSE81","Moneycontrol"),("CNBC_FLOWS81","CNBC-TV18")]),
 ("Two individual moves are worth printing", [("MC_CLOSE81","Moneycontrol's report")]),
 ("Wall Street, which traded for half a day", [("CNBC_US81","CNBC's close report"),("AP_US81","the Associated Press")]),
 ("Thursday: the Sensex closed at 82,179.20", [("MC_CLOSE81","Moneycontrol's report")]),
 ("The sectors were uniformly red", [("MC_CLOSE81","the same report"),("CNBC_FLOWS81","CNBC-TV18")]),
 ("For the week, both benchmarks lost", [("MC_CLOSE81","the same report")]),
 ("The flows were provisional and large enough", [("CNBC_FLOWS81","CNBC-TV18's provisional data")]),
 ("The rupee closed at 93.00 to the dollar, 21 paise weaker", [("PTI_RUPEE81","PTI's report")]),
 ("There was no session today", [("BHAV24","BSE's bhavcopy for 24 December"),("BHAV23","the file for 23 December")]),
 ("Two moves are excluded from the chart", [("BHAV24","the same bhavcopy")]),
 ("Crude finished the week quietly", [("XINHUA_OIL81","Xinhua's settle report")]),
 ("The rupee is the number that did not get the memo", [("PTI_RUPEE81","PTI's report")]),
 ("That is the connection to watch into January", [("MC_CLOSE81","Moneycontrol"),("PTI_RUPEE81","PTI's traders")]),
 ("An independent assessment published on 22 December", [("METR","METR's assessment")]),
 ("Then they did exactly that", [("METR","the same report")]),
 ("The scale explains why", [("METR","the report's own figures")]),
 ("Three qualifiers belong in the same breath", [("METR","the report's stated advantages and conclusion")]),
 ("There is one concrete incident in it", [("METR","the report's account of the incident")]),
 ("Kotak Mahindra Bank closed at 510.20", [("BHAV24","BSE's bhavcopy for 24 December")]),
 ("ONGC closed at 217.00", [("BHAV24","the same file")]),
 ("JSW Steel closed at 1,307.15", [("BHAV24","the same file")]),
 ("Hindalco closed at 919.20", [("BHAV24","the same file")]),
]
def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}
def chart(svg): return {"t": "chart", "svg": svg}
MOVERS = ("Jubilant Ingrevia+15.28%Fine Organic+10.13%Gujarat Mineral Dev+7.59%Yes Bank+6.89%"
          "Paisalo Digital+6.76%Home First Finance+6.34%Astra Microwave+4.96%LIC Housing+4.81%Inox Wind+4.34%"
          "SJVN-8.14%Olectra Greentech-6.01%BBOX-5.74%Sagility-4.82%CGCL-4.75%Coforge-4.71%Cartrade Tech-4.63%")
SB_TEXT = ("<p>Official BSE closes, Thursday 24 December: <b>Kotak Mahindra Bank</b> 510.20 (+0.12% on the session) - trigger holds, a forty-second session above 437.55; the close is 16.60% above it; the 420 stop is 17.68% below. "
 "<b>ONGC</b> 217.00 (-0.12%) - an eighth consecutive close below the 218.50 coil floor, 0.69% beneath it, with the session high of 217.50 short of the floor; the 228 breakout line is 5.07% away. "
 "<b>JSW Steel</b> 1,307.15 (-0.07%) - the 1,370 target is 4.81% away after a session high of 1,326.35, and the 1,158.95 floor is 11.34% below the close; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 919.20 (+0.01%) - held above the 911-912 zone all session with a low of 914.20, closing 0.79% above the top of it; still no published stop.</p>")
BOARD = {
 "caption": "Open lines, BSE official closes, session to Thursday 24 December (no session since)",
 "options": [{"number":1,"name":"Kotak Mahindra Bank"},{"number":2,"name":"ONGC"},{"number":3,"name":"JSW Steel"},{"number":4,"name":"Hindalco"}],
 "rows": [
  {"label":"Status","best":0,"values":["Watchlist - trigger held","Watchlist - coil broken on an eighth close","Watchlist - target in reach","Watchlist - held above the zone, no stop"]},
  {"label":"Entry / trigger","values":[
    "Rs 437.55 is the price that would activate the line - held for a forty-second session without triggering; close Rs 510.20 (+0.12% on the day) sits 16.60% above it",
    "Breakout above 228 with crude holding - close Rs 217.00 (-0.12% on the day), an eighth close below the 218.50 coil floor, 0.69% beneath it",
    "Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,307.15 (-0.07% on the day), the 1,370 target untouched and 4.81% away",
    "No verified entry zone yet - close Rs 919.20 (+0.01% on the day), 0.79% above the 911-912 zone and above it all session"]},
  {"label":"Stop / invalidation","values":["Below Rs 420 shelves it","Coil floor Rs 218.50, broken on the close","Under 1,158.95 breaks the floor","n/a (not a setup)"]},
  {"label":"Target / objective","values":["Structured-setup candidate","Coil top Rs 238.75","5 November swing high near Rs 1,370","n/a"]},
  {"label":"R:R at worst fill","values":["n/a (not a setup)","below the screen","2.33 to 1 at the worst fill","n/a"]},
  {"label":"Reference price","values":["Rs 510.20 (Thursday close)","Rs 217.00 (Thursday close)","Rs 1,307.15 (Thursday close)","Rs 919.20 (Thursday close)"]},
 ],
 "range": {"label":"JSW Steel in rupees: floor to target, marker at Thursday's close, 4.81 per cent to the target",
           "row":{"label":"JSW Steel","low":1158.95,"now":1307.15,"high":1370.0,"highlight":True},
           "range":[1158.95,1370.0],"scaleLabels":["1,158.95","1,370"]},
}
def jsw_svg():
    lo, hi, now = 1158.95, 1370.0, 1307.15
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (hi - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Thursday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Thu close 1,307.15</text>'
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
for line in open("paper81-draft.md", encoding="utf-8").read().split("\n"):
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
fact = ("Edition 81. Friday 25 December 2026. This edition runs {:,} words. The market was closed today for Christmas and reopens on Monday 28 December; every Indian figure in this paper is Thursday 24 December's and is described as Thursday's. "
 "Thursday's session fell: the Sensex at 82,179.20, down 0.95 per cent, and the Nifty 50 at 25,280.40, down 0.96 per cent, with every sectoral index lower and both benchmarks down 1.7 per cent for the week. "
 "Foreign investors sold 1,855.15 crore rupees net and domestic institutions bought 2,211.20 crore; the rupee closed at 93.00. "
 "Wall Street finished its shortened week higher: the Dow at 50,539.15, up 0.86 per cent. Brent settled at 90.80 dollars. "
 "The long read: Coforge.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "Nothing traded today, so nothing in this paper is dated today. Thursday's last session before Christmas was a 786-point fall on a dollar and rate story, and Wall Street finished the week in the other direction. "
 "The AI section carries METR's independent assessment of Anthropic's internal monitoring, whose finding is that the machinery catches carelessness far better than intent. "
 "The long read: Coforge, a renamed mid-tier IT company that bought two businesses in eight days and is now selling identity security for AI agents.")
out = {"day": 81, "meta": {"date": "Friday 25 December 2026", "short": "Fri 25 Dec", "longread": "81"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-81.json","w"), indent=1, ensure_ascii=False)
json.dump(BOARD, open("editions-src/board-81.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
