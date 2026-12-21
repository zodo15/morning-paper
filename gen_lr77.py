import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "IDBI_HIST": "https://www.idbi.bank.in/pdf/BriefHistoryofIDBI.pdf",
 "PIB_IDBI": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2323318&lang=1&reg=3",
 "IDBI_PRES": "https://www.idbi.bank.in/pdf/Analyst_Mar-2026.pdf",
 "IDBI_Q2": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/d757fc33-0da5-47e2-9401-2f47fb66adc3.pdf",
 "BS_DISINV": "https://www.business-standard.com/economy/news/psu-disinvestment-hits-8-year-high-at-60-262-crore-idbi-bank-sale-leads-126122000131_1.html",
 "HINDU_IDBI": "https://www.thehindu.com/business/Industry/cabinet-approves-fairfaxs-52878-cr-bid-for-idbi-bank-largest-fdi-ever-in-indias-financial-sector/article71583489.ece",
 "DIPAM": "https://www.moneycontrol.com/news/business/markets/idbi-bank-disinvestment-enters-crucial-stage-as-rbi-examines-fairfax-says-dipam-secretary-chawla-14089847.html",
}

LINKS = {
 1: [("BS_DISINV","PTI, carried by Business Standard"),("PIB_IDBI","the government's press release of 14 October 2026"),("HINDU_IDBI","The Hindu")],
 2: [("IDBI_HIST","IDBI Bank's own note on its constitution")],
 3: [("IDBI_HIST","IDBI Bank's own note on the repeal and the merger")],
 4: [("PIB_IDBI","the government's press release of 14 October 2026")],
 5: [("PIB_IDBI","the government's press release of 14 October 2026"),("IDBI_PRES","IDBI Bank's investors' presentation")],
 6: [("IDBI_PRES","IDBI Bank's investors' presentation")],
 7: [("IDBI_Q2","the bank's press release on the quarter ended 30 September 2026")],
 8: [("BS_DISINV","PTI, carried by Business Standard"),("HINDU_IDBI","The Hindu"),("DIPAM","DIPAM's November comments")],
 9: [("BS_DISINV","PTI, carried by Business Standard")],
}
RAW = {}
RAW = {}

RAW = {}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr77-draft.md", encoding="utf-8").read().split("\n"):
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
 "title": "The bank the state is selling at the moment it works",
 "fact": ("A Slow Burn long read, Monday 21 December 2026. In October the Cabinet approved the sale of 60.72 per cent of IDBI Bank, held by the government and LIC, to a subsidiary of Canada's Fairfax Financial Holdings for 52,878 crore rupees, subject to Reserve Bank and statutory approvals and expected to close by March 2027. "
   "The bank was constituted under an Act of Parliament in 1964 as an industrial development finance institution, converted into a commercial bank in 2004, put into the Reserve Bank's corrective framework on 5 May 2017 and released from it on 10 March 2021. For the year ended 31 March 2026 it reported a profit after tax of 9,513 crore rupees, a gross non-performing asset ratio of 2.32 per cent and capital adequacy of 26.65 per cent."),
 "thumb": "photos/lr77-hero.jpg",
 "hero": {"img": "photos/lr77-hero.jpg",
          "alt": "Abstract plate: a pale block of light widening across a dark grid, rendered as flat bands of colour",
          "caption": "IDBI was constituted under the Industrial Development Bank of India Act 1964 and served as a development finance institution for forty years before its conversion into a bank."},
 "groups": groups,
 "audio": {"full": "audio/lr77-full.mp3", "durations": {}, "times": {}},
}

d = json.load(open("editions-src/longreads.json"))
d["77"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
