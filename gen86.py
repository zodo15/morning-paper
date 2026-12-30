import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "AXIS": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/d8d4f451-fe46-419e-be5c-f4378e637033.pdf",
 "BANDHAN": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/6183060e-f74e-4bf0-a4a0-c26fd3cb7084.pdf",
 "INFOEDGE": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/fb886b14-f9ae-4ac7-9cb0-95c4549223f4.pdf",
 "JIO": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/600ea800-1e4a-4c91-a89f-c97541a61da1.pdf",
 "PW": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/ad361db9-072f-4608-a3ab-e4d2bd139c86.pdf",
 "ZYDUS": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/85549aab-72aa-4874-9bf1-17c8e2c10787.pdf",
 "WAAREE": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/f3ecda71-fd0f-40b6-8caf-b3e2b3ee50a9.pdf",
 "GOOGLE": "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/",
 "REUTERS_OIL": "https://www.investing.com/news/commodities-news/oil-edges-up-as-hormuz-attacks-stoke-supply-concern-5105689",
 "ICFS": "https://fccprod.servicenowservices.com/icfs?id=ibfs_application_summary&number=SAT-LOA-20261228-00510",
 "HLBL": "https://www.thehindubusinessline.com/markets/sensex-nifty-fall-on-fo-expiry-rupee-weakens-to-six-week-low/article71868474.ece",
 "ETBFSI": "https://bfsi.economictimes.indiatimes.com/articles/sensex-falls-337-points-nifty-settles-below-25300-as-psu-bank-realty-stocks-drag/137136775",
 "BHAV29": "https://www.bseindia.com/download/Bhavcopy/Equity/BhavCopy_BSE_CM_0_0_0_20261229_F_0000.CSV",
 "FLOWS": "https://www.cnbctv18.com/market/fiis-buy-rs4731-crore-worth-of-equities-diis-sell-rs-2094-crore-on-december-29-20062408.htm",
 "AP": "https://apnews.com/article/stock-markets-ai-earnings-oil-cuba-8073a570b4d5bb0bf674b10c9cfafad6",
 "AP_TABLE": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-a258be904578b15928e8122c9aebd531",
 "CNBC": "https://www.cnbc.com/2026/12/28/stock-market-today-live-updates.html",
 "PTI_IPO": "https://www.ptinews.com/story/business/%E2%80%8Bshriram-food-industry-ipo-subscribed-5-71-times-on-day-2/4407130",
 "SEBI_SHRI": "https://www.sebi.gov.in/sebi_data/commondocs/dec-2026/Shriram%20Food%20Industry%20Limited%20%20-%20AP_p.pdf",
 "YESBANK": "https://www.bseindia.com/corporates/anndet_new.aspx?newsid=5477edfb-688f-4f36-a876-87e6977906db",
 "BSE_HOL": "https://www.bseindia.com/downloads/UploadDocs/Notices/20261222-8/20261222-8.html",
}
CITE = [
 ("AXIS","Axis Bank's Regulation 30 filing of 27 December 2026"),
 ("BANDHAN","Bandhan Bank's Regulation 30 filing of 28 December 2026"),
 ("INFOEDGE","Info Edge's intimation of 28 December 2026"),
 ("GOOGLE","Google's security note of 29 December"),
 ("REUTERS_OIL","Reuters's oil settle report of 29 December"),
 ("REUTERS_OIL","Reuters's oil settle report of 29 December"),
 ("JIO","Jio Financial's disclosure of 29 December 2026"),
 ("ICFS","the ICFS application record"),
 ("HLBL","PTI via The Hindu BusinessLine"),("ETBFSI","ETBFSI's close report"),
 ("BHAV29","BSE's equity bhavcopy for 29 December"),
 ("HLBL","PTI's rupee report, via The Hindu BusinessLine"),
 ("FLOWS","CNBC-TV18's provisional flow data"),
 ("AP","the Associated Press's markets wrap of 29 December"),("AP_TABLE","its index table"),
 ("CNBC","CNBC's market coverage, updated 29 December"),
 ("PTI_IPO","PTI's subscription report"),
 ("SEBI_SHRI","the abridged prospectus filed with the securities regulator"),
 ("BHAV29","BSE's equity bhavcopy for 29 December"),
 ("BHAV29","BSE's equity bhavcopy for 29 December"),
 ("BHAV29","BSE's equity bhavcopy for 29 December"),
 ("PW","Physicswallah's filing of 29 December 2026"),
 ("ZYDUS","Zydus Lifesciences' filing of 29 December 2026"),
 ("WAAREE","Waaree Energies' board outcome of 29 December 2026"),
 ("HLBL","PTI's rupee report, via The Hindu BusinessLine"),
 ("REUTERS_OIL","Reuters's settle report of 29 December"),
 ("CNBC","CNBC's market coverage"),
 ("GOOGLE","Google's security note of 29 December"),
 ("AXIS","Axis Bank's filing"),("BANDHAN","Bandhan Bank's filing"),("INFOEDGE","Info Edge's filing"),("GOOGLE","Google's note"),
 ("ICFS","the application and its technical attachments at the commission"),
 ("BHAV29","BSE's equity bhavcopy for 29 December"),
 ("YESBANK","Yes Bank's prior intimation filed with BSE and its clarification to the exchange of 28 December"),
 ("BSE_HOL","BSE's 2027 trading holiday notice"),
]
def linkify(groups):
    idx = [0]
    for grp in groups:
        for b in grp["blocks"]:
            if b["t"] != "p": continue
            def rep(m):
                i = idx[0]; idx[0] += 1
                pairs = [CITE[i]] if i < len(CITE) else []
                if not pairs: return m.group(0)
                return " (" + "; ".join(L(SRC[k], lab) for k, lab in pairs) + ")."
            h = re.sub(r"\s*\( ([^()]{3,140}?) \)\.", rep, b["html"])
            b["html"] = re.sub(r"\s{2,}", " ", h)
SUFFIX = []
def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}
def chart(svg): return {"t": "chart", "svg": svg}
SB_TEXT = ("<p>Official BSE closes, Tuesday 29 December: <b>Kotak Mahindra Bank</b> 516.00 - a forty-fourth consecutive close above the 437.55 trigger, 17.94% above it, with the 420 stop 18.60% below. "
 "<b>ONGC</b> 215.30 - a tenth consecutive close below the 218.50 coil floor, 1.46% beneath it; the 228 breakout line is 5.90% away. "
 "<b>JSW Steel</b> 1,316.00 - the 1,370 target is 4.10% away and the 1,158.95 floor 11.93% below; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 902.20 - 1.08% below the 911-912 zone it had been holding above; still no published stop.</p>")
BOARD = json.load(open("editions-src/board-86.json", encoding="utf-8"))
BOARD["range"] = {"label":"JSW Steel in rupees: floor to target, marker at Monday's close, 4.58 per cent to the target",
                  "row":{"label":"JSW Steel","low":1158.95,"now":1310.00,"high":1370.0,"highlight":True},
                  "range":[1158.95,1370.0],"scaleLabels":["1,158.95","1,370"]}
def jsw_svg():
    lo, hi, now = 1158.95, 1370.0, 1316.00
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (hi - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Monday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Tue close 1,316.00</text>'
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
for line in open("paper86-draft.md", encoding="utf-8").read().split("\n"):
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
fact = ("Edition 86. Wednesday 30 December 2026. This edition runs {:,} words. "
 "Three Indian companies disclosed cyber incidents inside 25 hours - Axis Bank on Sunday night, Bandhan Bank on Monday night and Info Edge just after midnight - and none of them said what was taken. "
 "Google, disclosing the same week, said exactly what was taken: copies of code from Gemini 4 Hydrogen and Gemini 4 Carbon. "
 "Brent settled 0.87 per cent lower at 89.37 dollars even though a third tanker was struck in or near the Strait of Hormuz, and the rupee closed at 93.5725 after a six-week low of 93.7825. "
 "The Sensex fell 0.41 per cent to 82,181.98 and the Nifty 0.46 per cent to 25,274.85, with 2,859 BSE names down against 2,007 up. "
 "Jio Financial's general insurance joint venture with Allianz received its registration from the insurance regulator. "
 "Shriram Food Industry's offer was 5.71 times subscribed on its second day and closes on Wednesday. "
 "The long read: Waaree Energies.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The breach disclosures lead because of what they do not say, and Google's note on Tuesday is the contrast: it names what was taken and what was not. "
 "Markets follow, where oil fell on a day of attacks in the strait and the rupee touched a six-week low before closing at 93.5725. "
 "The long read: Waaree Energies, which approved about 3,900 crore rupees for its own solar glass plant in March and this week decided not to build it.")
out = {"day": 86, "meta": {"date": "Wednesday 30 December 2026", "short": "Wed 30 Dec", "longread": "86"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-86.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
