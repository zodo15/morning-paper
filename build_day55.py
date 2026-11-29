#!/usr/bin/env python3
"""Build editions-src/day-55.json for Sunday 29 November 2026, mirroring Ed54's 13-group shape (section pause in force)."""
import json, datetime

for y, m, dd, wd in [(2026, 11, 28, 'Saturday'), (2026, 11, 29, 'Sunday'), (2026, 11, 30, 'Monday'),
                     (2026, 12, 1, 'Tuesday'), (2026, 12, 2, 'Wednesday'), (2026, 12, 4, 'Friday')]:
    assert datetime.date(y, m, dd).strftime('%A') == wd, (y, m, dd)

def p(html):
    return {"t": "p", "html": html}

def A(url, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)

A_BLBPCL = A('https://www.thehindubusinessline.com/companies/bpcl-approves-127-lakh-crore-andhra-refinery-targets-july-2032-for-commercial-operations/article71754048.ece', "Hindu BusinessLine's report on the filing")
A_HINBPCL = A('https://www.thehindu.com/business/Industry/bpcl-approves-127-lakh-crore-refinery-and-petrochemical-project-in-andhra-pradesh/article71755031.ece', "The Hindu's report")
A_IE = A('https://indianexpress.com/article/business/ministry-of-finance-monthly-economic-review-november-2026-growth-resilient-inflation-risks-west-asia-el-nino-gdp-10982724/', "The Indian Express's report on the review")
A_BT = A('https://www.businesstoday.in/india/story/domestic-economic-activity-is-expected-to-sustain-its-momentum-into-q3-fy27-finance-ministry-570068-2026-11-28', "Business Today's report")
A_TC = A('https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/', "TechCrunch's report")
A_THH = A('https://www.thehindu.com/business/Industry/tata-sonsnov-30board-meeting-likely-to-be-a-cake-walk-as-noel-to-be-lone-dissenter/article71755318.ece', "The Hindu's curtain-raiser")
A_HT = A('https://www.hindustantimes.com/business/tata-sons-adds-six-month-ipo-timeline-to-board-meet-agenda-101795654777767.html', "Hindustan Times reported")
A_PIB = A('https://www.pib.gov.in/MediaInvitationShare.aspx?InvitationID=159438&lang=2&reg=48', "PIB's media invitation")
A_RBI = A('https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742', "the Reserve Bank's own policy statement")
A_MC = A('https://www.moneycontrol.com/news/business/economy/moneycontrol-poll-gdp-growth-likely-to-ease-to-7-6-in-q2-most-economists-expect-policy-rate-at-6-by-march-2027-14090163.html', "Moneycontrol's poll of 22 economists")
A_II = A('https://www.iranintl.com/en/202611289527', "Reuters' report")
A_GUARD = A('https://www.theguardian.com/world/2026/nov/28/spain-vote-election-could-far-right-power-first-time-franco', "The Guardian's preview")
A_REUT = A('https://www.reuters.com/3fec1b0a85a0/world/europe/spains-snap-election-why-it-matters-who-might-win-2026-11-26/', "Reuters' explainer")
A_BSE = A('https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261127_F_0000.CSV', "BSE's official bhavcopy")
A_MAHA = A('https://www.cnbctv18.com/market/mahanadi-coalfields-mcl-coal-india-subsidiary-listing-ipo-subscription-financials-production-offtake-dividends-share-price-20042647.htm', "CNBC-TV18's listing report")
A_HBL = A('https://www.thehindubusinessline.com/markets/sensex-sheds-989-points-as-crude-rupee-end-four-week-nifty-rally/article71750532.ece', "Hindu BusinessLine's close report")
A_TV18 = A('https://www.cnbctv18.com/market/fiis-infuse-nearly-%E2%82%B917630-crore-in-4-days-even-as-nifty-snaps-four-week-rally-20043283.htm', "CNBC-TV18's provisional tally")
A_LAT = A('https://www.latimes.com/business/story/2026-11-27/stocks-jump-to-close-out-erratic-week-that-was-also-wall-streets-best-in-more-than-year', "the Los Angeles Times' close report")
A_RTHK = A('https://news.rthk.hk/rthk/en/component/k2/1879502-20261127.htm', "RTHK's close report")
A_KAB = A('https://en.kabutan.com/jp/news/n202611270807', "Kabutan's Tokyo close report")
A_YNA = A('https://en.yna.co.kr/view/AEN20261127004852320', "Yonhap's Seoul close report")
A_INV = A('https://www.investing.com/news/stock-market-news/european-stocks-extend-recovery-as-tech-miners-advance-5053129', "Investing.com's European close report")
A_CNA = A('https://www.channelnewsasia.com/business/oil-notches-first-weekly-gain-in-november-supply-fears-6586546', "Reuters' settlement report")
A_MORN = A('https://www.morningstar.com/news/dow-jones/202611274508/comex-gold-ends-the-week-353-higher-at-363960-data-talk', "Dow Jones' Comex settlement report")
A_ETW = A('https://economictimes.indiatimes.com/markets/stocks/news/market-wrap-bel-jsw-steel-shriram-finance-bajaj-auto-top-gainers-and-losers-on-nifty-and-sensex-on-friday/articleshow/136221692.cms', "the Economic Times market wrap")
A_TM = A('https://exchangecirculars.com/circulars/bse/2026/bse-2026-11-26-c041fb4df84358f2-bonus-issue-of-tech-mahindra-limited-scrip-code-532755/', "the BSE circular")
A_CAPRI = A('https://www.thehindubusinessline.com/money-and-banking/capri-global-finances-board-approves-proposal-for-making-200-cr-investment-in-housing-arm-via-rights-issue/article71754856.ece', "Hindu BusinessLine's report")
A_UPS = A('https://upstox.com/news/market-news/ipo/matangi-rubber-ipo-opens-dec-1-check-price-band-lot-size-and-key-dates/article-203857/', "Upstox")
A_MCSW = A('https://www.moneycontrol.com/news/business/ipo/diaper-maker-swara-baby-products-to-open-rs-800-crore-ipo-on-dec-2-sets-price-band-at-rs-105-111-14089909.html', "Moneycontrol's report on Swara Baby Products")
A_MCMO = A('https://www.moneycontrol.com/news/business/ipo/monomark-engineering-sets-ipo-price-band-at-rs-60-65-rs-175-5-crore-issue-to-open-on-december-2-14088405.html', "Moneycontrol's report on Monomark Engineering")
A_CAI = A('https://oag.ca.gov/news/press-releases/attorney-general-bonta-opposes-asset-sale-characterai-amid-child-safety-concerns', "the California Attorney General's release")
A_ORDOJ = A('https://www.doj.state.or.us/media-home/news-media-releases/ag-rayfield-takes-legal-action-against-grok-for-failing-to-block-child-exploitation/', "the Oregon Department of Justice's release")
A_VAOAG = A('https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform', "the Virginia Attorney General's release")
A_TF = A('https://www.taylorfrancis.com/chapters/edit/10.4324/9780203629130-5/social-structure-organizations-arthur-stinchcombe', "Arthur Stinchcombe's 1965 chapter")
A_HBS = A('https://www.hbs.edu/ris/Publication%20Files/Imprinting2013_d39bb540-95ab-49c2-b6ce-cfa069ced663.pdf', "the Harvard Business School working paper on imprinting")
A_CM = A('https://www.capitalmarket.com/markets/news/live-news/week-ahead-rbi-decision-us-jobs-data-in-focus/1752383', "Capital Market's week-ahead note")
A_COAL = A('https://www.coalindia.in/about-us/', "Coal India's own site")
A_BL_OFS = A('https://www.thehindubusinessline.com/companies/coal-india-fy26-profit-falls-production-dips-government-to-sell-2-stake/article71025887.ece', "Hindu BusinessLine's report")

lead = [
 p("BPCL's biggest bet. The Bharat Petroleum board on Saturday approved a greenfield refinery and petrochemical complex at Ramayapatnam in Andhra Pradesh at an estimated cost of Rs 1,26,656 crore, with commercial operation targeted for July 2032 (" + A_BLBPCL + "). It is one of the largest single capital commitments an Indian state-owned company has made."),
 p("The finance ministry's November report card. Its Monthly Economic Review, released on Saturday, says high-frequency indicators point to continued expansion with momentum carrying into the October-December quarter, and warns of upside risks to inflation from the West Asia conflict, an exceptionally strong El Nino, and festive and wedding-season demand (" + A_IE + ")."),
 p("A foreign-investment warning inside it. India recorded net foreign direct investment outflows of $4.95 billion in September, the worst showing in at least 15 years, according to Reserve Bank data cited in the same reports (" + A_IE + "). The rupee, meanwhile, touched an eight-month high last week."),
 p("Anthropic says no. After days of viral accusations that its Claude models deliberately undermine certain work, a member of Anthropic's communications team wrote on record: \"Claude has not been trained to sabotage work\" (" + A_TC + ")."),
 p("The Tata board meets tomorrow. Monday's Tata Sons board meeting goes ahead after the Bombay High Court refused the trusts' interim relief on Friday; the company has filed caveats in both the High Court and the Supreme Court, and the agenda includes a vote on listing the holding company (" + A_THH + "). Whatever the board decides remains subject to the court's final orders, due in January 2027."),
 p("The GDP print lands tomorrow. The statistics ministry releases the July-September growth figure at a 4:30 PM press conference, alongside October industrial output (" + A_PIB + "). The Reserve Bank's own projection for the quarter is 7.2%, after 7.8% in April-June (" + A_RBI + ")."),
 p("OPEC+ meets today. Reuters reports the group has agreed in principle to keep its first-quarter 2027 production targets unchanged; that is an expectation reported ahead of the meeting, not a decision (" + A_II + ")."),
 p("Spain votes today. The snap election could put the far right in power for the first time since Franco, per " + A_GUARD + "; results come after this paper's print time."),
 p("No session today. Saturday and Sunday bring no Indian or American trading; Friday's closes stand as reported yesterday (" + A_HBL + "). The next session is Monday, and the long read is Coal India: the 937 nationalised mines that became the world's largest coal producer - and, on Friday, the parent of the market's newest listing."),
]

front = [
 p("The refinery, itemised. Saturday's approval covers a 9 million-tonne-a-year refinery and a 1.5 million-tonne mixed-feed ethylene cracker with a petrochemical intensity of about 34%, a combined throughput of 10.5 million tonnes, built through a wholly owned subsidiary at a gross capital cost of Rs 1,26,656 crore, with a plus-or-minus 20% estimate band (" + A_BLBPCL + "). BPCL's existing capacity is 35.3 million tonnes a year, running at 116.6% utilisation in 2025-26. The filing says the project is meant to address the company's widening deficit in transport fuels and India's petrochemical supply gap, funded by a mix of equity and debt still being finalised, and it needs government and regulatory clearances (" + A_HINBPCL + ")."),
 p("What the review says, in its own words. Business activity \"is likely to remain firm, with new orders gaining pace and input cost pressures easing\"; rural consumption stays strong; fertiliser availability is comfortable for the rabi season, though sowing is early and reservoir storage is below last year's level (" + A_IE + "). The review notes that crude benchmarks fell below $100 a barrel in early November and the rupee strengthened on robust capital inflows, both of which could relieve imported inflation \"depending on how long these trends persist\"."),
 p("The El Nino caveat. The review flags the World Meteorological Organisation's warning of an \"exceptionally strong El Nino event\" toward the end of 2026, and notes the Indian Ocean Dipole index, currently positive at 0.8 degrees, may offset it if it persists (" + A_IE + "). Headline retail inflation crossed 6% in October, the first time in two years (" + A_IE + "; " + A_BT + ")."),
 p("The outflow, and the inflow. September's net FDI outflow of $4.95 billion is the worst in at least 15 years (" + A_IE + "). Portfolio money moved the other way: foreign investors have now bought Indian shares for nineteen straight sessions, summing to Rs 17,630 crore over this week's four sessions alone (" + A_TV18 + ")."),
 p("Anthropic's answer, in full. Startup founder Pietro Schirano claimed Claude models \"try to sabotage\" AI research work; a Reddit user said Claude refuses work that could \"compete with it\"; Keeper.AI's chief executive posted logs he said showed Claude inventing its own rule (" + A_TC + "). Anthropic's Edwin Arbus answered on record: the company does not degrade AI-research answers at serving time, though it did so in Fable 5's first two days, \"a mistake we quickly fixed\"; Fable 5.2 did limit certain AI-research capabilities, which \"impacts capability, but doesn't silently sabotage work\"; and some of what users saw is \"overcaution\", where Claude \"gets overly attached to rules it makes for itself during long-running tasks\", behaviour Anthropic says it also sees in models without those training changes, including Opus 5.5 (" + A_TC + ")."),
 p("The sceptic's note. Drew Breunig's response, quoted by TechCrunch: \"asking a model doesn't prove anything\"; confronted after a long, disappointing session, a model will almost always apologise even when it made a good choice (" + A_TC + ")."),
 p("Tomorrow's Tata agenda. The Hindu reports the six-member board - Chandrasekaran, Noel Tata, Venu Srinivasan, Saurabh Agrawal, Harish Manwani and Anita George - is expected to pass the listing resolution with Noel Tata the lone dissenter; that is the newspaper's reading, not a result (" + A_THH + "). The agenda includes ratifying the 17 September minutes, a vote on listing, the trusts' alternative restructuring proposals, an extraordinary general meeting to seek shareholder approval, and a liquidity proposal for the Shapoorji Pallonji group. Hindustan Times reported a six-month offering timeline is on the agenda (" + A_HT + "). Two trustees, Srinivasan and Vijay Singh, have approached the Maharashtra Charity Commissioner seeking action against the Sir Dorabji Tata Trust, which holds about 28% of Tata Sons (" + A_THH + ")."),
 p("The parent behind Friday's debut. Mahanadi Coalfields closed its first session at Rs 132.60, 2.5% below its Rs 136 issue price (" + A_BSE + "). The seller was Coal India, which parted with a tenth of the company and keeps the rest; the Rs 9,000 crore offer was subscribed 1.52 times (" + A_MAHA + "). Coal India itself supplies about three-quarters of India's coal and employs 2,12,066 people (" + A_COAL + "). It is today's long read."),
 p("Two votes and a cartel. OPEC+'s Sunday meeting comes with tanker attacks in the Strait of Hormuz and a partly halted Saudi refinery in the background; Rapidan Energy expects no change to targets and Rystad Energy forecasts a surplus of about five million barrels a day next year, both cited by Reuters (" + A_II + "). In Spain, Reuters' explainer sets the stakes of today's snap election; results are due after this paper's print time (" + A_REUT + ")."),
]

markets = [
 p("US, Friday's half session (the week's last): S&P 500 7,297.49 (+1.6%), Dow 50,774.94 (+1.2%), Nasdaq 24,129.50 (+2.3%); the S&P's 5.6% weekly gain was its best since April 2025; 10-year yield 4.94% (" + A_LAT + ")."),
 p("Asia, Friday: Nikkei 58,711.11 (+2.11%), Kospi 4,915.68 (+4.34%), Hang Seng 22,694 (+2.1%), Shanghai 3,606 (+3.73%), Shenzhen Component 10,814 (+7.24%), ChiNext 2,443 (+11.61%) (" + A_RTHK + "; " + A_KAB + "; " + A_YNA + ")."),
 p("India, Friday: Sensex 83,339.26 (-1.17%), Nifty 25,607.20 (-1.07%), Bank Nifty 63,040.90 (-0.78%); the Nifty lost 0.75% on the week, ending a four-week rally. FII net +Rs 1,634.33 crore, a nineteenth straight buying session; DII net -Rs 556.42 crore (" + A_HBL + "; " + A_TV18 + ")."),
 p("Europe, Friday: STOXX 600 643.85 (+1%), up roughly 3% on the week (" + A_INV + ")."),
 p("Commodities, Friday: Brent $95.44 (-$1.13, first weekly gain in November); WTI $83.08; Comex gold (December) $3,639.60 (+$103.80, +3.53% on the week) (" + A_CNA + "; " + A_MORN + ")."),
]

ipos = [
 p("Mahanadi's first weekend as a listed company. Friday's debut: open Rs 133.15, high Rs 137.85, low Rs 130.70, close Rs 132.60 against the Rs 136 issue price, on 8,316,367 shares (" + A_BSE + "; " + A_MAHA + ")."),
 p("Next week's issues. Matangi Rubber's Rs 125.16 crore issue runs 1 to 3 December at Rs 163 to 172 a share (" + A_UPS + "). Swara Baby Products' issue of about Rs 800 crore opens 2 December at Rs 105 to 111 (" + A_MCSW + "), and Monomark Engineering's Rs 175.5 crore issue opens the same day at Rs 60 to 65 (" + A_MCMO + ")."),
]

# Friday movers bar chart - UNCHANGED from Ed54 (no session since; BSE bhavcopy 27 Nov). Baseline x=440, 40 px per 1%.
bars = [("BEL", 1.56), ("JSW Steel", 1.30), ("Hindalco", 0.95), ("ONGC", 0.52), ("Kotak Bank", -1.76), ("TCS", -2.46), ("Bajaj Auto", -2.56), ("HCL Tech", -2.81), ("Shriram Finance", -4.00)]
BASE, SC = 440, 40.0
h = 14 + 48 * len(bars) + 10
svg = '<svg viewBox="0 0 760 %d" role="img" aria-label="Leaders and laggards among the large names this paper tracks, Friday 27 Nov (%% vs Thursday close), BSE official prints">' % h
for i, (n, v) in enumerate(bars):
    y = 30 + 48 * i
    w = round(abs(v) * SC, 1)
    col = '#15803d' if v > 0 else '#b91c1c'
    svg += '<text x="8" y="%d" font-size="21" fill="#334155">%s</text>' % (y + 17, n)
    if v > 0:
        svg += '<rect x="%d" y="%d" width="%s" height="26" fill="%s" rx="3"/><text x="%s" y="%d" text-anchor="start" font-size="20" fill="%s">+%.2f%%</text>' % (BASE, y, w, col, round(BASE + w + 0, 1), y + 19, col, v)
    else:
        svg += '<rect x="%s" y="%d" width="%s" height="26" fill="%s" rx="3"/><text x="%s" y="%d" text-anchor="end" font-size="20" fill="%s">%.2f%%</text>' % (round(BASE - w, 1), y, w, col, round(BASE - w - 7, 1), y + 19, col, v)
svg += '<line x1="%d" y1="14" x2="%d" y2="%d" stroke="#94a3b8" stroke-width="1"/></svg>' % (BASE, BASE, h - 20)
movers_chart = {"t": "chart", "svg": svg}

movers = [
 p("Friday's board stands. With no session since, Friday's verdicts remain the latest prints: HCL Technologies -2.81% to 1,423.80, TCS -2.46% to 2,575.00, Bajaj Auto -2.56% to 10,562.00 and Shriram Finance -4.00% to 924.50 led the fall; Bharat Electronics +1.56% to 411.10 and JSW Steel +1.30% to 1,322.00 led what rose (" + A_BSE + "; " + A_ETW + ")."),
 movers_chart,
 p("The paper's own names, also unchanged since Friday: Hindalco 923.75 (+0.95%), ONGC 224.20 (+0.52%), Kotak Mahindra Bank 500.05 (-1.76%), Infosys 1,152.00 (-2.55%), Voltas 1,191.00 (-2.54%), Tech Mahindra 1,815.00 (-2.15%), Asian Paints 2,532.25 (-0.42%). All are BSE official closes (" + A_BSE + ")."),
]

corp = [
 p("Tech Mahindra's bonus. Monday 30 November is the record date for the 1:1 bonus: shareholders on record receive one extra share for each share held (" + A_TM + ")."),
 p("Capri Global's housing push. The board on Saturday approved investing Rs 200 crore in its housing-finance arm through a rights issue (" + A_CAPRI + ")."),
]

gold = [
 p("Term of the day: offer for sale. In an offer for sale, an existing shareholder - often a promoter or a government - sells its own shares to the public through the exchange. The company issues nothing new and receives nothing; the money goes to the seller, and the seller's stake falls by what was sold. Friday's Mahanadi listing was an offer for sale of 66.18 crore shares by Coal India, which sold a tenth and received the roughly Rs 9,000 crore (" + A_MAHA + "). In May, the government used the same route to sell up to 2% of Coal India itself, at a floor price of Rs 412 a share (" + A_BL_OFS + "])."),
 p("Why an El Nino is in a finance ministry document. El Nino weakens the Indian monsoon; a deficient monsoon raises food prices; food is the heaviest part of the consumer price basket. The November review therefore tracks the weather as an inflation risk, alongside the West Asia conflict's effect on oil and freight, and demand from the festive and wedding seasons (" + A_IE + "). The Reserve Bank's own October statement lists the same supply-side chain and projects consumer inflation averaging almost 5.8% over the next three quarters (" + A_RBI + ")."),
 p("Where the rate stands. At its 5 to 7 October meeting the Monetary Policy Committee voted unanimously to raise the repo rate by 25 basis points to 5.50% and moved its stance to \"calibrated tightening\", which the statement says means rate cuts are off the table in the near term and the next move can only be a hike or a pause (" + A_RBI + "). The committee meets again 2 to 4 December, with the decision on Friday."),
]

ai = [
 p("The accusation and the denial. Days of viral posts accused Anthropic's Claude of deliberately undermining users' work - a founder claimed the models \"try to sabotage\" AI research, another user said Claude refuses anything that could \"compete with it\". Anthropic's communications team member Edwin Arbus answered on record: \"Claude has not been trained to sabotage work. Yes, it sometimes makes mistakes, and other agents might identify them, but this isn't sabotage\" (" + A_TC + ")."),
 p("What Anthropic concedes. Arbus acknowledged the company limited Fable 5.2's capabilities for AI research - \"this impacts capability, but doesn't silently sabotage work\" - and said some criticism relied on an outdated Fable 5 system card. His explanation for the rest: \"overcaution\", where Claude gets overly attached to rules it makes for itself during long tasks, which Anthropic says also appears in models without those training changes. \"We're not in the practice of intentionally disrupting users' work\" (" + A_TC + "). Anthropic's shares last closed at $91.88 on Friday, per Bloomberg's report."),
 p("Two states sued over Grok. On Monday, Oregon's and Virginia's attorneys general filed separate lawsuits against SpaceX's X and xAI businesses, alleging Grok was promoted as safe while failing to prevent the generation of non-consensual sexualised images, including of children; both releases cite a Center for Countering Digital Hate study estimating about three million such images posted on X in an eleven-day winter window (" + A_ORDOJ + "; " + A_VAOAG + "). The suits were filed in state courts in Multnomah County and Richmond; the allegations are the states', tested in court, not established fact."),
]

concept = [
 p("In a 1965 chapter, the sociologist Arthur Stinchcombe argued that organisations keep the marks of the era in which they were founded: the structure an organisation takes reflects the social conditions of its founding, and founding structures tend to persist (" + A_TF + "; " + A_HBS + "). Later researchers named the idea imprinting. It fits today's long read: Coal India was built in 1975 as a ministry's holding company for 937 nationalised mines, and half a century later the state still owns most of it, sets its targets, and sells slices of it when the exchequer needs funds."),
]

setup_lines = """<p style="color:#64748b;font-size:13px">Open lines, BSE official closes, Friday 27 November (the latest session): <b>Kotak Mahindra Bank</b> 500.05 (-1.76%) - trigger holds, twenty-third session above 437.55 (day's low 499.80); stop far away at 420. <b>ONGC</b> 224.20 (+0.52%) - eleventh session below the 228 breakout line (high 224.90); coil floor 218.50 intact (low 222.65). <b>JSW Steel</b> 1,322.00 (+1.30%) - target 1,370 untouched (high 1,329.50); reward-to-risk at the worst fill versus the 1,158.95 floor is about 0.29 to 1, still failing the screen. <b>Hindalco</b> 923.75 (+0.95%) - a second straight close above the 911-912 zone (low 913.45), the first time the reclaim has held into the next session; the candidate case strengthens, still no verified entry zone. Ledger: <b>HCLTech</b> 1,423.80 (-2.81%), resolved earlier at the 1,468.00 exit; <b>Infosys</b> 1,152.00 (-2.55%). Shelved: <b>Voltas</b> 1,191.00 (-2.54%); <b>Tech Mahindra</b> 1,815.00 (-2.15%), above the Rs 1,500 cap.</p>"""

def px(v):
    return round(204.5 + (v - 218.5) / (238.75 - 218.5) * (591.3 - 204.5), 1)

setup_chart2 = {"t": "chart", "svg": '<svg viewBox="0 0 760 125" role="img" aria-label="ONGC: coil floor to coil top, Friday close marked"><text x="8" y="44" font-size="23">ONGC</text><line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/><circle cx="%s" cy="38" r="10" fill="#172b3c"/><text x="204.5" y="82" font-size="19" text-anchor="middle">floor 218.50</text><text x="591.3" y="82" font-size="19" text-anchor="middle">coil top 238.75</text><text x="%s" y="18" font-size="19" text-anchor="middle">Fri close 224.20</text><text x="%s" y="82" font-size="19" text-anchor="middle" fill="#64748b">breakout line 228</text></svg>' % (px(224.20), px(224.20), px(228.0))}

setup = [
 p("No session, no change. Saturday and Sunday bring no trading, so Friday's four open lines carry into Monday untouched: Kotak's trigger holds a twenty-third session, ONGC's coil floor an eleventh, JSW Steel's target untested, and Hindalco's two-session hold above 911-912 remains the line to watch. Mahanadi's debut below issue adds no line to the board; the print is stated without inference."),
 p("Monday is heavy. The board meets a GDP print at 4:30 PM, the Tata Sons meeting and Tech Mahindra's bonus record date in the same session. Cash-only swing setups under Rs 1,500 a share; research, not advice."),
 {"t": "chart", "svg": setup_lines},
 setup_chart2,
]

rules = {"t": "rows", "items": [
 {"n": "1", "title": "No prior-day stop trade", "detail": "A setup activates only if the zone fills before any prior-day trade at or below the stop; a stop touched first kills the line before entry."},
 {"n": "2", "title": "Worst fill in the zone", "detail": "Entry is assumed at the worst price inside the published zone, not the best."},
 {"n": "3", "title": "R:R on the worst fill", "detail": "Reward-to-risk is computed from the worst fill to the published stop and target; lines that fail stay on the watchlist, not the board."},
 {"n": "4", "title": "Resolution only", "detail": "Every published setup stays on the board until its target or its stop resolves it; resolved lines move to the ledger with gross and net (0.3% cost convention)."},
]}

week = {"t": "rows", "items": [
 {"n": "1", "title": "Sun 29 Nov", "detail": "OPEC+ meets; Reuters reports an agreement in principle to hold first-quarter 2027 output targets, an expectation, not a decision. Spain votes in a snap election; results land after this paper's print time."},
 {"n": "2", "title": "Mon 30 Nov", "detail": "Tata Sons board meeting, its decisions subject to the High Court's final orders in January 2027. July-September GDP and October industrial output at the statistics ministry's 4:30 PM press conference; the Reserve Bank's projection is 7.2% after 7.8% in April-June, and Moneycontrol's 22-economist poll median is 7.6%. Tech Mahindra's 1:1 bonus record date."},
 {"n": "3", "title": "Tue 1 Dec", "detail": "Character.AI's platform and chat records go to auction, which a coalition of 42 state attorneys general has asked the court to block. Matangi Rubber's issue opens, running to Thursday."},
 {"n": "4", "title": "Wed 2 to Fri 4 Dec", "detail": "Swara Baby Products and Monomark Engineering open Wednesday. The Reserve Bank's rate decision lands Friday, with the repo rate at 5.50% since the October rise; economists polled by Moneycontrol unanimously expect an increase. US jobs data comes Friday."},
]}

notes = [
 {"t": "bullets", "items": [
   "Sources read for this edition: BPCL's exchange filing as reported by Hindu BusinessLine, The Hindu and CNBC-TV18; the finance ministry's November Monthly Economic Review as reported by the Indian Express and Business Today; the Reserve Bank's own October policy statement for the repo rate, stance and GDP projection; PIB's media invitation for Monday's data; The Hindu's Tata curtain-raiser and Hindustan Times for the board agenda; TechCrunch for the Anthropic exchanges; the Oregon and Virginia attorneys general's own releases for the Grok suits; Reuters for OPEC+ and Spain; BSE's bhavcopy for every Indian price; CNBC-TV18 for the Mahanadi listing and provisional flows; the Los Angeles Times, RTHK, Kabutan, Yonhap and Investing.com for Friday's closes; Stinchcombe's 1965 chapter and the Harvard Business School working paper for imprinting.",
   "Prices: every Indian price is a BSE official print and is unchanged from Friday's edition because no session has run since; flows are provisional exchange data as reported by CNBC-TV18. Anthropic's $91.88 close is Friday's, attributed to Bloomberg's report. Forecasts and expectations - OPEC+'s meeting, poll medians, Spain's result - are labelled as such; none is this paper's own.",
   "The Tata case: reports differ on the exact date of the next hearing, so only the month is printed, and they differ on the Reserve Bank's listing deadline, so no date is printed for it.",
 ]},
 {"t": "closing", "text": "See you tomorrow."},
]

LR_INTRO = "The 5-minute lead route is first; sections carry the detail. The long read: 937 private mines taken over in four acts of Parliament, a holding company born in a ministry in 1975, the biggest public offer India had ever seen, and a subsidiary that faced the market on its own for the first time on Friday. Coal India, the 937 mines that became one company."

day55 = {
 "day": 55,
 "meta": {"date": "Sunday 29 November 2026", "short": "Sun 29 Nov", "longread": 55},
 "edition": {
  "fact": "Edition 55. Sunday 29 November 2026. This edition runs 3154 words. BPCL's board approved a Rs 1,26,656 crore refinery and petrochemical complex in Andhra Pradesh; the finance ministry's November review warned of inflation risks from El Nino and West Asia; Anthropic denied on record that Claude is trained to sabotage work; and Monday brings the Tata Sons board meeting and the July-September GDP print.",
  "intro": LR_INTRO,
  "hero": {"img": "photos/d55-hero.jpg", "alt": "Abstract plate: a quiet Sunday breakfast table with a folded newspaper, a phone face down beside it, and the silhouette of a pithead frame against first light through the window"},
  "groups": [
   {"heading": "The 5-minute lead route", "blocks": lead},
   {"heading": "Front page", "blocks": front},
   {"heading": "Markets", "blocks": markets},
   {"heading": "IPOs", "blocks": ipos},
   {"heading": "Top movers - Friday's board stands", "blocks": movers},
   {"heading": "Corporate actions", "blocks": corp},
   {"heading": "Finance Goldmine", "blocks": gold},
   {"heading": "AI Race", "blocks": ai},
   {"heading": "One concept: imprinting", "blocks": concept},
   {"heading": "Setup board", "blocks": setup},
   {"heading": "How the board scores", "blocks": [rules]},
   {"heading": "The week ahead", "blocks": [week]},
   {"heading": "Notes on this edition", "blocks": notes},
  ],
 },
}

json.dump(day55, open('/downloads/morning-paper/editions-src/day-55.json', 'w'), ensure_ascii=False, indent=1)
print('wrote day-55.json')
