import json, re

E = {
 "fact": "Edition 67. Friday 11 December 2026. This edition runs WORDS words. Wall Street had its worst session in months after November consumer prices stayed at 3.7 per cent over the year and core inflation rose to 2.9 per cent, with the Dow down 3.13 per cent and the Nasdaq down 3.03 per cent; fourteen state legislatures have now ratified the delimitation and women's-reservation amendment, the number the Constitution requires; the Sensex fell 672.68 points and the Nifty 243.90 as every NSE sector closed lower; Nscale delayed the West Virginia campus behind a $45 billion compute commitment from Anthropic because its financing is not secured; and Adobe closed a record year with its recurring-revenue base guided to grow about 3 per cent. The long read: Adobe.",
 "intro": "The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. The long read: Adobe - two Xerox researchers who left because management would not publish their printing protocol for seven years, a five-million-dollar offer from Steve Jobs they turned down, a tax form hand-coded in PostScript for the LaserWriter launch, and the memo in 1990 that became the PDF.",
 "groups": []
}

def p(html): return {"t": "p", "html": html}
def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}
def g(heading, blocks): return {"heading": heading, "blocks": blocks}

A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="' + href + '" ' + A + '>' + label + '</a>'

BLS = "https://www.bls.gov/news.release/cpi.nr0.htm"
RTT = "https://www.rttnews.com/3722363/u-s-stocks-plummet-on-interest-rate-ai-concerns.aspx"
SC_US = "https://www.sharecast.com/news/market-report-us-close/us-close-stocks-tumble-amid-fears-surrounding-ai-buildout-sticky-inflation--24442308.html"
SC_EU = "https://www.sharecast.com/news/market-report-europe-close/europe-close-stocks-slide-after-hawkish-fed-hike-us-inflation--24437866.html"
EDGE_ASIA = "https://edgeconsultancykw.com/asia-market-wrap-10-december-2026/"
GOLD = "https://www.morningstar.com/news/dow-jones/202612108150/comex-gold-settles-143-lower-at-372220-data-talk"
OIL = "https://www.thestar.com.my/news/world/2026/12/11/crude-futures-settle-lower"
CNBC_OIL = "https://www.cnbc.com/2026/12/10/oil-wti-brent-hormuz-dollar.html"
CM_CLOSE = "https://www.capitalmarket.com/markets/news/quick-session-news/sensex-nifty-end-with-steep-losses;-nifty-closes-below-25-750-mark/1754091"
CNBC_FII = "https://www.cnbctv18.com/market/fiis-step-up-buying-with-%e2%82%b94986-crore-inflows-diis-net-buyers-of-%e2%82%b93944-crore-20052443.htm"
CNBC_IN = "https://www.cnbctv18.com/market/sensex-nifty-snap-4-day-winning-streak-fall-1-each-as-reliance-it-stocks-slide-20052212.htm"
HBL_RUPEE = "https://www.thehindubusinessline.com/markets/forex/rupee-falls-17-paise-to-close-at-9275-against-us-dollar/article71799333.ece"
HBL_NIFTY = "https://www.thehindubusinessline.com/markets/nifty-breaks-4-day-winning-streak-as-us-feds-hawkish-outlook-it-sell-off-weigh-reliance-jsw-steel-top-losers/article71799361.ece"
TOI_RATIFY = "https://timesofindia.indiatimes.com/india/womens-quota-delimitation-clears-another-step-as-14-states-ratify-bill-presidents-assent-likely-within-a-week/articleshow/136633300.cms"
HINDU_RATIFY = "https://www.thehindu.com/news/national/odisha-west-bengal-and-uttarakhand-assemblies-ratify-bill-linked-to-delimitation/article71800139.ece"
NDTV_GUJ = "https://www.ndtv.com/india-news/gujarat-ratifies-132nd-constitution-amendment-bill-linked-to-women-reservation-quota-delimitation-12446661"
PTI_ODI = "https://www.ptinews.com/story/national/odisha-assembly-passes-resolution-to-ratify-bill-linked-to-delimitation-women-s-quota/4341878"
NSCALE = "https://finance.yahoo.com/technology/ai/articles/coreweave-oracle-nebius-stocks-fall-112210287.html"
ADOBE_PR = "https://news.adobe.com/news/2026/12/adobe-q4fy26-financial-results"
ADOBE_PDF = "https://www.adobe.com/cc-shared/assets/investor-relations/pdfs/90216202/ay5t34tarergf.pdf"
BHAV = "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261210_F_0000.CSV"
ETNOW_CA = "https://hindi.etnownews.com/markets/stocks-to-watch-record-date-december-11-milkfood-patanjali-foods-jojo-avenique-from-dividend-to-stock-split-and-bonus-issue-article-156644990"
COUNCIL = "https://www.consilium.europa.eu/en/press/press-releases/2026/12/09/eu-india-council-greenlights-signature-of-historic-free-trade-agreement/"
WARNOCK = "https://qwern.net/doc/design/typography/2019-warnock.pdf"
IEEE88 = "https://spectrum.ieee.org/adobe-postscript"
CAMELOT = "https://pdfa.org/resource/the-camelot-project/"
MACRO = "http://www.theregister.com/2005/12/05/adobe_completes_macromedia_acquisition/"
ARS = "https://arstechnica.com/information-technology/2013/05/adobes-creative-suite-is-dead-long-live-the-creative-cloud/"
KITCO = "https://www.kitco.com/news/off-the-wire/2026-12-10/gold-falls-fed-signals-higher-rate-outlook-cpi-data-focus"
HBL_IPO = "https://www.thehindubusinessline.com/markets/3-ipos-close-today-tmc-transformers-fully-subscribed-integris-medtech-and-travelstack-tech-see-weak-demand/article71790584.ece"
NEWS9 = "https://www.news9live.com/india/delimitation-amendment-ratification-tracker-state-wise-voting-status-3031000"
ANCHOR = "https://doi.org/10.1126/science.185.4157.1124"

# ---------------- 1. The 5-minute lead route
E["groups"].append(g("The 5-minute lead route", [
 p("Wall Street had its worst session in months. November consumer prices fell 0.1 per cent on the month but rose 3.7 per cent over the year, and core inflation, which excludes food and energy, rose 0.2 per cent on the month and 2.9 per cent over the year. The Dow fell 1,586.58 points or 3.13 per cent to 49,148.59, the S&amp;P 500 2.91 per cent to 7,046.57 and the Nasdaq 3.03 per cent to 23,334.34 (" + L(BLS, "the Bureau of Labor Statistics' release") + "; " + L(RTT, "RTTNews' close report") + ")."),
 p("Fourteen states have now ratified. Uttarakhand, Gujarat, Odisha and West Bengal approved the delimitation and women's-reservation amendment on Thursday, taking the count to the 14 of 28 that Article 368 requires, and Kerala's assembly rejected the resolution the same day. The bill now goes to the President for assent (" + L(TOI_RATIFY, "PTI's report via the Times of India") + "; " + L(HINDU_RATIFY, "The Hindu's report on the three states") + ")."),
 p("India's own session fell with it. The Sensex closed at 83,839.77, down 672.68 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent, snapping a four-session winning streak; every NSE sector index closed lower, media, IT and metal the worst, and Reliance fell 3.29 per cent to 1,277.75, its steepest single-day fall in seven months (" + L(CM_CLOSE, "Capital Market's close report") + "; " + L(CNBC_IN, "CNBC-TV18's report") + ")."),
 p("Nscale delayed the West Virginia campus behind Anthropic's compute commitment. The company said full financing is not yet secured and that market conditions are slowing the process; it will wind down and eventually pause work at the Monarch Project, and neocloud shares fell on it (" + L(NSCALE, "GuruFocus' report via Yahoo Finance") + ")."),
 p("Adobe closed a record year and guided its recurring revenue to a crawl. Revenue for the year to 27 November was $26.64 billion, up 12 per cent, and annualised recurring revenue exiting the year was $28.10 billion, up 9.5 per cent; for the year ahead the company expects that base to grow about 3 per cent and its creativity subscription revenue to be roughly flat (" + L(ADOBE_PDF, "Adobe's results release") + ")."),
 p("Gold settled lower and oil mixed. Front-month Comex gold settled at $3,722.20 an ounce, down $53.90 or 1.43 per cent, ending a six-session run as hawkish signals from the Fed pushed bullion off a three-week high; West Texas Intermediate for January settled at $81.91, down 0.12 per cent, and Brent for February at $90.18, up 0.54 per cent (" + L(GOLD, "Dow Jones' settlement data") + "; " + L(KITCO, "Reuters' report via Kitco") + "; " + L(OIL, "Xinhua's settlement report") + ")."),
 p("The week ahead. The International Energy Agency publishes its monthly oil market report today at 09:00 GMT, InCred Holdings and Veritas Finance close their IPOs today, TMC Transformers, Integris Medtech and Travelstack Tech list on the exchanges this morning, and the EU-India trade agreement is due to be signed in Brussels on 16 December (" + L(EDGE_ASIA, "the IEA's schedule via The Edge") + "; " + L(COUNCIL, "the Council's release") + ")."),
]))

# ---------------- 2. Front page
E["groups"].append(g("Front page", [
 p("1. Wall Street's wipeout. The S&amp;P 500 fell 2.91 per cent to 7,046.57, the Dow 3.13 per cent to 49,148.59 and the Nasdaq Composite 3.03 per cent to 23,334.34, all three closing just off their session lows, after the November consumer price report, a Federal Reserve projection that implies another 50 basis points of tightening next year and Nscale's halt on the West Virginia campus behind Anthropic's compute commitment, which dragged the AI-infrastructure complex down with it (" + L(RTT, "RTTNews' close report") + "; " + L(SC_US, "Sharecast's US close") + "). The report itself was mixed rather than hot: headline prices fell 0.1 per cent on the month, the first monthly decline since June, as energy fell 4.6 per cent and gasoline 8.6 per cent, but the annual rate held at 3.7 per cent and core inflation rose to 2.9 per cent, a five-month high, with shelter up 0.4 per cent on the month and 3.7 per cent over the year and gasoline still 22.2 per cent higher than a year earlier (" + L(BLS, "the BLS release") + ")."),
 p("2. The threshold crossed. Fourteen state assemblies have ratified the Constitution (132nd Amendment) Bill, 2026, the number Article 368 requires. Uttarakhand, Gujarat, Odisha and West Bengal ratified on Thursday, joining Bihar, Assam, Madhya Pradesh, Manipur, Andhra Pradesh, Maharashtra, Meghalaya, Arunachal Pradesh, Mizoram and Chhattisgarh. Kerala's assembly rejected the statutory resolution, calling the bill a threat to democracy. The bill now goes to the President for assent. It provides for 33 per cent reservation for women in legislatures, a 50 per cent increase in Lok Sabha constituencies from 543 to a maximum of 850 seats, a matching increase in state assemblies, and a freeze on the revised strength until 2051; the Lok Sabha passed it on 1 December by 363 votes to 166 and the Rajya Sabha on 3 December by 177 to 65 (" + L(TOI_RATIFY, "PTI's report via the Times of India") + ")."),
 p("3. India's session. The Sensex closed at 83,839.77, down 672.68 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent, ending a four-session winning streak and giving back the previous three sessions' gains. The Nifty Bank index fell 426 points to 63,870 and the midcap index 554 points to 62,282. Every sectoral index on the NSE closed lower, with media, IT and metal the weakest. Reliance was the biggest Nifty loser, down 3.29 per cent to 1,277.75, its steepest single-day fall in seven months, after trading between 1,275.00 and 1,324.95, on a day when selling in IT, metal and heavyweight stocks dragged the benchmarks lower (" + L(CM_CLOSE, "Capital Market's close report") + "; " + L(CNBC_IN, "CNBC-TV18's report") + "; " + L(HBL_NIFTY, "The Hindu BusinessLine's report") + "; " + L(BHAV, "BSE's official bhavcopy") + ")."),
 p("4. The buying underneath. Foreign investors bought a net Rs 4,985.56 crore of Indian shares on Thursday, against gross purchases of Rs 19,896.43 crore and gross sales of Rs 14,910.87 crore, and domestic institutions bought a net Rs 3,944.39 crore, having bought Rs 18,962.28 crore and sold Rs 15,017.89 crore, on provisional exchange figures. The rupee closed at 92.75 a dollar, down 17 paise from 92.58 and snapping a three-day winning streak, as the Fed's hike firmed the dollar; it traded between 92.42 and 92.81 (" + L(CNBC_FII, "CNBC-TV18's report of the flows") + "; " + L(HBL_RUPEE, "PTI's report of the rupee close") + ")."),
 p("5. Nscale's delay. Nscale said late on Wednesday, New York time, that it will delay the West Virginia campus that anchors a $45 billion, six-year compute commitment from Anthropic, saying full financing is not yet secured and that market conditions are slowing the process. It will wind down and eventually pause work at the Monarch Project, which was reportedly being built under a compute supply agreement with Anthropic. CoreWeave fell about 2 per cent before the open, Nebius more than 2 per cent, IREN about 3 per cent, Applied Digital nearly 2 per cent and Oracle less than 1 per cent; neoclouds borrow heavily to build, so higher US rates reach them twice (" + L(NSCALE, "GuruFocus' report via Yahoo Finance") + ")."),
 p("6. Adobe's record year and its 3 per cent. Adobe reported revenue of $26.64 billion for the year to 27 November, up 12 per cent, operating cash flow of $10.45 billion and annualised recurring revenue of $28.10 billion, up 9.5 per cent, with AI-first revenue more than tripling to over $450 million. For the year ahead it targets revenue of $27.90 billion to $28.10 billion but expects ending annualised recurring revenue to grow only about 3 per cent, creativity subscription revenue to be relatively flat, productivity subscription revenue to grow high single digits and its customer-experience business low double digits; the year has 53 weeks, with the extra week worth about $520 million in the first quarter (" + L(ADOBE_PDF, "Adobe's results release") + "). The shares fell with the market on Thursday (" + L(SC_US, "Sharecast's US close") + ")."),
 p("7. Broadcom's counterweight. Broadcom closed firmly higher after fourth-quarter revenue of $35.4 billion, up 97 per cent on the year, with AI semiconductor revenue more than tripling to $22.3 billion and current-quarter revenue guided to about $38.7 billion. Adobe's peer in the software trade, by contrast, fell after guiding recurring revenue growth of about 3 per cent against 9.5 per cent over the twelve months to November, on record fourth-quarter revenue of $6.87 billion (" + L(SC_US, "Sharecast's US close") + ")."),
]))

# ---------------- 3. Markets
E["groups"].append(g("Markets", [
 p("India, Thursday: the Sensex closed at 83,839.77, down 672.68 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent. The Nifty Bank index fell 426 points to 63,870 and the midcap index 554 points to 62,282. Breadth was poor: 38 of the 50 Nifty constituents closed lower, and of the 3,709 stocks traded on the NSE, 1,306 advanced against 2,297 that declined, with 106 unchanged (" + L(HBL_NIFTY, "The Hindu BusinessLine's report of the exchange data") + "; " + L(CNBC_IN, "CNBC-TV18's close report") + ")."),
 p("The sector board. Every sectoral index on the NSE ended in the red, with media, IT and metal the weakest; IT, metal and oil and gas bore the selling, with the IT names and JSW Steel among the biggest losers on the day (" + L(CM_CLOSE, "Capital Market's index wrap") + "; " + L(HBL_NIFTY, "The Hindu BusinessLine's report") + ")."),
 p("Flows, provisional: foreign investors bought a net Rs 4,985.56 crore of Indian shares, having bought Rs 19,896.43 crore and sold Rs 14,910.87 crore, and domestic institutions bought a net Rs 3,944.39 crore, having bought Rs 18,962.28 crore and sold Rs 15,017.89 crore. Wednesday's foreign figure was a net purchase of Rs 3,412.23 crore (" + L(CNBC_FII, "CNBC-TV18's report of the provisional data") + ")."),
 p("Rupee: the rupee closed at 92.75 a dollar, down 17 paise from 92.58 and snapping a three-day winning streak, as the dollar firmed after the Fed's hike; it touched 92.42 and 92.81 during the session. The dollar index was 104.76, up 0.11 per cent (" + L(HBL_RUPEE, "PTI's report of the rupee close") + ")."),
 p("United States, Thursday: the Dow closed at 49,148.59, down 1,586.58 points or 3.13 per cent, the S&amp;P 500 at 7,046.57, down 211.50 points or 2.91 per cent, and the Nasdaq Composite at 23,334.34, down 729.04 points or 3.03 per cent, all three finishing just off their lows of the session (" + L(RTT, "RTTNews' close report") + "; " + L(SC_US, "Sharecast's US close") + ")."),
 p("Asia and Europe, Thursday: Asia was mostly higher, with Seoul's Kospi at 5,351.09 (+1.71 per cent), the Shenzhen Component at 10,795.10 (+1.20 per cent), Tokyo's Nikkei 225 at 59,814.04 (+0.77 per cent), the TOPIX at 3,894.61 (+0.61 per cent) and Shanghai at 3,652.71 (+0.49 per cent), while Hong Kong's Hang Seng slipped 0.08 per cent to 22,424.43 (" + L(EDGE_ASIA, "The Edge's Asia wrap, from the exchanges' own pages") + "). Europe sold off on the Fed and the American inflation print: the Stoxx Europe 600 fell 1.3 per cent to 647.81, the DAX 1.4 per cent to 25,605.05 and the CAC 40 1.4 per cent to 8,260.81 (" + L(SC_EU, "Sharecast's Europe close") + ")."),
 p("Commodities: front-month Comex gold, December delivery, settled at $3,722.20 an ounce, down $53.90 or 1.43 per cent, ending a six-session winning streak and the lowest settlement since 2 December, as hawkish signals from the Fed pushed bullion off a three-week high; it is 30.01 per cent below the record $5,318.40 of 29 January and down 13.95 per cent this year (" + L(GOLD, "Dow Jones Market Data's settlement note") + "; " + L(KITCO, "Reuters' report via Kitco") + "). West Texas Intermediate for January settled at $81.91 a barrel, down 10 cents or 0.12 per cent, and Brent for February at $90.18, up 48 cents or 0.54 per cent (" + L(OIL, "Xinhua's settlement report") + ")."),
]))

# ---------------- 4. IPOs
E["groups"].append(g("IPOs", [
 p("Encube Ethicals listed. The shares opened on the NSE at Rs 945, a 43.84 per cent premium to the Rs 657 issue price, and closed at Rs 996.75, a premium of 51.71 per cent, after trading between Rs 908.00 and Rs 1,026.80, with 5.49 crore shares changing hands (" + L(CM_CLOSE, "Capital Market's listing report") + ")."),
 p("Bidding at 15:30 IST on Thursday: Mehta Hitech Industries was 72.61 times subscribed at Rs 211 to Rs 222, and closed on Thursday; Milestone Gears was 0.96 times at Rs 211 to Rs 222 and also closed. InCred Holdings was 0.68 times at Rs 123 to Rs 130 and Veritas Finance 0.10 times at Rs 333 to Rs 351, both closing today, 11 December. Social Worth Technologies was 0.13 times at Rs 170 to Rs 179 and Lalbaba Engineering 0.30 times at Rs 400 to Rs 422, both of which opened on Thursday and close on 14 December (" + L(CM_CLOSE, "Capital Market's subscription data at 15:30 IST") + ")."),
 p("Closing today: InCred Holdings and Veritas Finance. Subscription figures are the exchanges' own tallies relayed by trackers and are revised through the day, so only the closing-day totals are final. Three companies list this morning: TMC Transformers, Integris Medtech and Travelstack Tech (" + L(HBL_IPO, "The Hindu BusinessLine's listing schedule") + ")."),
]))

# ---------------- 5. Top movers
E["groups"].append(g("Top movers - Thursday's board", [
 p("Thursday's verdicts from the official prints: Bharat Electronics led the nine tracked names with a 1.70 per cent gain to 419.00, Bajaj Auto closed unchanged at 10,292.00 and Asian Paints slipped 0.22 per cent to 2,564.30. JSW Steel fell hardest, 3.12 per cent to 1,316.60, with Hindalco at 911.50 (-1.97 per cent) and Kotak Mahindra Bank at 510.20 (-1.32 per cent) behind it (" + L(BHAV, "BSE's official bhavcopy") + ")."),
 chart("BEL+1.70%Bajaj Auto+0.00%Asian Paints-0.22%TCS-0.80%Voltas-0.88%Shriram Fin-1.31%Kotak Bank-1.32%Hindalco-1.97%JSW Steel-3.12%"),
 p("The wider board, Thursday: Swiggy 193.00 (+5.81 per cent), Adani Power 189.80 (+2.21 per cent), Eternal 406.10 (+1.02 per cent), Maruti Suzuki 13,644.00 (+0.92 per cent) and Titan 4,791.20 (+0.50 per cent) led the gainers; Reliance 1,277.75 (-3.29 per cent), HCLTech 1,559.45 (-2.72 per cent), Infosys 1,225.00 (-2.10 per cent), Wipro 200.00 (-1.96 per cent) and Trent 3,234.75 (-1.77 per cent) led the falls. These are large names checked against the full file, not a ranking of every stock (" + L(BHAV, "BSE's official bhavcopy") + ")."),
]))

# ---------------- 6. Corporate actions
E["groups"].append(g("Corporate actions", [
 p("Ex-dates today, 11 December: Milkfood and Patanjali Foods both trade ex-dividend for an interim dividend of Rs 1.25 a share. JOJO's split takes each Rs 5 share into five of Rs 1, and Avenique's bonus issue gives six shares for every one held, both with a record date of 11 December (" + L(ETNOW_CA, "ET Now Swadesh's calendar for 11 December") + ")."),
 p("Each entry is taken from ET Now Swadesh's calendar for 11 December, which carries Milkfood's and Patanjali Foods' interim dividends as separate entries at Rs 1.25 a share each, and lists JOJO's 5:1 split and Avenique's 6:1 bonus with a record date of 11 December (" + L(ETNOW_CA, "ET Now Swadesh's calendar for 11 December") + "). Encube Ethicals listed on Thursday at a 51.71 per cent premium, and three more companies list this morning (" + L(CM_CLOSE, "Capital Market's listing report") + "; " + L(HBL_IPO, "The Hindu BusinessLine's listing schedule") + ")."),
]))

# ---------------- 7. Finance Goldmine
E["groups"].append(g("Finance Goldmine", [
 p("Core inflation. The consumer price index has a headline number and a core number, and they told different stories on Thursday. Headline prices fell 0.1 per cent in November, because energy fell 4.6 per cent and gasoline 8.6 per cent; core, which strips out food and energy, rose 0.2 per cent on the month and 2.9 per cent over the year. Central banks watch the core measure because fuel prices swing back, and this week the market sold the headline's fall and bought the core's stickiness (" + L(BLS, "the BLS release") + ")."),
 p("A neocloud. A neocloud is a company that builds data-centre capacity for artificial intelligence and rents it out, rather than owning the models or the applications. CoreWeave, Nebius, IREN and Applied Digital are the names the market groups together, and Nscale is the one that just stalled. The distinguishing feature is the financing: the buildings and the chips are paid for with debt, so a rise in US rates raises the cost of the next campus before a single chip is installed (" + L(NSCALE, "GuruFocus' report via Yahoo Finance") + ")."),
 p("Why guidance moves a share price more than a year's revenue. Adobe's revenue for the year just closed rose 12 per cent and its operating cash flow was a record, and the shares still fell. A subscription business is valued on the base it will bill next year, so the market looked past the $26.64 billion it collected and at the 3 per cent growth the company said it expects in the recurring base it starts the new year with. When a company's own forecast of its next twelve months is lower than the growth it has just delivered, the shares re-rate on the forecast, not the results (" + L(ADOBE_PDF, "Adobe's results release") + "; " + L(SC_US, "Sharecast's US close") + ")."),
 p("Annualised recurring revenue. A subscription company bills a base of customers every month or year, and annualising that base on the last day of the period gives the run-rate the next twelve months start from. Adobe exited the year at $28.10 billion, up 9.5 per cent, and then guided that base to grow about 3 per cent. ARR is not revenue and not cash: it is a contracted run-rate that can fall if customers cancel, and it says nothing about what it costs to keep them, which is why this paper prints the base, the growth in it and the company's own expectation for it side by side (" + L(ADOBE_PDF, "Adobe's results release") + ")."),
]))

# ---------------- 8. AI Race
E["groups"].append(g("AI Race", [
 p("Nscale stopped work on Anthropic's West Virginia campus. Nscale said late on Wednesday, New York time, that it will delay the campus that anchors a $45 billion, six-year compute commitment from Anthropic, because full financing is not yet secured and market conditions are slowing the process. The company will wind down and eventually pause work at the Monarch Project, which was reportedly being built under a compute supply agreement with Anthropic (" + L(NSCALE, "GuruFocus' report via Yahoo Finance") + ")."),
 p("The neocloud complex sold off. CoreWeave fell about 2 per cent before the open, Nebius more than 2 per cent, IREN about 3 per cent, Applied Digital nearly 2 per cent and Oracle less than 1 per cent. The common thread is borrowing: these companies fund construction with debt, so a Federal Reserve that has just raised rates and projected more makes every future campus more expensive, and a delayed project reads as evidence that the money is getting harder to raise (" + L(NSCALE, "GuruFocus' report via Yahoo Finance") + ")."),
 p("The other side of the ledger was Broadcom. Broadcom's fourth-quarter revenue rose 97 per cent to $35.4 billion, with AI semiconductor revenue more than tripling to $22.3 billion and current-quarter revenue guided to about $38.7 billion, and the shares closed firmly higher on a day when the Nasdaq fell 3 per cent. Nvidia fell 6.04 per cent to $125.57 after a delayed quarterly filing with the Securities and Exchange Commission, and its chief executive Jensen Huang attended a confidential House Intelligence Committee hearing on concerns about AI chips reaching China (" + L(SC_US, "Sharecast's US close") + ")."),
]))

# ---------------- 9. One concept
E["groups"].append(g("One concept: anchoring", [
 p("The experiment. In 1974 Amos Tversky and Daniel Kahneman asked people to estimate the share of African countries in the United Nations. Before they answered, each participant watched a wheel of fortune spin and stop on a number the experimenters had fixed at either 10 or 65. The median guess of those who saw 10 was 25 per cent; of those who saw 65, 45 per cent. The number on the wheel had nothing to do with the question, and it still moved the median answer by twenty points (" + L(ANCHOR, "Tversky and Kahneman's study in Science") + ")."),
 p("Why it matters in a market. A price you have already seen becomes the reference for the next one. What someone paid for a share, the level an index reached in January, the first number in a negotiation: each works like the wheel, and the estimates that follow gather around it whether or not it says anything about value. It is why a holder who bought at 1,400 finds 1,316 hard to sell and tempting to average, while a buyer with no position finds the same price neither."),
 p("How to read it. Ask what the number you are comparing against is evidence of. A published trigger, a stop or a multiple of earnings is a claim about the business that can be checked; the last price you saw is a fact about the past and nothing more. When a view moves only because a number moved, the number is the anchor talking (" + L(ANCHOR, "the same study") + ")."),
]))

# ---------------- 10. Setup board
sb_text = ("Open lines, BSE official closes, Thursday 10 December: <b>Kotak Mahindra Bank</b> 510.20 (-1.32%) - trigger holds, thirty-second session above 437.55; the close is 16.6% above it and the line has not triggered (day's low 509.60); stop far away at 420, 17.7% below the close. <b>ONGC</b> 221.30 (-0.20%) - twentieth session below the 228 breakout line (high 222.95, 2.2% short of it), the coil floor 218.50 intact but only 1.28% below the close (low 220.90, 1.10% above the floor), the tightest test so far. <b>JSW Steel</b> 1,316.60 (-3.12%) - target 1,370 untouched and now 4.1% away; the day's low of 1,312.00 held 13.2% above the 1,158.95 floor, and the published worst-fill ratio is unchanged at 2.33:1. <b>Hindalco</b> 911.50 (-1.97%) - the close has slipped into the 911-912 zone from above and the day's low sat on 911.00; no stop was published, so nothing ends. Ledger: <b>HCLTech</b> 1,559.45 (-2.72%), resolved earlier at the 1,468.00 exit; <b>Infosys</b> 1,225.00 (-2.10%). Shelved: <b>Voltas</b> 1,224.40 (-0.88%); <b>Tech Mahindra</b> 947.95 (-1.74%).")
jsw_svg = ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Thursday close marked">'
 '<text x="8" y="44" font-size="23">JSW Steel</text>'
 '<line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
 '<circle cx="493.4" cy="38" r="10" fill="#172b3c"/>'
 '<text x="204.5" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
 '<text x="591.3" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
 '<text x="493.4" y="18" font-size="19" text-anchor="middle">Thu close 1,316.60</text>'
 '<text x="397.9" y="82" font-size="19" text-anchor="middle" fill="#64748b">4.1% to the target</text></svg>')

E["groups"].append(g("Setup board", [
 p("Thursday's closes against the open lines; nothing resolved, no target or stop hit, and no new setup published. Kotak's trigger is unhit for a thirty-second session: the close has stayed above the price that would activate the line every session since it published, and Thursday's 510.20 is 16.6 per cent above the 437.55 trigger (day's low 509.60). ONGC closed 221.30, a twentieth session below the 228 breakout line, with the 218.50 coil floor intact but only 1.28 per cent below the close and the day's low 1.10 per cent above it, the tightest test of the floor so far (range 220.90 to 222.95). JSW Steel closed 1,316.60, down 3.12 per cent, with its 1,370 target untouched and now 4.1 per cent away, and the day's low of 1,312.00 still 13.2 per cent above the 1,158.95 floor. Hindalco closed 911.50, slipping into the 911-912 zone from above, with the day's low on 911.00; it is a watchlist line with no published stop, so nothing ends, and the close is stated without inference (" + L(BHAV, "BSE's official bhavcopy") + ")."),
 p("Ledger and shelved lines: HCLTech closed 1,559.45 (-2.72 per cent) and Infosys 1,225.00 (-2.10 per cent); Voltas, shelved, 1,224.40 (-0.88 per cent); Tech Mahindra, shelved, 947.95 (-1.74 per cent). Voltas and Tech Mahindra were not re-scored. At a 228 fill ONGC still pays 10.75 against 9.50 of risk, 1.13:1, below the 1:2 screen, so the line stays on watch and not on the board. Cash-only swing setups under Rs 1,500 a share; research, not advice. The vocabulary: a trigger is the price that would activate a line, the coil floor its lower bound, the breakout line the level above which a move resumes, and the zone the band a close must hold."),
 chart(sb_text),
 chart(jsw_svg),
]))

# ---------------- 11. How the board scores
E["groups"].append(g("How the board scores", [
 rows([
  {"n": "1", "title": "No prior-day stop trade", "detail": "A setup activates only if the zone fills before any prior-day trade at or below the stop; a stop touched first kills the line before entry."},
  {"n": "2", "title": "Worst fill in the zone", "detail": "Entry is assumed at the worst price inside the published zone, not the best."},
  {"n": "3", "title": "R:R on the worst fill", "detail": "Reward-to-risk is computed from the worst fill to the published stop and target; lines that fail stay on the watchlist, not the board."},
  {"n": "4", "title": "Resolution only", "detail": "Every published setup stays on the board until its target or its stop resolves it; resolved lines move to the ledger with gross and net (0.3% cost convention)."},
 ]),
]))

# ---------------- 12. The week ahead
E["groups"].append(g("The week ahead", [
 rows([
  {"n": "1", "title": "Fri 11 Dec", "detail": "The International Energy Agency publishes its monthly oil market report at 09:00 GMT (" + L(EDGE_ASIA, "the IEA's schedule via The Edge") + "). TMC Transformers, Integris Medtech and Travelstack Tech list on the exchanges this morning (" + L(HBL_IPO, "The Hindu BusinessLine's listing schedule") + "), and the assemblies of Rajasthan, Haryana, Sikkim, Tripura and Nagaland are listed to take up the ratification resolution (" + L(NEWS9, "News9Live's ratification tracker") + "). On the corporate calendar Milkfood and Patanjali Foods trade ex-dividend for an interim dividend of Rs 1.25 a share, JOJO splits each Rs 5 share into five of Rs 1, and Avenique's 6:1 bonus issue has its record date (" + L(ETNOW_CA, "ET Now Swadesh's calendar") + ")."},
  {"n": "2", "title": "Sat 12 Dec", "detail": "The Ministry of Statistics' advance release calendar lists the November consumer price index for 12 December (" + L("https://mospi.gov.in/release-calendar", "MoSPI's advance release calendar") + ")."},
  {"n": "3", "title": "Mon 14 Dec", "detail": "Social Worth Technologies and Lalbaba Engineering close their IPOs (" + L(CM_CLOSE, "Capital Market's subscription data") + ")."},
  {"n": "4", "title": "Wed 16 Dec", "detail": "The EU-India free trade agreement is scheduled to be signed in Brussels; the European Parliament's consent and the Council's decision on conclusion follow (" + L(COUNCIL, "the Council's release") + ")."},
 ]),
]))

# ---------------- 13. Notes on this edition
E["groups"].append(g("Notes on this edition", [
 bullets([
  "Sources read for this edition: the Bureau of Labor Statistics' November consumer price release; RTTNews' and Sharecast's US close reports; Sharecast's European close and The Edge's Asia wrap, taken from the exchanges' own pages; Capital Market, CNBC-TV18, The Hindu BusinessLine and PTI for the Indian session, the flows and the rupee; Reuters via Kitco and Dow Jones Market Data for gold; the Hindu BusinessLine's IPO schedule for Friday's listings and News9Live's tracker for the ratification calendar; Tversky and Kahneman's 1974 study in Science for the concept; the Times of India's account of PTI's ratification reporting and The Hindu's report on the four states that voted on Thursday; GuruFocus via Yahoo Finance for the Nscale delay and the neocloud moves; Adobe's fourth-quarter and full-year results release for the company's own figures and targets; Dow Jones Market Data's settlement note for gold and Xinhua's settlement report for oil; Capital Market for the IPO and listing data; ET Now Swadesh for the corporate-actions calendar; and the BSE bhavcopy for every individual stock print and percentage in this paper.",
  "Four source conflicts were resolved and are recorded here. The NSE breadth is printed as 1,306 advanced and 2,297 declined, the tally in The Hindu BusinessLine's report of the exchange data; Capital Market's quick-session report has the same two numbers with the words swapped, and CNBC-TV18's 1:2 ratio is not used. The Sensex point change is printed as 672.68, which is Wednesday's 84,512.45 against Thursday's 83,839.77; Capital Market printed 672.89, which does not reconcile with its own index level. The rupee is printed at 92.75 and 17 paise, the figure in two PTI-fed reports, against CNBC-TV18's 92.77 and 24 paise. Gold is printed as the December front-month settlement of $3,722.20; Thursday's edition carried February futures at $3,868.20, a different contract month, so the two figures are not a like-for-like daily change and should not be compared as one.",
  "Every percentage attached to an individual Indian stock in this paper is computed from the official bhavcopy's close against its previous close, not taken from a report's intraday figure. Reliance is printed at 1,277.75 and -3.29 per cent on that basis throughout, and the reports' \"nearly 4 per cent\" is not used. The setup board, its reference prices and the JSW Steel chart are all built from the same Thursday file, so no stock is printed at two different closes.",
  "The ratification item is written from events only. PTI's reporting, citing sources, expects presidential assent by 16 December and a delimitation commission to be constituted later this month; those are expectations about the future and are not printed as facts, and the 16 December date in the week ahead is the EU-India signature, not the assent. The Fed's projected path is described as the committee's published projection, not as a decision it has taken.",
  "This paper reports and explains; it does not predict.",
 ]),
 p("See you tomorrow."),
]))

out = {"day": 67, "meta": {"date": "Friday 11 December 2026", "short": "Fri 11 Dec", "longread": "67"}, "edition": E}

txt = []
for grp in E["groups"]:
    for b in grp["blocks"]:
        for k in ("html", "svg"):
            if k in b:
                txt.append(re.sub(r"<[^>]+>", " ", b[k]))
        for it in b.get("items", []):
            if isinstance(it, dict):
                txt.append(it.get("title", "") + " " + it.get("detail", ""))
            else:
                txt.append(it)
words = len(" ".join(txt).split())
E["fact"] = E["fact"].replace("WORDS", "{:,}".format(words))
json.dump(out, open("editions-src/day-67.json", "w"), indent=1, ensure_ascii=False)
print("approx words:", words)
