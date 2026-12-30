import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "WA_BOARD29": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/f3ecda71-fd0f-40b6-8caf-b3e2b3ee50a9.pdf",
 "WA_AR26": "https://www.waaree.com/upload/media/annualreport_25_26_1787813718.pdf",
 "WA_EC": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/723ec5d6-e4f5-41fc-86b7-1ea8c0fceb7c.pdf",
 "WA_PR23": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/b1af5b7a-2a52-44f8-8995-d2a4a0df4548.pdf",
 "WA_BOARD31": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/c9597976-50a9-4bb1-a968-0007ebaaa212.pdf",
 "CNBC_JV": "https://www.cnbctv18.com/market/stocks/waaree-energies-share-price-approves-solar-glass-jv-with-vishakha-renewables-rs-460-crore-additional-capex-20062400.htm",
}
LINKS = {
 1: [("WA_BOARD29","the board outcome filed on 29 December 2026")],
 2: [("WA_AR26","the annual report for 2025-26")],
 3: [("WA_AR26","the annual report for 2025-26"),("WA_EC","the September-quarter earnings call")],
 4: [("WA_EC","the September-quarter earnings call")],
 5: [("WA_EC","the September-quarter earnings call"),("WA_PR23","the press release of 23 December 2026")],
 6: [("WA_EC","the September-quarter earnings call")],
 7: [("WA_BOARD29","the board outcome of 29 December 2026")],
 8: [("WA_BOARD29","the board outcome of 29 December 2026"),("CNBC_JV","CNBC-TV18's report of the same disclosure")],
 9: [("WA_BOARD29","the board outcome of 29 December 2026"),("WA_BOARD31","the board outcome of 31 October 2026")],
 10: [("WA_BOARD29","the board outcome of 29 December 2026")],
 11: [("WA_BOARD29","the board outcome of 29 December 2026"),("WA_BOARD31","the board outcome of 31 October 2026"),("WA_AR26","the annual report for 2025-26"),("WA_EC","the September-quarter earnings call"),("WA_PR23","the press release of 23 December 2026"),("CNBC_JV","CNBC-TV18 report of the joint venture")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr86-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The module maker that decided not to build its own glass",
 "fact": ("A Slow Burn long read, Wednesday 30 December 2026. Waaree Energies reported revenue of 20,990.51 crore rupees for the year to March 2026, up 64.44 per cent, and its highest-ever annual module production of 12 gigawatts. "
   "For the quarter to September 2026 revenue was 7,517.7 crore rupees, up 23.9 per cent, operating EBITDA 1,335.2 crore at a 17.8 per cent margin, and profit after tax 753.6 crore. "
   "On 24 March 2026 its board approved about 3,900 crore rupees for a 2,500 tonne-a-day greenfield solar glass plant; on 29 December 2026 it decided not to pursue that project and instead took 26 per cent of a 900 tonne-a-day joint venture with Vishakha Renewables."),
 "thumb": "photos/lr85-hero.jpg",
 "hero": {"img": "photos/lr85-hero.jpg",
          "alt": "Abstract plate: stacked horizontal bands in slate and bone with a single warm bar",
          "caption": "Waaree makes modules at 25.8 gigawatts of installed capacity, including 1.6 gigawatts in the United States, and buys the glass it laminates them with."},
 "groups": groups,
 "audio": {"full": "audio/lr85-full.mp3", "durations": {}, "times": {}},
}
closing = []
for b in groups[-1]["blocks"]:
    closing.append(re.sub(r"<[^>]+>", "", b["html"]))
lr['_closing'] = ' '.join(' '.join(closing).split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["86"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
