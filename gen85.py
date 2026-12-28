import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "AP_CUBA": "https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1",
 "NPR_CUBA": "https://www.npr.org/2026/12/28/nx-s1-6093249/trump-cuba-us-strike",
 "AXIOS_CUBA": "https://www.axios.com/2026/12/28/trump-cuba-attack-strikes-drones",
 "CNBC_CUBA": "https://www.cnbc.com/2026/12/28/cuba-precision-strike-trump-missile.html",
 "CBS_CUBA": "https://www.cbsnews.com/news/cuba-us-military-strikes/",
 "GRANMA": "https://www.granma.cu/cuba/2026-12-28/instalaciones-del-puerto-de-la-habana-fueron-atacadas-esta-madrugada-por-estados-unidos-28-12-2026-03-12-36",
 "AJ_DIAZ": "https://www.aljazeera.com/news/2026/12/28/cuba-warns-it-will-respond-forcefully-to-any-further-us-attacks",
 "AJ_WORLD": "https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba",
 "BBC_LIVE": "https://www.bbc.com/news/live/c3y0xv8jlpgwt",
 "EFE_EASA": "https://efe.com/economia/2026-12-28/agencia-ue-seguridad-aerea-recomienda-no-viajar-cuba-hasta-4-enero/",
 "FAA_REPORT": "https://www.aviationnewsroom.com/news/faa-bars-us-airlines-from-cuban-airspace-after-us-strike-on-havana",
 "PTI_RUPEE": "https://www.ptinews.com/story/business/rupee-slumps-50-paise-to-close-at-93-51-against-us-dollar/4403058",
 "REUTERS_OIL": "https://www.thedailystar.net/business/global-economy/news/oil-steady-4371446",
 "CNBC_US": "https://www.cnbc.com/2026/12/27/stock-market-today-live-updates.html",
 "BS_CLOSE": "https://www.business-standard.com/markets/news/stock-market-live-december-28-nse-bse-sensex-today-nifty50-gift-nifty-anjali-labtech-share-price-ipo-today-126122800070_1.html",
 "PTI_CLOSE": "https://www.thehindu.com/business/markets/stock-markets-rebound-on-value-buying-sensex-climbs-340-points-nifty-ends-near-25400/article71864812.ece",
 "CM_SHRI": "https://www.capitalmarket.com/markets/news/ipo-news/shriram-food-industry-ipo-subscribed-2-82-times-on-day-1/1755901",
 "SEBI_SHRI": "https://www.sebi.gov.in/sebi_data/commondocs/dec-2026/Shriram%20Food%20Industry%20Limited%20%20-%20AP_p.pdf",
 "SEBI_OSWAL": "https://www.sebi.gov.in/sebi_data/commondocs/dec-2026/Oswal%20Cables%20IPO%20-%20Abridged%20Prospectus_p.pdf",
 "MINT_AI": "https://www.livemint.com/ai/artificial-intelligence/ashwini-vaishnaw-generative-ai-service-providers-intermediaries-section-79-it-act-india-11798352357840.html",
 "IT_AI": "https://www.indiatoday.in/technology/news/story/who-will-build-indias-first-frontier-ai-model-government-eyes-two-players-3069985-2026-12-28",
 "MEDIANAMA_AI": "https://www.medianama.com/2026/12/223-meity-ai-consultation-personal-data-consent-copyright/",
 "YES_PIBM": "https://www.bseindia.com/corporates/anndet_new.aspx?newsid=5477edfb-688f-4f36-a876-87e6977906db",
 "BHAV28": "https://www.bseindia.com/download/Bhavcopy/Equity/BhavCopy_BSE_CM_0_0_0_20261228_F_0000.CSV",
 "BSE_FO24": "https://www.bseindia.com/download/Bhavcopy/Derivative/BhavCopy_BSE_FO_0_0_0_20261224_F_0000.CSV",
 "BSE_HOL27": "https://www.bseindia.com/downloads/UploadDocs/Notices/20261222-8/20261222-8.html",
 "AP_CLOSE": "https://apnews.com/article/stocks-markets-ai-trump-oil-a810c9f2147ee8a8e9b1cfc45771f3fe",
 "CNBC_CLOSE": "https://www.cnbc.com/2026/12/27/stock-market-today-live-updates.html",
 "REUTERS_OIL28": "https://finance.yahoo.com/energy/articles/oil-falls-us-push-direct-022348252.html",
 "DEEPMIND_CRYPTO": "https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/",
 "YAHOO_CRYPTO": "https://finance.yahoo.com/technology/article/google-follows-anthropic-in-blocking-ai-from-breaking-widely-used-cryptography-141222884.html",
}
SUFFIX = [
 ("American aircraft struck the port of Havana", [("AP_CUBA","the Associated Press"),("NPR_CUBA","NPR")]),
 ("The strike came at about 02:00 Eastern time", [("NPR_CUBA","NPR"),("AXIOS_CUBA","Axios")]),
 ("The president's words were", [("AXIOS_CUBA","Axios's account of the post"),("CNBC_CUBA","CNBC")]),
 ("His defence secretary said", [("BBC_LIVE","the BBC's live coverage"),("CNBC_CUBA","CNBC")]),
 ("Whether that programme exists is not established", [("AP_CUBA","the Associated Press"),("AJ_DIAZ","Al Jazeera's account of the Cuban president's post")]),
 ("The Cuban foreign ministry, in its own statement", [("GRANMA","Granma, the party paper, quoting the foreign ministry")]),
 ("Cuba's president said the target was a facility", [("AJ_DIAZ","Al Jazeera")]),
 ("The Associated Press notes this is the most significant", [("AP_CUBA","the Associated Press"),("AXIOS_CUBA","Axios's report on the intelligence")]),
 ("Russia called it blatant aggression", [("AJ_WORLD","Al Jazeera's round-up of reactions"),("BBC_LIVE","the BBC's live coverage")]),
 ("Two aviation notices followed", [("EFE_EASA","EFE's report of the agency's recommendation"),("FAA_REPORT","aviation trade press reporting the American notice")]),
 ("In India the day's news was regulatory", [("MINT_AI","the minister's interview with Mint"),("IT_AI","India Today's report of the ministry secretary's remarks")]),
 ("The index rose and the market fell", [("PTI_CLOSE","PTI's close report"),("BS_CLOSE","Business Standard's close report"),("BHAV28","BSE's equity bhavcopy for 28 December")]),
 ("The recovery was the day's other feature", [("PTI_CLOSE","PTI's close report"),("BHAV28","BSE's equity bhavcopy for 28 December")]),
 ("The rupee took the other side", [("PTI_RUPEE","PTI's report")]),
 ("Shriram Food Industry's initial offer", [("CM_SHRI","Capital Market's subscription data")]),
 ("The price band is 52 to 57 rupees", [("SEBI_SHRI","the abridged prospectus filed with the securities regulator")]),
 ("Two other mainboard issues are open", [("SEBI_OSWAL","Oswal Cables' abridged prospectus")]),
 ("Yes Bank was the loudest", [("BHAV28","BSE's equity bhavcopy for 28 December")]),
 ("Yes Bank's board meets on Wednesday", [("YES_PIBM","the bank's prior intimation of board meeting filed with BSE, 27 December")]),
 ("The derivative series ends this week", [("BSE_FO24","BSE's derivative bhavcopy for 24 December")]),
 ("The rupee's 50-paise fall", [("PTI_RUPEE","PTI's report")]),
 ("Oil's last official settle was Thursday's", [("REUTERS_OIL","Reuters's settle report")]),
 ("American equities were still trading", [("CNBC_US","CNBC's market coverage")]),
 ("Gold and bitcoin, the two assets", [("CNBC_US","CNBC's market coverage")]),
 ("The IT minister said in an interview", [("MINT_AI","the interview with Mint")]),
 ("On the same day the electronics ministry's secretary", [("IT_AI","India Today's report")]),
 ("The ministry is also consulting", [("MEDIANAMA_AI","Medianama's reading of the consultation paper")]),
 ("Four lines are open", [("BHAV28","BSE's equity bhavcopy for 28 December")]),
 ("The four rules that keep the board honest", [("BHAV28","BSE's equity bhavcopy for 28 December")]),
 ("It leads a markets paper for one reason", [("CNBC_CLOSE","CNBC's close report"),("REUTERS_OIL28","Reuters's oil settle report"),("PTI_RUPEE","PTI's rupee report")]),
 ("Cuba then severed its remaining diplomatic ties", [("AP_CUBA","the Associated Press")]),
 ("Oil's last official settle is Monday's", [("REUTERS_OIL28","Reuters's settle report")]),
 ("American equities closed lower rather than sharply lower", [("CNBC_CLOSE","CNBC's close report"),("AP_CLOSE","the Associated Press's markets wrap")]),
 ("The dollar firmed about 0.3 per cent", [("CNBC_CLOSE","CNBC's close report")]),
 ("The third of the three largest labs moved on Sunday", [("DEEPMIND_CRYPTO","the DeepMind post of 27 December"),("YAHOO_CRYPTO","Yahoo Finance's report of 28 December")]),
 ("DeepMind ties the timing", [("DEEPMIND_CRYPTO","the DeepMind post"),("YAHOO_CRYPTO","Yahoo Finance's report")]),
 ("Wednesday 30 December brings the minutes", [("YES_PIBM","the bank's prior intimation filed with BSE")]),
 ("Friday 1 January 2027 is a normal trading day", [("BSE_HOL27","BSE's 2027 trading holiday notice")]),
]
def para(text):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text}
def chart(svg): return {"t": "chart", "svg": svg}
SB_TEXT = ("<p>Official BSE closes, Monday 28 December: <b>Kotak Mahindra Bank</b> 513.90 - a forty-third consecutive close above the 437.55 trigger, 17.45% above it, with the 420 stop 18.27% below. "
 "<b>ONGC</b> 216.60 - a ninth consecutive close below the 218.50 coil floor, 0.87% beneath it; the 228 breakout line is 5.26% away. "
 "<b>JSW Steel</b> 1,310.00 - the 1,370 target is 4.58% away and the 1,158.95 floor 11.53% below; at the worst fill of 1,222.30 the risk is 63.35 rupees and the reward 147.70, so 2.33 to 1. "
 "<b>Hindalco</b> 915.95 - above the 911-912 zone by 0.43%, having traded below it to a low of 906.45 in the same session; still no published stop.</p>")
BOARD = json.load(open("editions-src/board-85.json", encoding="utf-8"))
BOARD["range"] = {"label":"JSW Steel in rupees: floor to target, marker at Monday's close, 4.58 per cent to the target",
                  "row":{"label":"JSW Steel","low":1158.95,"now":1310.00,"high":1370.0,"highlight":True},
                  "range":[1158.95,1370.0],"scaleLabels":["1,158.95","1,370"]}
def jsw_svg():
    lo, hi, now = 1158.95, 1370.0, 1310.00
    x0, x1 = 204.5, 591.3
    def x(v): return round(x0 + (v - lo) / (hi - lo) * (x1 - x0), 1)
    pct = (hi - now) / now * 100
    return ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Monday close marked">'
      '<text x="8" y="44" font-size="23">JSW Steel</text>'
      '<line x1="%.1f" x2="%.1f" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
      '<circle cx="%.1f" cy="38" r="10" fill="#172b3c"/>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
      '<text x="%.1f" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
      '<text x="%.1f" y="18" font-size="19" text-anchor="middle">Mon close 1,310.00</text>'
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
for line in open("paper85-draft.md", encoding="utf-8").read().split("\n"):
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
fact = ("Edition 85. Tuesday 29 December 2026. This edition runs {:,} words. American aircraft struck the port of Havana before dawn on Monday; Cuba severed its remaining diplomatic ties in response, and the paper reports the strike, the claim behind it and the denial. The first market reading is in: the S&P 500 fell 0.16 per cent to 7,418.97, Brent settled 0.72 per cent lower at 90.15 dollars, and the rupee closed at 93.51. "
 "The Sensex rose 0.41 per cent on Monday while 2,789 BSE names fell against 1,688 that rose, and the rupee closed 50 paise weaker at 93.51. "
 "The IT minister said companies building artificial intelligence applications are service providers and not intermediaries, and the government will back at least two Indian firms to build trillion-parametre models. "
 "Shriram Food Industry's offer was subscribed 2.82 times on its first day. "
 "The long read: Safari Industries.").format(words)
intro = ("The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. "
 "The Cuba strike leads because it moves prices, and by Monday's close the first reading was in: equities slightly lower, cruise lines hardest hit, crude lower still. The paper keeps the president's stated reason separate from what is established, which is nothing yet. "
 "Monday's session closed with the index up and the market down, and that is the markets section's line rather than the index level. "
 "The long read: Safari Industries, the luggage maker that decided to make its own hard cases and its own components, and what that cost.")
out = {"day": 85, "meta": {"date": "Tuesday 29 December 2026", "short": "Tue 29 Dec", "longread": "85"},
       "edition": {"fact": fact, "intro": intro, "groups": groups}}
json.dump(out, open("editions-src/day-85.json","w"), indent=1, ensure_ascii=False)
print("groups:", len(groups), "words:", words)
for g in groups: print("  ", g["heading"], [b["t"] for b in g["blocks"]])
