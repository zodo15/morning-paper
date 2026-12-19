import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "CIPLA_HIST": "https://www.cipla.com/about-us/our-history",
 "CIPLA_90": "https://www.cipla.com/about-us/90-years-of-caring-for-life",
 "CIPLA_Q2": "https://www.cipla.com/sites/default/files/Cipla_Q2FY27-Press-Release.pdf",
 "CIPLA_IP": "https://www.cipla.com/sites/default/files/Q2-FY27-Investor-Presentation.pdf",
 "CIPLA_AR": "https://www.cipla.com/sites/default/files/Cipla-Annual-Report-FY2025-26.pdf",
 "MSF_2001": "https://www.msf.org/aids-triple-therapy-less-1-day",
 "BHAV18": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261218_F_0000.CSV",
 "MC_CIPLA": "https://www.moneycontrol.com/news/business/earnings/cipla-q2-results-net-profit-plunges-35-to-rs-878-crore-revenue-falls-2-4-yoy-14061203.html",
 "BS_CIPLA": "https://www.business-standard.com/companies/quarterly-results/cipla-q2-net-profit-falls-35-to-878-cr-as-us-business-weighs-on-sales-126102701381_1.html",
}

LINKS = {
 1: [("BHAV18","BSE's official bhavcopy for 18 December"),("CIPLA_HIST","Cipla's own history")],
 2: [("CIPLA_HIST","Cipla's own history"),("CIPLA_90","its 90-years account of the founding")],
 3: [("CIPLA_90","Cipla's 90-years page")],
 4: [("CIPLA_90","Cipla's 90-years page"),("CIPLA_HIST","its own history")],
 5: [("CIPLA_90","Cipla's 90-years page"),("CIPLA_IP","its September-quarter investor presentation")],
 6: [("CIPLA_90","Cipla's 90-years page")],
 7: [("CIPLA_90","Cipla's 90-years page")],
 8: [("MSF_2001","Medecins Sans Frontieres' release of 7 February 2001"),("CIPLA_90","Cipla's own account")],
 9: [("CIPLA_AR","Cipla's annual report for the year ended 31 March 2026, Ten-Year Highlights"),("CIPLA_Q2","its September-quarter release"),("CIPLA_IP","its investor presentation"),("MC_CIPLA","Moneycontrol's report of the quarter")],
 10: [("CIPLA_AR","Cipla's annual report"),("CIPLA_IP","its investor presentation"),("CIPLA_Q2","its September-quarter release")],
}

RAW = {}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr75-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur); n += 1; continue
    if cur is None: continue
    if n in RAW:
        sfx = RAW[n]
    else:
        pairs = LINKS.get(n, [])
        sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))

lr = {
 "title": "A dollar a day",
 "fact": ("A Slow Burn long read, Saturday 19 December 2026. Cipla closed at 1,589.80 rupees on Friday, up 4.46 per cent, in a week when pharmaceutical and healthcare indices gained nearly 5 per cent each. "
   "The company was founded on 17 August 1935 in a rented bungalow in Mumbai, and its ten-year record shows revenue from operations rising from 14,630 crore rupees in the year to March 2017 to 28,163 crore in the year to March 2026, while profit peaked at 5,273 crore in the year to March 2025 and fell to 3,879 crore in the year to March 2026."),
 "thumb": "photos/lr75-hero.jpg",
 "hero": {"img": "photos/lr75-hero.jpg",
          "alt": "Abstract plate: a wall of pale shelves above a dark floor, rendered as flat bands of colour",
          "caption": "Cipla's September quarter put One India at 48 per cent of revenue, North America at 22 per cent, Africa at 16 per cent and emerging markets and Europe at 13 per cent."},
 "groups": groups,
 "audio": {"full": "audio/lr75-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["75"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
