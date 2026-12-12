import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "WHARTON": "https://www.infosys.com/newsroom/press-releases/documents/2001/wharton-reflections-may01.pdf",
 "FOUNDERS": "https://www.infosys.com/about/management-profiles/founders.html",
 "FIFTYTWO": "https://fiftytwo.in/story/source-code/",
 "BT2006": "http://archives.digitaltoday.in/businesstoday/20060702/features2.html",
 "MC": "https://www.moneycontrol.com/news/business/nr-narayana-murthy-1991-reforms-impact-economic-liberalisation-infosys-7194741.html",
 "AR99": "https://www.infosys.com/investors/reports-filings/annual-report/annual/documents/infosys-ar-99.pdf",
 "ADR99": "https://www.infosys.com/newsroom/press-releases/Documents/1999/infy-adr.pdf",
 "FORBES": "https://www.forbes.com/1999/03/08/mu4.html",
 "Q2FY27": "https://www.infosys.com/investors/reports-filings/quarterly-results/2026-2027/q2/documents/ifrs-usd-press-release.pdf",
 "BL_GUID": "https://www.thehindubusinessline.com/info-tech/infosys-cuts-fy27-growth-guidance-to-12-amid-weak-demand-environment/article71616396.ece",
 "HISTORY": "https://www.infosys.com/about/history.html",
 "BHAV": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
 "CALL": "https://www.infosys.com/investors/reports-filings/quarterly-results/2026-2027/q2/documents/transcripts/press-conference.pdf",
 "BS_PX": "https://www.business-standard.com/markets/infosys-ltd-share-price-2806.html",
}

# source links appended to the paragraphs they support, in the paper's style
LINKS = [
 (1, " (the account of that lunch is in " + L(SRC["FIFTYTWO"], "FiftyTwo's 2021 history of the company") + ", which quotes Murthy; the offer itself is in " + L(SRC["MC"], "his 2021 interview with Moneycontrol") + ")."),
 (1, ""),
 (2, " (" + L(SRC["WHARTON"], "Murthy's 2001 Wharton address") + "; " + L(SRC["FOUNDERS"], "Infosys's list of its founders") + "; " + L(SRC["FIFTYTWO"], "FiftyTwo's account of the Patni years") + ")."),
 (3, " (" + L(SRC["FIFTYTWO"], "FiftyTwo's account") + "; " + L(SRC["BT2006"], "Business Today's 2006 oral history") + ")."),
 (4, " (" + L(SRC["BT2006"], "Business Today's 2006 oral history") + ", which quotes Dinesh and Gopalakrishnan) ."),
 (5, " (" + L(SRC["BT2006"], "Business Today's 2006 oral history") + "; " + L(SRC["FIFTYTWO"], "FiftyTwo's account") + ")."),
 (6, " (" + L(SRC["FIFTYTWO"], "FiftyTwo's account of the Texas Instruments link and the Software Technology Parks") + "; " + L(SRC["HISTORY"], "Infosys's own history") + ")."),
 (7, " (" + L(SRC["HISTORY"], "Infosys's own history") + "; " + L(SRC["FIFTYTWO"], "FiftyTwo's account") + ")."),
 (8, " (" + L(SRC["AR99"], "Infosys's 1999 annual report") + "; " + L(SRC["ADR99"], "the listing press release") + "; " + L(SRC["FORBES"], "Forbes' report of 8 March 1999") + ")."),
 (9, " (" + L(SRC["Q2FY27"], "Infosys's September-quarter release") + "; " + L(SRC["CALL"], "the transcript of its 23 October media conference call") + "; " + L(SRC["BL_GUID"], "The Hindu BusinessLine's report of the guidance cut") + "; " + L(SRC["BS_PX"], "Business Standard's market-capitalisation figure") + ")."),
 (10, " (" + L(SRC["BHAV"], "BSE's official bhavcopy") + "; " + L(SRC["BS_PX"], "Business Standard's market-capitalisation figure") + ")."),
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
for line in open("lr68-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("A Slow Burn long read, Saturday 12 December 2026. In January 1990 four of the seven founders of Infosys sat down to lunch at a restaurant in Jayanagar and turned down one million dollars for their shares, having spent the morning deciding whether to sell; a year earlier their joint venture had collapsed and the company had nearly wound up. "
        "The plan they wrote that year was to build a campus they could not afford and sell shares to the public, and the shares they refused to sell are now a company with revenue of 20.4 billion dollars that told its shareholders in October to expect growth of 1 to 2 per cent.")

lr = {
 "title": "The company that refused two crore",
 "fact": fact,
 "thumb": "photos/lr68-hero.jpg",
 "hero": {
   "img": "photos/lr68-hero.jpg",
   "alt": "Abstract plate: a small restaurant table with four chairs, a paper napkin and a glass of water, late-morning light through a window",
   "caption": "Infosys began in July 1981 in a small room in Bombay with seed capital of about two hundred and fifty dollars."
 },
 "groups": groups,
}

d = json.load(open("editions-src/longreads.json"))
d["68"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = 0
for g in groups:
    for b in g["blocks"]:
        words += len(re.sub(r"<[^>]+>", " ", b["html"]).split())
print("groups", len(groups), "words", words)
