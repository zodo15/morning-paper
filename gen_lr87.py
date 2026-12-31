import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "SOLAR": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/57e3bcd7-c966-4856-bf8a-fbf52b7d2d58.pdf",
 "SOLAR_AR": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/83d2a209-44e0-4b21-8585-4905541a7832.pdf",
 "SOLAR_PR": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/7960588d-9835-4f24-85f5-f61e79fa79fe.pdf",
 "SOLAR_IP": "https://www.bseindia.com/xml-data/corpfiling/AttachLive/dc3432c8-2b79-4448-8c64-81193b2872d1.pdf",
 "SOLAR_EC": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/f0c8af66-1e5c-4b88-a0c2-dd7de85f1e61.pdf",
}
LINKS = {
 1: [("SOLAR","the filing of 29 December 2026")],
 2: [("SOLAR_AR","the integrated annual report for 2025-26")],
 3: [("SOLAR_AR","the annual report's timeline")],
 4: [("SOLAR_AR","the annual report's timeline")],
 5: [("SOLAR_AR","the annual report for 2025-26")],
 6: [("SOLAR_AR","the annual report for 2025-26"),("SOLAR_PR","the September-quarter press release")],
 7: [("SOLAR_PR","the September-quarter press release"),("SOLAR_AR","the annual report")],
 8: [("SOLAR_AR","the annual report for 2025-26")],
 9: [("SOLAR","the filing of 29 December 2026")],
 10: [("SOLAR","the filing of 29 December 2026")],
 11: [("SOLAR","the filing of 29 December 2026"),("SOLAR_AR","the integrated annual report for 2025-26"),("SOLAR_PR","the September-quarter press release"),("SOLAR_IP","the investor presentation of 3 November 2026"),("SOLAR_EC","the earnings call transcript of 6 November 2026")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr87-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The explosives maker that became an arms exporter",
 "fact": ("A Slow Burn long read, Thursday 31 December 2026. Solar Industries India filed on 29 December for export orders worth 3,400 crore rupees of defence products, to be delivered over five years. "
   "The year to March 2026 brought consolidated revenue of 9,838 crore rupees, up 30 per cent, EBITDA of 2,750 crore, up 35 per cent, and profit after tax of 1,737 crore, up 35 per cent, with an order book of about 21,300 crore. "
   "The September quarter of the current year ran at 3,519 crore rupees of revenue, up 69 per cent, and 650 crore of profit after tax, up 80 per cent."),
 "thumb": "photos/lr85-hero.jpg",
 "hero": {"img": "photos/lr85-hero.jpg",
          "alt": "Abstract plate: stacked horizontal bands in slate and bone with a single warm bar",
          "caption": "Solar Industries began with packaged explosives and detonators for mines and quarries, and now dispatches rocket systems to the Indian Army."},
 "groups": groups,
 "audio": {"full": "audio/lr85-full.mp3", "durations": {}, "times": {}},
}
closing = []
for b in groups[-1]["blocks"]:
    closing.append(re.sub(r"<[^>]+>", "", b["html"]))
lr['_closing'] = ' '.join(' '.join(closing).split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["87"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
