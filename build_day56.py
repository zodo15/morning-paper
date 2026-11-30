#!/usr/bin/env python3
"""Build editions-src/day-56.json for Monday 30 November 2026, mirroring Ed55's 13-group shape (section pause in force)."""
import json, datetime

assert datetime.date(2026, 11, 30).strftime('%A') == 'Monday'

def p(html):
    return {"t": "p", "html": html}

def A(url, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)

A_OPEC = A('https://www.opec.org/pr-detail/628-29-november-2026.html', "OPEC's own statement")
A_CNBC = A('https://www.cnbc.com/2026/11/29/opec-oil-output-iran-war.html', "CNBC's report")
A_EFE = A('https://efe.com/english/latest-news/2026-11-29/spanish-conservatives-far-right-win-absolute-majority-in-snap-election/', "EFE's count")
A_BBCSP = A('https://www.bbc.com/news/live/ck1ew0l2dj6dt', "the BBC's live coverage")
A_EUR = A('https://www.euronews.com/2026/11/29/spains-popular-party-wins-election-secures-majority-with-far-right-vox', "Euronews's report")
A_IE = A('https://indianexpress.com/article/business/tata-sons-board-meeting-noel-tata-demands-rbi-listing-egm-n-chandrasekaran-10983397/', "The Indian Express's agenda report")
A_NDTV = A('https://www.ndtvprofit.com/business/tata-trust-vs-tata-trust-tata-sons-says-deferring-nov-30-meet-will-breach-dec-10-rbi-listing-deadline-12385449', "NDTV Profit's court report")
A_PIB = A('https://www.pib.gov.in/MediaInvitationShare.aspx?InvitationID=159438&lang=2&reg=48', "PIB's media invitation")
A_BBCAI = A('https://www.bbc.com/news/articles/cm15ekqvlezeo', "the BBC's report")
A_REUAI = A('https://www.reuters.com/5f374b32b07b/technology/openai-countersues-apple-stealing-trade-secrets-ft-reports-2026-11-27/', "Reuters' report")
A_KNU = A('https://cs.stanford.edu/~knuth/moratorium.html', "Knuth's own page")
A_ONGC = A('https://www.bseindia.com/xml-data/corpfiling/AttachLive/6204189a-5af8-4bca-b583-e9632526710a.pdf', "ONGC's exchange filing")
A_YES = A('https://nsearchives.nseindia.com/corporate/YESBANK_28112026204617_SE_Intimation_SPRXG_signed.pdf', "Yes Bank's exchange filing")
A_TMINT = A('https://nsearchives.nseindia.in/corporate/TURTLEMINT_28112026205436_Intimation_for_GST_Search_completion.pdf', "Turtlemint's exchange filing")
A_BSE = A('https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261127_F_0000.CSV', "BSE's official bhavcopy")
A_TV18 = A('https://www.cnbctv18.com/market/fiis-infuse-nearly-%E2%82%B917630-crore-in-4-days-even-as-nifty-snaps-four-week-rally-20043283.htm', "CNBC-TV18's provisional tally")
A_HBL = A('https://www.thehindubusinessline.com/markets/sensex-sheds-989-points-as-crude-rupee-end-four-week-nifty-rally/article71750532.ece', "Hindu BusinessLine's close report")
A_LAT = A('https://www.latimes.com/business/story/2026-11-27/stocks-jump-to-close-out-erratic-week-that-was-also-wall-streets-best-in-more-than-year', "the Los Angeles Times' close report")
A_RTHK = A('https://news.rthk.hk/rthk/en/component/k2/1879502-20261127.htm', "RTHK's close report")
A_KAB = A('https://en.kabutan.com/jp/news/n202611270807', "Kabutan's Tokyo close report")
A_YNA = A('https://en.yna.co.kr/view/AEN20261127004852320', "Yonhap's Seoul close report")
A_INV = A('https://www.investing.com/news/stock-market-news/european-stocks-extend-recovery-as-tech-miners-advance-5053129', "Investing.com's European close report")
A_OIL = A('https://www.cnbc.com/2026/11/29/opec-oil-output-iran-war.html', "CNBC's settlement report")
A_MORN = A('https://www.morningstar.com/news/dow-jones/202611274508/comex-gold-ends-the-week-353-higher-at-363960-data-talk', "Dow Jones' Comex settlement report")
A_ETW = A('https://economictimes.indiatimes.com/markets/stocks/news/market-wrap-bel-jsw-steel-shriram-finance-bajaj-auto-top-gainers-and-losers-on-nifty-and-sensex-on-friday/articleshow/136221692.cms', "the Economic Times market wrap")
A_MAHA = A('https://www.cnbctv18.com/market/mahanadi-coalfields-mcl-coal-india-subsidiary-listing-ipo-subscription-financials-production-offtake-dividends-share-price-20042647.htm', "CNBC-TV18's listing report")
A_TM = A('https://exchangecirculars.com/circulars/bse/2026/bse-2026-11-26-c041fb4df84358f2-bonus-issue-of-tech-mahindra-limited-scrip-code-532755/', "the BSE circular")
A_RBI = A('https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742', "the Reserve Bank's own policy statement")

groups = []

# 0 - The 5-minute lead route
groups.append({"heading": "The 5-minute lead route", "blocks": [
 p("The cartel that could not decide. OPEC+ ended Sunday's meeting without setting any 2027 production quotas, after Iraq held up the capacity review meant to guide them; current targets stay unchanged for now and the decision moves to June (%s; %s)." % (A_OPEC, A_CNBC)),
 p("Spain turns right. The conservative Popular Party won Sunday's snap election and, with the far-right Vox, holds an absolute majority; Prime Minister Pedro Sanchez conceded on the night, ending eight years in office (%s; %s)." % (A_EFE, A_BBCSP)),
 p("The Tata board meets today. Listing compliance, an extraordinary general meeting and fund infusions into four group companies are on the proposed agenda, after the Bombay High Court on Friday refused to defer the meeting (%s)." % A_IE),
 p("The GDP print lands today. The statistics ministry releases the July-September growth figure at a 4:30 PM press conference, alongside October industrial output (%s). April-June growth was 7.8%%." % A_PIB),
 p("OpenAI hits back at Apple. In a Friday countersuit, OpenAI accuses Apple of obtaining its trade secrets through a former employee and of pressuring shared suppliers; Apple calls the filing a distraction from its own July suit (%s)." % A_BBCAI),
 p("Knuth's moratorium. Donald Knuth will not read error reports submitted after 25 November until his errata lists are updated: LLM-assisted readers are filing faster than he can read, and most of it is repetition (%s)." % A_KNU),
 p("The fines file. Both exchanges fined ONGC for board-composition lapses the company says are the government's to fix; Yes Bank disclosed a new S&P rating that strips out government support; Turtlemint's GST search closed with tax, interest and penalty paid (%s; %s; %s)." % (A_ONGC, A_YES, A_TMINT)),
 p("No weekend session. Friday's closes stand as reported in yesterday's edition (%s). Today brings Mahanadi's second trading day, Tech Mahindra's 1:1 bonus record date, the GDP print and the Tata meeting. The long read is Tata Steel: the company that built a city, and the raise that built it." % A_HBL),
 p("The 5-minute lead route is first; sections carry the detail. The long read: a geologist's letter, a fortune raised in three weeks in 1907, a city renamed by a viceroy, an auction won at 608 pence, and the furnace that outgrew it all."),
]})

# 1 - Front page
groups.append({"heading": "Front page", "blocks": [
 p("No quotas, in the group's own words. Sunday's ministerial meeting endorsed the capacity assessment as the reference for 2027 baselines, but noted that some members asked for more time with the independent consultants, to conclude by the end of March 2027. Production levels for the next period will be decided at the 6 June 2027 meeting, or earlier if market conditions permit; the statement lists no quotas for next year, a departure from the group's practice (%s)." % A_OPEC),
 p("The hold-up, reported. Iraq challenged its assessed capacity of 4.9 million barrels a day as too low and has warned it may leave the group; Kazakhstan also disputes the findings. Algeria said current targets stay unchanged, with delegates pointing to the first quarter of 2027. Russia's Alexander Novak said about 4 million barrels a day, roughly 4%% of world demand, remains off the market through the disrupted Strait of Hormuz (%s)." % A_CNBC),
 p("Spain, the numbers. With 93.28%% of votes counted, EFE puts the Popular Party at 134 seats on 32.52%% of the vote, plus two for its Navarre ally UPN, and Vox at 52 seats on 16.03%%, up nineteen from 2023: 187 on the right against the 176 needed. The Socialists fall to 115; Podemos loses every seat; turnout was the highest since 1982, Euronews reported (%s; %s)." % (A_EFE, A_EUR)),
 p("The concession, and the caretaker. Sanchez called Alberto Nunez Feijoo to congratulate him, then told supporters it was a sad night for the country; his government stays on in a caretaker role until a new prime minister is invested (%s)." % A_EFE),
 p("The Tata agenda, as proposed. Today's board meeting is set to take up confirmation of the 17 September minutes, Noel Tata's letters of 28 September, 26 October, 29 October and 25 November, compliance with RBI letters of 11 September and 16 November on the upper-layer NBFC listing obligation, an EGM for the proposed IPO and the reappointment, the first-half performance review, and equity infusion into Air India, Agratas, Tejas Networks and Tata AIG. The agenda is proposed, not approved; the High Court's Friday order allows the meeting while keeping any decision subject to the proceedings, with the next hearing on 21 January 2027 (%s)." % A_IE),
 p("The deadline, as stated in court. Tata Sons told the High Court that deferring the meeting would breach the RBI's 10 December deadline for submitting a listing plan, and that an uninterrupted process could make it a listed company by the autumn of 2027; any listing needs shareholder approval, and the trusts hold 66%%. That date is the company's statement in court, not an RBI notice (%s)." % A_NDTV),
 p("OpenAI's counterclaim. Filed Friday in federal court in San Jose: Apple rehired a former OpenAI employee who sent dozens of internal documents to personal phone numbers and presented OpenAI's device plans to senior Apple staff at Apple's request, and Apple discouraged hardware suppliers from working on future OpenAI devices. OpenAI's line: it now appears stealing those documents may have been the employee's reason for joining (%s)." % (A_BBCAI)),
 p("Apple's original suit. Apple went first in July, suing OpenAI, two former Apple employees and io Products, the Jony Ive design startup OpenAI acquired last year for $6.5 billion, over what it called a pattern of theft of proprietary information. Apple's answer to the countersuit: a transparent attempt to distract from the substance of its case (%s; %s)." % (A_BBCAI, A_REUAI)),
 p("The moratorium, in Knuth's words. For more than fifty years he welcomed error reports on his books; now the rise of LLMs has increased the productivity of his readers so greatly that reports arrive faster than he can read them, and random sampling shows the vast majority of recent ones repeat issues already filed. Reports submitted after 25 November wait until updated errata lists are posted (%s)." % A_KNU),
]})

# 2 - Markets (Friday's verified prints, no weekend sessions)
groups.append({"heading": "Markets", "blocks": [
 p("US, Friday's half session (the week's last): S&P 500 7,297.49 (+1.6%%), Dow 50,774.94 (+1.2%%), Nasdaq 24,129.50 (+2.3%%). The S&P's 5.6%% weekly gain was its best since April 2025 (%s)." % A_LAT),
 p("Asia, Friday: Nikkei 58,711.11 (+2.11%%) (%s); Kospi 4,915.68 (+4.34%%) (%s); Hang Seng 22,694 (+2.1%%); Shanghai 3,606 (+3.73%%); Shenzhen Component 10,814 (+7.24%%) (%s)." % (A_KAB, A_YNA, A_RTHK)),
 p("India, Friday: Sensex 83,339.26 (-1.17%%), Nifty 25,607.20 (-1.07%%), Bank Nifty 63,040.90 (-0.78%%); the Nifty lost 0.75%% on the week, ending a four-week rally (%s; %s). Foreign investors made it nineteen straight buying sessions, +Rs 1,634.33 crore on Friday and about +Rs 17,630 crore across the week's four sessions; domestic institutions sold Rs 556.42 crore on Friday but bought Rs 6,332.90 crore on the week (%s)." % (A_HBL, A_BSE, A_TV18)),
 p("Europe, Friday: STOXX 600 643.85 (+1%%), up roughly 3%% on the week (%s)." % A_INV),
 p("Commodities, Friday: Brent $95.44 (-$1.13, +3%% on the week); WTI $83.08 (%s). Comex gold (December) $3,639.60, +$103.80 on Friday and +3.53%% on the week (%s). Sunday's quota-free OPEC+ outcome had no session to trade in before this paper printed." % (A_OIL, A_MORN)),
]})

# 3 - IPOs
groups.append({"heading": "IPOs", "blocks": [
 p("Mahanadi's second day. Friday's debut closed at Rs 132.60 against the Rs 136 issue price (open 133.15, high 137.85, low 130.70, 8,316,367 shares traded); the band was Rs 129 to 136 (%s; %s). Today's session is the first full one since the debut." % (A_BSE, A_MAHA)),
 p("The week's issues. Matangi Rubber's Rs 125.16 crore issue opens today and runs to 3 December at Rs 163 to 172 a share (Upstox). Swara Baby Products' issue of about Rs 800 crore opens 2 December at Rs 105 to 111; Monomark Engineering opens the same day (Moneycontrol's reports)."),
]})

# 4 - Top movers
groups.append({"heading": "Top movers - Friday's board stands", "blocks": [
 p("Friday's board stands. With no session since, Friday's verdicts remain the latest prints: HCL Technologies -2.81%% to 1,423.80, TCS -2.46%% to 2,575.00, Bajaj Auto -2.56%% to 10,562.00 and Shriram Finance -4.00%% to 924.50 led the fall; Bharat Electronics +1.56%% to 411.10 and JSW Steel +1.30%% to 1,322.00 led what rose (%s; %s)." % (A_BSE, A_ETW)),
 {"t": "chart", "svg": "MOVERS_CHART"},
 p("The paper's own names, also unchanged since Friday: Hindalco 923.75 (+0.95%%), ONGC 224.20 (+0.52%%), Kotak Mahindra Bank 500.05 (-1.76%%), Infosys 1,152.00 (-2.55%%), Voltas 1,191.00 (-2.54%%), Tech Mahindra 1,815.00 (-2.15%%), Asian Paints 2,532.25 (-0.42%%). All are BSE official closes (%s)." % A_BSE),
]})

# 5 - Corporate actions
groups.append({"heading": "Corporate actions", "blocks": [
 p("ONGC's fines. BSE and NSE each fined the company Rs 12,43,720 including GST, in notices dated 27 November, for board-composition, board-quorum and committee-composition lapses in the quarter ended 30 September. ONGC's reply, in its filing: the power to appoint directors, including independent ones, vests with the Government of India, which it has been pursuing; two of the four committees cited have been compliant since 19 August (%s)." % A_ONGC),
 p("Yes Bank's new rating, and Turtlemint's closure. S&P assigned the bank a long-term BB+rxg and short-term Brxg under a new rating category that excludes extraordinary government support; the bank's issuer ratings are unaffected and it is one of seven Indian banks covered (%s). Turtlemint told the exchanges the GST department's search at its insurance-broking subsidiary, opened 23 November, completed on 27 November; the subsidiary voluntarily deposited the tax, interest and penalty through Form GST DRC-03 (%s)." % (A_YES, A_TMINT)),
]})

# 6 - Finance Goldmine
groups.append({"heading": "Finance Goldmine", "blocks": [
 p("Term of the day: rating excluding government support. An RXG rates a bank's creditworthiness assuming no rescue arrives. S&P's new series strips out the uplift a bank might get from a government standing behind it, which is why the same bank can carry a higher issuer rating and a lower RXG at the same time (%s)." % A_YES),
 p("Why a steel-era holding company answers to a banking rule. Tata Sons is classified as an upper-layer non-banking financial company, a category the Reserve Bank uses for NBFCs whose size and reach can transmit stress. Upper-layer classification carries a listing obligation; the letters of 11 September and 16 November on today's board agenda reiterate it (%s)." % A_IE),
 p("Where the rate stands. At its 5 to 7 October meeting the Monetary Policy Committee voted unanimously to raise the repo rate by 25 basis points to 5.50%% and moved its stance to calibrated tightening. The next decision lands Friday (%s)." % A_RBI),
]})

# 7 - AI Race
groups.append({"heading": "AI Race", "blocks": [
 p("The accusation and the counter-accusation. OpenAI's Friday countersuit says Apple's hire of a short-tenured OpenAI employee was an information raid: dozens of documents to personal phones, OpenAI's hardware roadmap presented to senior Apple staff, and pressure on shared suppliers to stay away from future OpenAI devices. Apple's July suit says the theft ran the other way: at least two long-time Apple employees emailed themselves internal information on their way to OpenAI (%s)." % A_BBCAI),
 p("Why the fight is not really about papers. OpenAI is building AI-enabled personal devices with the io Products team it bought for $6.5 billion; the countersuit says those devices could outcompete Apple on its own turf. Trade-secret cases are where platform owners and device challengers now meet (%s; %s)." % (A_BBCAI, A_REUAI)),
 p("A quieter signal from Palo Alto. Donald Knuth's one-man errata operation is an unusual casualty of the agent era: readers running LLMs over his books generate candidate errors faster than the 88-year-old can verify them, and most candidates duplicate ones already filed. His response is a queue discipline, not a complaint: reports after 25 November wait until the known-error lists catch up (%s)." % A_KNU),
]})

# 8 - One concept
groups.append({"heading": "One concept: the casting vote", "blocks": [
 p("When a board or a house splits evenly, someone holds a second vote. That tie-breaker is the casting vote, and it usually sits with the chair. Its power is dormant until the exact moment the room divides, which is why rules around it matter more than its daily use. The Tata Trusts' case in the Bombay High Court turns on precisely this: whether the chairman's casting vote at the 17 September Tata Sons meeting could pass resolutions, including his own reappointment, when the Articles require an affirmative vote of a majority of trust-nominated directors. The court has allowed the meetings to proceed while it examines the question; whatever it settles will outlive this dispute, because every board with an even split and a contested chair runs on the same hinge (%s; %s)." % (A_NDTV, A_IE)),
]})

# 9 - Setup board
groups.append({"heading": "Setup board", "blocks": [
 p("No session, no change. Friday's four open lines carried through the weekend untouched: Kotak's trigger holds a twenty-fourth session, ONGC's coil floor a twelfth, JSW Steel's target untested, and Hindalco's hold above 911-912 runs to a third session if it survives today. Mahanadi's debut below issue adds no line to the board; the print is stated without inference."),
 p("Today is heavy. A 4:30 PM GDP print, the Tata Sons meeting, Tech Mahindra's bonus record date and Mahanadi's second session land in one day. Cash-only swing setups under Rs 1,500 a share; research, not advice."),
 {"t": "chart", "svg": "OPENLINES_CHART"},
 {"t": "chart", "svg": "ONGC_RANGE"},
]})

# 10 - How the board scores (verbatim rules)
d55 = json.load(open('editions-src/day-55.json'))['edition']
groups.append(d55['groups'][10])

# 11 - The week ahead
groups.append({"heading": "The week ahead", "blocks": [
 {"t": "rows", "items": [
  {"n": "1", "title": "Mon 30 Nov", "detail": "Tata Sons board meeting, its decisions subject to the High Court proceedings, next hearing 21 January 2027. July-September GDP and October industrial output at the statistics ministry's 4:30 PM press conference. Tech Mahindra's 1:1 bonus record date. Mahanadi's second trading day. Matangi Rubber's issue opens."},
  {"n": "2", "title": "Tue 1 Dec", "detail": "Character.AI's platform and chat records go to auction, which a coalition of 42 state attorneys general has asked the court to block. Matangi Rubber's issue continues."},
  {"n": "3", "title": "Wed 2 Dec", "detail": "Swara Baby Products and Monomark Engineering open."},
  {"n": "4", "title": "Thu 3 to Fri 4 Dec", "detail": "Matangi's issue closes Thursday. The Reserve Bank's rate decision lands Friday, with the repo rate at 5.50% since the October rise. US jobs data comes Friday."},
 ]},
]})

# 12 - Notes on this edition
groups.append({"heading": "Notes on this edition", "blocks": [
 {"t": "bullets", "items": [
  "Sources read for this edition: OPEC's own press statement, CNBC on the OPEC+ hold-up, EFE and the BBC for Spain's count and concession, Euronews for turnout, The Indian Express for the Tata Sons agenda, NDTV Profit for the court hearing, PIB's invitation for the GDP print, the BBC and Reuters for OpenAI v Apple, Donald Knuth's own page for the moratorium, ONGC's, Yes Bank's and Turtlemint's exchange filings, BSE's official bhavcopy for Friday's prints, CNBC-TV18 for the week's flows, and the Reserve Bank's October policy statement.",
  "Spain's seat counts are EFE's figures with 93.28% of votes counted; the BBC reported the concession. The Tata agenda is the proposed agenda as reported; the 10 December date is Tata Sons' statement in court, not an RBI notice. No forecasts are printed for the GDP release or the rate decision.",
  "Friday's market figures repeat Sunday's verified prints because no session has run since. This paper reports and explains; it does not predict.",
 ]},
 {"t": "closing", "text": "See you tomorrow."},
]})

# splice the reusable charts verbatim from day-55 (Friday closes unchanged)
for b in d55['groups'][4]['blocks']:
    if b['t'] == 'chart':
        groups[4]['blocks'][1]['svg'] = b['svg']
charts9 = [b for b in d55['groups'][9]['blocks'] if b['t'] == 'chart']
groups[9]['blocks'][2]['svg'] = charts9[0]['svg']
groups[9]['blocks'][3]['svg'] = charts9[1]['svg']

edition = {
 "fact": "Edition 56. Monday 30 November 2026. This edition runs WORDCOUNT words. OPEC+ ended Sunday's meeting without 2027 quotas after Iraq held up the capacity review; Spain's Popular Party won and, with Vox, holds an absolute majority as Pedro Sanchez conceded; the Tata Sons board meets today on the proposed listing agenda; the July-September GDP print lands at 4:30 PM; and OpenAI has countersued Apple. The long read: Tata Steel, the company that built a city.",
 "intro": "The 5-minute lead route is first; sections carry the detail. The long read: a geologist's letter, a fortune raised in three weeks in 1907, a city renamed by a viceroy, an auction won at 608 pence, and the furnace that outgrew it all.",
 "groups": groups,
}

out = {"day": 56, "meta": {"date": "Monday 30 November 2026", "short": "Mon 30 Nov", "longread": "55"}, "edition": edition}
json.dump(out, open('editions-src/day-56.json', 'w'), ensure_ascii=False, indent=1)
print('day-56.json written,', sum(len(g['blocks']) for g in groups), 'blocks')
