import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "SAF_PR": "https://www.bseindia.com/xml-data/corpfiling/AttachHIS/b55a8c88-e11c-4601-8ac7-e68eed0ee30e.pdf",
 "SAF_RES": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/7ebeaf7a-d79c-4cee-9572-ba27e32743ad.pdf",
 "SAF_AR24": "https://files.safaribags.com/pub/media/annual_reports/Annual_report_2023_2024.pdf",
 "SAF_IR": "https://safaribags.com/pages/investor-relations",
}
LINKS = {
 1: [("SAF_PR","the press release and capex resolution filed on 5 November 2026")],
 2: [("SAF_AR24","the annual report for 2023-24"),("SAF_IR","the company's investor page")],
 3: [("SAF_IR","the company's investor page")],
 4: [("SAF_AR24","the annual report for 2023-24")],
 5: [("SAF_AR24","the annual report for 2023-24")],
 6: [("SAF_AR24","the annual report for 2023-24")],
 7: [("SAF_PR","the press release of 5 November 2026")],
 8: [("SAF_PR","the press release of 5 November 2026"),("SAF_RES","the September-quarter results filed the same day")],
 9: [("SAF_AR24","the annual report for 2023-24"),("SAF_RES","the September-quarter results")],
 10: [("SAF_PR","the press release of 5 November 2026")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr85-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The case maker that decided to make its own wheels",
 "fact": ("A Slow Burn long read, Tuesday 29 December 2026. Safari Industries reported total revenue of 582.22 crore rupees for the quarter to September 2026, up 9.1 per cent, and profit after tax of 36.93 crore. "
   "In the same board meeting it approved capital expenditure of up to 170 crore rupees and up to 60 crore through its subsidiary, for infrastructure, land for a warehouse and plant and machinery, taking combined capacity to about 18 lakh pieces a month. "
   "Its own annual report puts hard luggage at 66 per cent of turnover and soft luggage and backpacks at 34 per cent, with the hard half made in-house at Halol and the soft half mainly imported."),
 "thumb": "photos/lr85-hero.jpg",
 "hero": {"img": "photos/lr85-hero.jpg",
          "alt": "Abstract plate: stacked horizontal bands in slate and bone with a single warm bar",
          "caption": "Safari makes polypropylene and polycarbonate hard luggage at Halol in Gujarat and imports most of its soft luggage, a split its annual report puts at 66 to 34 of turnover."},
 "groups": groups,
 "audio": {"full": "audio/lr85-full.mp3", "durations": {}, "times": {}},
}
closing = []
for b in groups[-1]["blocks"]:
    closing.append(re.sub(r"<[^>]+>", "", b["html"]))
lr['_closing'] = ' '.join(' '.join(closing).split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["85"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
