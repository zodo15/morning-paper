import json, re
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'
SRC = {
 "COF_Q2": "https://news.coforge.com/newsroom/press-release/coforge-delivers-an-outstanding-performance-revenue-growth-536-yoy-raises-ebit-margin-guidance-for-the-year",
 "COF_FILING": "https://investors.coforge.com/hubfs/Q2FY26-27-Results.pdf",
 "COF_Q4": "https://investors.coforge.com/hubfs/Investor-Presentation-and-Factsheet-Q4FY26.pdf",
 "COF_ENCORA": "https://news.coforge.com/newsroom/press-release/coforge-announces-the-successful-closure-of-the-encora-acquisition",
 "COF_CIGNITI": "https://news.coforge.com/newsroom/press-release/coforge-successfully-closes-cigniti-acquisition",
 "COF_VOBIS": "https://news.coforge.com/newsroom/press-release/coforge-and-vobis-arc-announce-strategic-partnership-to-advance-enterprise-identity-security",
 "NDTV_BARING": "https://www.ndtvprofit.com/business/baring-pe-sells-coforge-stake-in-rs-7400-crore-transaction-10061674/amp/1",
 "VCC_RENAME": "https://www.vccircle.com/baring-pe-asia-controlled-niit-tech-to-be-renamed-coforge",
}
LINKS = {
 1: [("COF_ENCORA","the Encora closure release"),("COF_CIGNITI","the Cigniti closure release"),("COF_Q2","the Q2 FY27 results release")],
 2: [("NDTV_BARING","NDTV Profit's report of the exit"),("VCC_RENAME","VCCircle on the renaming")],
 3: [("COF_Q4","the Q4 FY26 investor presentation"),("COF_Q2","the Q2 FY27 release")],
 4: [("COF_CIGNITI","the Cigniti closure release"),("COF_ENCORA","the Encora closure release")],
 5: [("COF_Q2","the Q2 FY27 release")],
 6: [("COF_VOBIS","the Vobis ARC release")],
 7: [("NDTV_BARING","NDTV Profit's report")],
 8: [("COF_Q2","the Q2 FY27 release")],
 9: [("COF_Q2","the Q2 FY27 results release")],
 10: [("COF_Q2","the Q2 FY27 release"),("COF_Q4","the Q4 FY26 presentation")],
}
def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}
groups = []; cur = None; n = 0
for line in open("lr81-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "): continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}; groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))
lr = {
 "title": "The company that bought itself a new business",
 "fact": ("A Slow Burn long read, Friday 25 December 2026. Coforge, formerly NIIT Technologies, reported for the quarter to September 2026 revenue of 61,708 million rupees, or 652.2 million dollars, up 53.6 per cent in rupees and 40.1 per cent in dollars, with an operating margin of 16.0 per cent and profit after tax of 5,881 million rupees. "
   "For the year to March 2026 revenue was 1,870.3 million dollars, up 29.2 per cent, with an operating margin of 14.4 per cent. "
   "It closed the Encora acquisition on 23 April 2026 and the Cigniti Technologies acquisition on 30 April 2026; Baring Private Equity Asia, which bought 30 per cent of the company in 2019 at 1,394 rupees a share, completed its exit this year at 4,550 rupees."),
 "thumb": "photos/lr81-hero.jpg",
 "hero": {"img": "photos/lr81-hero.jpg",
          "alt": "Abstract plate: a staircase of pale blocks rising across deep blue bands",
          "caption": "Coforge was renamed in 2020 while owned by Baring Private Equity Asia, and spent four years turning a mid-tier services business into a growth company."},
 "groups": groups,
 "audio": {"full": "audio/lr81-full.mp3", "durations": {}, "times": {}},
}
lr['_closing'] = ' '.join(open('/tmp/lr81_closing.txt', encoding='utf-8').read().split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'
d = json.load(open("editions-src/longreads.json"))
d["81"] = lr
json.dump(d, open("editions-src/longreads.json","w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>"," ",b.get("html","")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
