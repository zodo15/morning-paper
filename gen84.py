import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "AP_CHIPS": "https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d",
 "CBS_CHIPS": "https://www.cbsnews.com/news/trump-chip-export-bill-will-not-sign-allow-to-move-forward/",
 "CNBC_CHIPS": "https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html",
 "BBC_CHIPS": "https://www.bbc.com/news/articles/cr4ggw79p2qvo",
 "MOFCOM": "https://www.mofcom.gov.cn/syxwfb/art/2026/art_9c02d085f8f9496fbd75a9a66b6f3790.html",
 "MEITY_OS": "https://innovateindia.mygov.in/online-safety/",
 "PIB_OS": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2355643&lang=1&reg=3",
 "PM_CONF": "https://www.pmindia.gov.in/en/news_updates/pm-chairs-sixth-national-conference-of-chief-secretaries-in-new-delhi/",
 "YES_PIBM": "https://www.bseindia.com/XBRLFILES/PIBMDuplicateUploadDocument/PIBM_531950_2412202613457_PIBM.html",
 "SEBI_SHRI": "https://www.sebi.gov.in/sebi_data/commondocs/dec-2026/Shriram%20Food%20Industry%20Limited%20%20-%20AP_p.pdf",
 "SEBI_OSWAL": "https://www.sebi.gov.in/sebi_data/commondocs/dec-2026/Oswal%20Cables%20IPO%20-%20Abridged%20Prospectus_p.pdf",
 "MC_CLOSE81": "https://www.moneycontrol.com/news/business/stocks/taking-stock-no-santa-rally-on-d-st-sensex-plunges-786-pts-nifty-below-25-300-14110859.html",
 "ET_WEEK": "https://economictimes.indiatimes.com/markets/stocks/news/dalal-street-week-ahead-can-bulls-regain-control-in-final-week-of-2026/articleshow/137056695.cms",
 "RTH_US": "https://www.rttnews.com/3725494/nasdaq-s-p-500-reach-one-month-closing-highs-ahead-of-holiday-weekend.aspx",
 "AP_US": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-dcbd87ad2f33878336d558458af1d023",
 "XINHUA_OIL81": "https://english.news.cn/20261225/39d6d3c45d07483d8a887ca413649aa3/c.html",
 "PTI_RUPEE81": "https://www.ptinews.com/story/business/rupee-falls-21-paise-to-close-at-93-00-against-us-dollar/4390964",
 "BSE_FO24": "https://www.bseindia.com/download/Bhavcopy/Derivative/BhavCopy_BSE_FO_0_0_0_20261224_F_0000.CSV",
 "BSE_HOL27": "https://www.bseindia.com/downloads/UploadDocs/Notices/20261222-8/20261222-8.html",
 "BHAV24": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261224_F_0000.CSV",
}
SUFFIX = [
 ("Start with the reversal", [("AP_CHIPS","the Associated Press"),("CBS_CHIPS","CBS News")]),
 ("His stated reason is the relationship itself", [("CBS_CHIPS","CBS News's account of the post and the text message")]),
 ("It is worth seeing the sequence", [("CBS_CHIPS","CBS News")]),
 ("What the law does is narrower", [("CNBC_CHIPS","CNBC's report"),("CBS_CHIPS","CBS News")]),
 ("The objection is not only Chinese", [("BBC_CHIPS","the BBC's report"),("MOFCOM","the commerce ministry's statement")]),
 ("India's own news is a consultation", [("MEITY_OS","the ministry's consultation page"),("PIB_OS","PIB's release of 27 December")]),
 ("The third item is the government's export push", [("PM_CONF","the Prime Minister's office release")]),
 ("The last close, Thursday 24 December", [("MC_CLOSE81","Moneycontrol's report of that session"),("ET_WEEK","The Economic Times on the weekly move")]),
 ("Shriram Food Industry's abridged prospectus", [("SEBI_SHRI","the abridged prospectus filed with the securities regulator")]),
 ("Oswal Cables' abridged prospectus", [("SEBI_OSWAL","the abridged prospectus filed with the securities regulator")]),
 ("Yes Bank's board meets", []),  # link removed 28 Dec: the URL we had was scrip 531950, which is Vertex, not Yes Bank
 ("The American close that still stands", [("RTH_US","RTTNews's close report"),("AP_US","the Associated Press close report")]),
 ("Crude's last settle was Thursday's", [("XINHUA_OIL81","Xinhua's settle report")]),
 ("The rupee closed at 93.00", [("PTI_RUPEE81","PTI's report")]),
 ("The paper's premise, in the ministry's own words", [("MEITY_OS","the consultation page")]),
 ("The mechanism the minister described", [("PIB_OS","PIB's release of 27 December")]),
 ("On the balance between platforms and users", [("PIB_OS","the same release")]),
 ("The four lines stand exactly as Thursday", [("BHAV24","BSE's bhavcopy for 24 December")]),
 ("The derivative series ends this week", [("BSE_FO24","BSE's derivative bhavcopy for 24 December")]),
 ("Friday 1 January 2027 is a normal trading day", [("BSE_HOL27","BSE's 2027 trading holiday notice")]),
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
for line in open("paper84-draft.md", encoding="utf-8").read().split("\n"):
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
fact = ("Edition 84. Monday 28 December 2026. This edition runs {:,} words. The market reopens this morning after four days shut, so the last prices in this paper are Thursday 24 December's and every market section says so. "
 "The president said on Sunday that he will not sign the Export Controls Modernization Act of 2026 and will let it become law without his signature; the Act becomes law on 1 January. "
 "The electronics ministry is taking comments until 31 January on online safety, and the minister described a three-level grievance system. "
 "Two mainboard issues open today, described here from their own offer documents. "
 "The long read: Apar Industries.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "He will not sign the bill, and it becomes law on 1 January anyway; the paper states the ten-day rule that makes that possible and the reason he gave, in his own words. "
 "The market reopens at 9:15 this morning, after this edition publishes, so there is no session to report and the paper spends the space on the week ahead. "
 "The long read: Apar Industries, the Vadodara conductor maker whose American revenue fell by nearly a third while its order book grew by two thirds.")
out = {"day": 84, "meta": {"date": "Monday 28 December 2026", "short": "Mon 28 Dec", "longread": "84"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-84.json","w"), indent=1, ensure_ascii=False)
json.dump(BOARD, open("editions-src/board-84.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
