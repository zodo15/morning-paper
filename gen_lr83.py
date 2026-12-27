import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "TIT_AR": "https://www.titagarh.in/storage/report/actual/annual_report_2025-26.pdf",
 "TIT_Q2": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/dc37f317-abf4-4d84-8fd8-4e7a3d2f4b8c.pdf",
 "TIT_CALL": "https://www.titagarh.in/storage/report/actual/earnings-on-call-transcript-q2-and-h1fy27.pdf",
 "TIT_VB": "https://www.titagarh.in/project/vande-bharat",
 "BHEL_JV": "https://bhel.com/bhel-signs-joint-venture-agreement-trsl-comprehensive-maintenance-vande-bharat-sleeper-trainsets",
 "BL_FIREMA": "https://www.thehindubusinessline.com/economy/logistics/titagarh-wagons-acquires-italys-firema-trasporti/article7429250.ece",
}
LINKS = {
 1: [("TIT_AR","the annual report for FY2025-26")],
 2: [("TIT_AR","the annual report for FY2025-26"),("TIT_Q2","the September-quarter investor presentation")],
 3: [("BL_FIREMA","BusinessLine's report of the 2015 acquisition"),("TIT_AR","the annual report for FY2025-26")],
 4: [("TIT_CALL","the September-quarter earnings call transcript"),("TIT_AR","the annual report for FY2025-26")],
 5: [("TIT_Q2","the September-quarter investor presentation"),("TIT_AR","the annual report for FY2025-26")],
 6: [("TIT_VB","the company's Vande Bharat page"),("BHEL_JV","BHEL's release on the joint venture")],
 7: [("TIT_Q2","the September-quarter investor presentation"),("TIT_AR","the annual report for FY2025-26")],
 8: [("TIT_Q2","the September-quarter investor presentation")],
 9: [("TIT_Q2","the September-quarter investor presentation"),("TIT_AR","the annual report for FY2025-26")],
 10: [("TIT_AR","the annual report for FY2025-26")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr83-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The wagon maker that bet on passengers",
 "fact": ("A Slow Burn long read, Sunday 27 December 2026. Titagarh Rail Systems, a Kolkata company incorporated in 1997, reported revenue from operations of 3,143.58 crore rupees for the year to March 2026 against 3,747.38 crore the year before, profit before exceptional items and tax of 295.22 crore against 424.88 crore, and profit after tax of 150.70 crore against 76.97 crore. "
   "Passenger rail revenue was 539.33 crore against 255.55 crore, and at 30 September 2026 the order book was 15,369 crore including the wholly owned subsidiary and 28,695 crore including the company's share of its joint ventures. "
   "The company bought Italy's Firema Trasporti in 2015 and, in February 2026, that associate's business was transferred to a subsidiary of Italy's state railway."),
 "thumb": "photos/lr83-hero.jpg",
 "hero": {"img": "photos/lr83-hero.jpg",
          "alt": "Abstract plate: a single bright horizontal bar above wide bands of dark steel blue",
          "caption": "Titagarh converted a brownfield site at Uttarpara in West Bengal into its passenger rail plant from 2021-22, with separate lines for metro coaches and mainline trains."},
 "groups": groups,
 "audio": {"full": "audio/lr83-full.mp3", "durations": {}, "times": {}},
}
lr['_closing'] = ' '.join(open('/tmp/lr83_closing.txt', encoding='utf-8').read().split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["83"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
