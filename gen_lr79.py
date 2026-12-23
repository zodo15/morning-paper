import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "BL_CLOSE79": "https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-22nd-december-2026/article71842764.ece",
 "MS_OIL79": "https://www.morningstar.com/news/dow-jones/202612224803/front-month-ice-brent-crude-rose-363-to-settle-at-9390-data-talk",
 "BS_CAB19": "https://www.business-standard.com/article/news-cm/cabinet-approves-strategic-disinvestment-of-cpses-119112100273_1.html",
 "IE_CAB19": "https://indianexpress.com/article/business/companies/cabinet-disinvestment-bpcl-shipping-corporation-psu-nirmala-sitharaman-6129152/",
 "BSE_FY26": "https://www.bseindia.com/xml-data/corpfiling/AttachHis/05ad3867-54a1-4e80-860a-23ba53104864.pdf",
 "FORTUNE_Q1": "https://www.fortuneindia.com/business-news/shipping-corporation-of-india-q1-profit-jumps-75-to-620-crore-as-freight-rates-operational-performance-lift-earnings/152608",
 "ET_HALT": "https://infra.economictimes.indiatimes.com/news/ports-shipping/indian-government-halts-privatisation-of-shipping-corporation-and-concor-to-enhance-national-shipping-capacity/130016047",
 "BS_JUNE": "https://www.business-standard.com/companies/news/shipmin-may-seek-reversal-of-2019-cabinet-nod-for-sci-divestment-126061100887_1.html",
 "VESSELS": "https://vessels.news/articles/1-billion-vlgc-tender-rewritten-sci-led-oil-shipping-jv-nears-collapse",
}

LINKS = {
 1: [("BL_CLOSE79","BusinessLine's closing file"),("MS_OIL79","the Dow Jones settle report")],
 2: [],
 3: [("BS_CAB19","Business Standard's report of 21 November 2019"),("IE_CAB19","The Indian Express's report")],
 4: [],
 5: [("BSE_FY26","the company's audited results for FY26"),("FORTUNE_Q1","Fortune India on the first quarter")],
 6: [("ET_HALT","the Economic Times Infra report of April 2026"),("BS_JUNE","Business Standard's report of June 2026")],
 7: [("VESSELS","vessels.news on 15 December")],
 8: [],
 9: [("VESSELS","the same trade report"),("BSE_FY26","the company's own results filing")],
 10: [],
}

def link_para(text, suffix):
    text = text.strip()
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr79-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur); n += 1; continue
    if cur is None: continue
    pairs = LINKS.get(n, [])
    sfx = (" (" + "; ".join(L(SRC[h], l) for h, l in pairs) + ").") if pairs else ""
    cur["blocks"].append(link_para(line, sfx))

lr = {
 "title": "The ship that was sold and then wasn't",
 "fact": ("A Slow Burn long read, Wednesday 23 December 2026. The Shipping Corporation of India, created in 1961, was approved for strategic sale by the Union Cabinet on 21 November 2019 together with four other central public sector enterprises, with the government's 63.75 per cent stake and management control to go to a strategic buyer. "
   "For the year ended 31 March 2026 it reported standalone profit before tax of 1,395.89 crore rupees against 822.45 crore the year before, and recommended a dividend of one rupee per share; in the first quarter of the current year profit rose 75 per cent to 620 crore rupees. "
   "In April 2026 the government halted the privatisation to enhance national shipping capacity, and in June the Shipping Ministry was reported to be seeking a reversal of the 2019 Cabinet decision. On Tuesday the stock rose 12.91 per cent to 233.00 rupees."),
 "thumb": "photos/lr79-hero.jpg",
 "hero": {"img": "photos/lr79-hero.jpg",
          "alt": "Abstract plate: pale horizontal bands above a dark field, with a single narrow bar breaking the line",
          "caption": "The Shipping Corporation of India was assembled in 1961 from private shipping lines and has carried the cargo the market would not, for six decades."},
 "groups": groups,
 "audio": {"full": "audio/lr79-full.mp3", "durations": {}, "times": {}},
}
lr['_closing'] = ' '.join(open('/tmp/lr79_closing.txt', encoding='utf-8').read().split())
lr['_intro'] = 'Ten chapters: ' + ', '.join(re.sub(r'^\d+\.\s*', '', x['heading']) for x in groups[:-1]) + ', and ' + re.sub(r'^\d+\.\s*', '', groups[-1]['heading']).lower() + '.'

d = json.load(open("editions-src/longreads.json"))
d["79"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(re.sub(r"<[^>]+>", " ", b.get("html", "")).split()) for g in groups for b in g["blocks"])
print("chapters", len(groups), "words", words)
for g in groups: print("  ", g["heading"], len(g["blocks"]))
