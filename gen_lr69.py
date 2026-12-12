import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "FAQ": "https://www.wipro.com/investors/faqs/",
 "REDIFF": "https://www.rediff.com/business/report/premji/20060915.htm",
 "IISC": "https://connect.iisc.ac.in/2019/12/the-birth-of-wipros-computer-systems-business/",
 "Q2": "https://www.wipro.com/content/dam/nexus/en/investor/quarterly-results/2026-2027/q2fy27/press-release-q2fy27.pdf",
 "FORBES19": "https://www.forbes.com/sites/naazneenkarmali/2019/03/13/indian-billionaire-azim-premjis-donation-to-his-charitable-foundation-rises-to-21-billion/",
 "BL19": "https://www.thehindubusinessline.com/info-tech/azim-premji-earmarks-52750-cr-to-philanthropy/article26521383.ece",
 "MINT_TRUST": "https://www.livemint.com/companies/news/azim-premji-trusts-get-a-share-of-his-wealth-but-not-voting-rights-1552935688818.html",
 "SUCC": "https://www.wipro.com/newsroom/press-releases/2019/wipro-limited-appoints-rishad-premji-as-executive-chairman/",
 "REUT_RETIRE": "https://www.reuters.com/article/technology/wipro-founder-azim-premji-to-retire-by-end-july-idUSL4N23D2LW/",
 "NYSE": "https://www.cnbctv18.com/business/companies/backstory-wipros-turn-of-the-century-listing-on-nyse-12650002.htm",
 "BT_PROFILE": "https://www.wipro.com/content/dam/nexus/en/newsroom/win/2019/business-today-the-visionary.pdf",
 "BHAV": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
}

# source links appended to the paragraphs they support, in the paper's style
LINKS = [
 (1, " (the exchange is in Premji's own telling, " + L(SRC["REDIFF"], "his 2006 Forbes interview as published by Rediff") + "; the company's incorporation and its first business are in " + L(SRC["FAQ"], "Wipro's own investor FAQ") + ")."),
 (2, " (" + L(SRC["FAQ"], "Wipro's investor FAQ") + ")."),
 (3, " (" + L(SRC["REDIFF"], "Premji's account") + ")."),
 (4, " (" + L(SRC["REDIFF"], "Premji's account") + "; " + L(SRC["BT_PROFILE"], "Business Today's 2019 profile, hosted by Wipro") + ")."),
 (5, " (" + L(SRC["REDIFF"], "Premji's account of 1977") + "; " + L(SRC["IISC"], "the IISc account of the Series-86") + ")."),
 (6, " (" + L(SRC["IISC"], "the IISc account, which quotes Premji's 2019 convocation address") + ")."),
 (7, " (" + L(SRC["BT_PROFILE"], "Business Today's 2019 profile, hosted by Wipro") + ")."),
 (8, " (" + L(SRC["NYSE"], "CNBC-TV18's account of the listing") + "; " + L(SRC["FORBES19"], "Forbes' report of March 2019") + "; " + L(SRC["BL19"], "The Hindu BusinessLine's") + "; " + L(SRC["MINT_TRUST"], "Livemint on the voting rights") + ")."),
 (9, " (" + L(SRC["SUCC"], "Wipro's release of 6 June 2019") + "; " + L(SRC["REUT_RETIRE"], "Reuters on the retirement") + ")."),
 (10, " (" + L(SRC["Q2"], "the September-quarter release") + "; " + L(SRC["BHAV"], "BSE's official bhavcopy") + ")."),
]

def para(text, n=None):
    text = text.strip()
    text = text.replace("&", "&amp;")
    return {"t": "p", "html": text}

def link_para(text, suffix):
    text = text.strip()
    # escape ampersands outside tags
    text = re.sub(r"&(?![a-zA-Z]+;|#\d+;)", "&amp;", text)
    return {"t": "p", "html": text + suffix}

groups = []
cur = None
n = 0
for line in open("lr69-draft.md", encoding="utf-8").read().split("\n"):
    line = line.rstrip()
    if not line.strip() or line.startswith("# "):
        continue
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "blocks": []}
        groups.append(cur)
        n += 1
        continue
    if cur is None:
        continue
    suffix = dict(LINKS).get(n, "")
    cur["blocks"].append(link_para(line, suffix))

fact = ("A Slow Burn long read, Sunday 13 December 2026. In 1966 a 21-year-old at Stanford came home to run his father's hydrogenated-oil business, and at one of his first annual meetings a shareholder told him to resign because the company was too complex for him. "
        "Eleven years later, after IBM left India and Wipro built a minicomputer with the Indian Institute of Science, that company began to become a software firm. It closed on Friday at 197.50 rupees, with its services revenue flat in constant currency and its bookings down 22.9 per cent in a quarter.")

lr = {
 "title": "The oil that became a computer",
 "fact": fact,
 "thumb": "photos/lr69-hero.jpg",
 "hero": {
   "img": "photos/lr69-hero.jpg",
   "alt": "Abstract plate: a tin of cooking fat on a factory bench beside a small grey minicomputer, dust and warm light",
   "caption": "Wipro was incorporated in December 1945 as Western India Vegetable Products, a hydrogenated-oil business in Amalner."
 },
 "groups": groups,
}

d = json.load(open("editions-src/longreads.json"))
d["69"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = 0
for g in groups:
    for b in g["blocks"]:
        words += len(re.sub(r"<[^>]+>", " ", b["html"]).split())
print("groups", len(groups), "words", words)
