import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "AP_CHIPS": "https://www.npr.org/2026/12/25/g-s1-161111/trump-us-china-computing-chips",
 "NBC_CHIPS": "https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312",
 "BT_RBI": "https://www.businesstoday.in/india/story/more-rate-hikes-loom-as-rbi-officials-warn-inflation-is-becoming-entrenched-and-broad-based-575683-2026-12-25",
 "MEITY_PAGE": "https://innovateindia.mygov.in/ai-consultation/",
 "MEITY_PDF": "https://static.mygov.in/innovateindia/2026/12/24/mygov-10000000002087968705.pdf",
 "MC_CLOSE81": "https://www.moneycontrol.com/news/business/stocks/taking-stock-no-santa-rally-on-d-st-sensex-plunges-786-pts-nifty-below-25-300-14110859.html",
 "BHAV24": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261224_F_0000.CSV",
 "XINHUA_OIL81": "https://english.news.cn/20261225/39d6d3c45d07483d8a887ca413649aa3/c.html",
 "PTI_RUPEE81": "https://www.ptinews.com/story/business/rupee-falls-21-paise-to-close-at-93-00-against-us-dollar/4390964",
 "METR": "https://metr.org/blog/2026-12-22-anthropic-control-assessment/",
}
SUFFIX = [
 ("Start with the chip bill", [("AP_CHIPS","the Associated Press report carried by NPR"),("NBC_CHIPS","NBC News")]),
 ("India's own news was monetary", [("BT_RBI","BusinessToday's report of the December Bulletin")]),
 ("The third item is the one that will matter", [("MEITY_PAGE","the ministry's consultation page"),("MEITY_PDF","the consultation paper")]),
 ("The last close, Thursday 24 December", [("MC_CLOSE81","Moneycontrol's report of that session")]),
 ("The week's monetary story is Indian", [("BT_RBI","BusinessToday's report")]),
 ("The rupee's last close was 93.00", [("PTI_RUPEE81","PTI's report"),("XINHUA_OIL81","Xinhua's settle report")]),
 ("India opened its consultation on artificial intelligence regulation", [("MEITY_PAGE","the consultation page"),("MEITY_PDF","the consultation paper itself")]),
 ("The questions are where the substance is", [("MEITY_PDF","the paper's own questions")]),
 ("On decisions about people", [("MEITY_PDF","the same paper")]),
 ("There is a connection worth drawing", [("METR","METR's assessment of 22 December")]),
 ("The four lines stand exactly as Thursday", [("BHAV24","BSE's bhavcopy for 24 December")]),
]
def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}
def chart(svg): return {"t": "chart", "svg": svg}
SB_TEXT = ("<p>Official BSE closes, Thursday 24 December (no session since): <b>Kotak Mahindra Bank</b> 510.20 - a forty-second consecutive close above the 437.55 trigger, 16.60% above it, with the 420 stop 17.68% below. "
 "<b>ONGC</b> 217.00 - an eighth consecutive close below the 218.50 coil floor, 0.69% beneath it; the 228 breakout line is 5.07% away. "
 "<b>JSW Steel</b> 1,307.15 - the 1,370 target is 4.81% away and the 1,158.95 floor 11.34% below; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 919.20 - above the 911-912 zone and above it all session with a low of 914.20; still no published stop.</p>")
BOARD = {
 "caption": "Open lines, BSE official closes, session to Thursday 24 December (nothing traded since)",
 "options": [{"number":1,"name":"Kotak Mahindra Bank"},{"number":2,"name":"ONGC"},{"number":3,"name":"JSW Steel"},{"number":4,"name":"Hindalco"}],
 "rows": [
  {"label":"Status","best":0,"values":["Watchlist - trigger held","Watchlist - coil broken on an eighth close","Watchlist - target in reach","Watchlist - held above the zone, no stop"]},
  {"label":"Entry / trigger","values":[
    "Rs 437.55 is the price that would activate the line - held for a forty-second session without triggering; close Rs 510.20 sits 16.60% above it",
    "Breakout above 228 with crude holding - close Rs 217.00, an eighth close below the 218.50 coil floor, 0.69% beneath it",
    "Hold 1,158.95, then reclaim 1,218.90-1,222.30 - close Rs 1,307.15, the 1,370 target untouched and 4.81% away",
    "No verified entry zone yet - close Rs 919.20, 0.79% above the 911-912 zone and above it all session"]},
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
for line in open("paper82-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); continue
    if cur is None: continue
    cur["blocks"].append(para(line))
apply_suffixes(groups)
for grp in groups:
    if grp["heading"] == "Setup board":
        grp["blocks"].append(chart(SB_TEXT)); grp["blocks"].append(chart(jsw_svg()))
txt = []
for grp in groups:
    for b in grp["blocks"]:
        for k in ("html","svg"):
            if k in b: txt.append(re.sub(r"<[^>]+>"," ",b[k]))
words = len(" ".join(txt).split())
fact = ("Edition 82. Saturday 26 December 2026. This edition runs {:,} words. Nothing traded yesterday: the Indian market and the American exchanges were both closed for Christmas, so the last prices in this paper are Thursday 24 December's. "
 "The president said on Christmas Eve that he will sign the bill restricting China's access to advanced computing chips, using the discretion it gives him over which chips are sold. "
 "The Reserve Bank's December Bulletin says inflationary pressures are becoming entrenched and broad-based, with headline retail inflation at 6.17 per cent in November; the article does not represent the central bank's views. "
 "The Ministry of Electronics and Information Technology opened its consultation on AI regulation on 24 December, with submissions until 31 January. "
 "The long read: Kaynes Technology.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "Yesterday's paper asked whether the chip bill would be signed or vetoed; on Christmas Eve the president answered, and he has not signed it. "
 "The market sections are one line each, because there was no session anywhere yesterday and this paper will not dress Thursday's prices up as new ones. "
 "The long read: Kaynes Technology, a Coimbatore board maker that built one of India's two semiconductor packaging plants, in the quarter its profit fell two thirds.")
out = {"day": 82, "meta": {"date": "Saturday 26 December 2026", "short": "Sat 26 Dec", "longread": "82"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-82.json","w"), indent=1, ensure_ascii=False)
json.dump(BOARD, open("editions-src/board-82.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
