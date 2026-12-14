import json, re

A = 'target="_blank" rel="noopener"'
def L(href, label):
    return '<a href="' + href + '" ' + A + '>' + label + '</a>'

SRC = {
 "LEGACY": "https://www.bharatforge.com/company/legacy",
 "CONCALL": "https://www.bharatforge.com/assets/pdf/reports/conference/Q2FY27-Earnings-Concall-Transcript.pdf",
 "PRESENT": "https://www.bharatforge.com/assets/pdf/investors/notice/SEIntimationInvestorPresentation_sd.pdf",
 "EMBRAER_PR": "https://www.bharatforge.com/assets/pdf/press-release/Press-Release-Bhrarat-Forge_Embraer-11th-May-2026.pdf",
 "EMBRAER": "https://www.embraer.com/media-center/?detail=26116&mediatype=NEWS",
 "WHARTON": "https://knowledge.wharton.upenn.edu/article/bharat-forge-pulls-ahead-of-indian-manufacturing-but-obstacles-lie-ahead/",
 "BT09": "https://www.businesstoday.in/magazine/features/story/baba-kalyanis-new-growth-engines-244798-2009-09-02",
 "ETHIST": "https://economictimes.indiatimes.com/bharat-forge-ltd/infocompanyhistory/companyid-13958.cms",
 "CNBC_DEF": "https://www.cnbctv18.com/market/earnings/bharat-forge-fy27-defence-growth-data-centre-ai-expansion-baba-kalyani-ws-l-19901001.htm",
 "BHAV": "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261211_F_0000.CSV",
}

# source links appended to the paragraphs they support, in the paper's style
LINKS = [
 (1, " (" + L(SRC["ETHIST"], "the company's incorporation chronology") + "; " + L(SRC["WHARTON"], "Wharton's 2007 case") + ")."),
 (2, " (" + L(SRC["BT09"], "Business Today's 2009 profile") + "; " + L(SRC["WHARTON"], "Wharton's 2007 case") + ")."),
 (3, " (" + L(SRC["WHARTON"], "Wharton's 2007 case, which carries Kalyani's own account of the export turn") + ")."),
 (4, " (" + L(SRC["WHARTON"], "Wharton's 2007 case") + "; " + L(SRC["LEGACY"], "the company's milestones") + ")."),
 (5, " (" + L(SRC["BT09"], "Business Today's 2009 profile") + ")."),
 (6, " (" + L(SRC["CONCALL"], "the September-quarter earnings call") + "; " + L(SRC["EMBRAER_PR"], "the Embraer release") + "; " + L(SRC["EMBRAER"], "Embraer's own announcement") + ")."),
 (7, " (" + L(SRC["CONCALL"], "the September-quarter earnings call") + "; " + L(SRC["PRESENT"], "the analyst presentation") + ")."),
 (8, " (" + L(SRC["BHAV"], "BSE's official bhavcopy for 11 December") + "; " + L(SRC["CONCALL"], "the earnings call") + ")."),
 (9, " (" + L(SRC["CONCALL"], "the earnings call") + "; " + L(SRC["LEGACY"], "the company's milestones") + ")."),
 (10, " (" + L(SRC["BHAV"], "BSE's bhavcopy for 11 December") + "; " + L(SRC["CONCALL"], "the earnings call") + ")."),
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
for line in open("lr70-draft.md", encoding="utf-8").read().split("\n"):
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

fact = ("A Slow Burn long read, Monday 14 December 2026. Bharat Forge was registered in 1961 to make crankshafts for irrigation pumps and bus engines, and in 1988 it spent two-thirds of a year's turnover on a German forging plant. A domestic slump in 1996 sent it abroad; by 2008 it was the world's second-largest forger, and the crisis quarter that followed pushed it out of auto parts and into artillery, aircraft landing gear and the semiconductor supply chain. It closed on Friday at 1,901.70 rupees, with September-quarter revenue up 21 per cent and its American business running a loss.")

lr = {
 "title": "The forge that bet the house",
 "fact": fact,
 "thumb": "photos/lr70-hero.jpg",
 "hero": {
   "img": "photos/lr70-hero.jpg",
   "alt": "Abstract plate: a forging press in a dim workshop, a glowing billet on the die and a finished machined part on a bench beside it, dust in a shaft of light",
   "caption": "Bharat Forge was registered on 19 June 1961 and set up its plant at Mundhwa, on the eastern edge of Pune."
 },
 "groups": groups,
}

d = json.load(open("editions-src/longreads.json"))
d["70"] = lr
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
words = 0
for g in groups:
    for b in g["blocks"]:
        words += len(re.sub(r"<[^>]+>", " ", b["html"]).split())
print("groups", len(groups), "words", words)
