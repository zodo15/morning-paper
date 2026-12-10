import json, re

E = {
 "fact": "Edition 66. Thursday 10 December 2026. This edition runs WORDS words. The Federal Reserve raised its policy rate a quarter point to 4.00-4.25% and its own projections put the median rate higher at the end of 2027 than it is today; the Council of the European Union authorised the signing of the bloc's free trade agreement with India, set for 16 December in Brussels; eight of the 28 state legislatures have now ratified the delimitation and women's-reservation amendment; and Nvidia filed its delayed quarterly report less than an hour before the deadline. The long read: HCL.",
 "intro": "The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. The long read: HCL - six engineers who left a Delhi calculator division in 1976, a calculator business run only because a computer needed a licence, the American venture that failed, and the 441.1 million pound purchase that turned a hardware maker into a services company.",
 "groups": []
}

def p(html): return {"t": "p", "html": html}
def chart(svg): return {"t": "chart", "svg": svg}
def rows(items): return {"t": "rows", "items": items}
def bullets(items): return {"t": "bullets", "items": items}
def g(heading, blocks): return {"heading": heading, "blocks": blocks}

A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="%s" %s>%s</a>' % (href, A, label)

FED = "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm"
SEP = "https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm"
COUNCIL = "https://www.consilium.europa.eu/en/press/press-releases/2026/12/09/eu-india-council-greenlights-signature-of-historic-free-trade-agreement/"
MC_FTA = "https://www.moneycontrol.com/news/business/india-eu-set-to-sign-fta-tariff-cuts-ahead-but-green-compliance-costs-stay-14099921.html"
IANS = "https://ianslive.in/14-state-nod-in-sight-womens-quota-delimitation-bill-may-become-law-early-next-week--20261209214803"
GUJ = "https://theprint.in/india/special-gujarat-assembly-session-on-dec-10-to-ratify-delimitation-quota-bill-5000-women-to-attend/3122308/"
ODI = "https://thesamaja.com/en/national-news/special-odisha-assembly-session-on-dec-10-to-ratify-bill-linked-to-delimitation-womens-quota"
BI = "https://www.businessinsider.com/nvidia-files-delayed-10q-quarterly-report-2026-12"
AXIOS = "https://www.axios.com/2026/12/09/nvidia-10q-earnings-filing-delayed"
CNBC_NV = "https://www.cnbc.com/2026/12/09/nvidia-files-delayed-10-q-after-jensen-huang-return.html"
REUTERS_OIL = "https://www.investing.com/news/commodities-news/oil-edges-lower-as-us-crude-and-fuel-inventories-rise-5075188"
RTT = "https://www.rttnews.com/3721909/u-s-stocks-close-little-changed-following-post-fed-volatility.aspx"
NDTV = "https://www.ndtvprofit.com/markets/stock-market-today-sensex-nifty-50-gift-nifty-gold-rate-today-silver-prices-crude-oil-prices-9-december-2026-12437502"
ET_MKT = "https://economictimes.indiatimes.com/markets/stocks/news/eternal-hcl-tech-adani-enterprises-ongc-among-top-gainers-and-losers-on-nifty-and-sensex-on-wednesday/articleshow/136591652.cms"
CM_IT = "https://www.capitalmarket.com/markets/news/post-session-news/quick-wrap-nifty-it-index-gains-1-41/1753929"
CNBC_FII = "https://www.cnbctv18.com/market/fiis-return-to-buying-indian-stocks-with-rs3412-crore-purchases-after-rs10230-crore-sell-off-on-tuesday-20051606.htm"
ET_RUPEE = "https://economictimes.indiatimes.com/markets/forex/forex-news/rupee-ends-flat-forward-premiums-slip-with-focus-turning-to-fed-decision/articleshow/136589157.cms"
ASIA = "https://renews.am/en/news/asian-stocks-down-09-12-26"
EDGE_ASIA = "https://edgeconsultancykw.com/asia-market-wrap-9-december-2026/"
EU_MKT = "https://www.marketwatch.com/data-news/european-stocks-break-three-day-dropping-streak-944ec398-734a9a1cacad"
FTSE = "https://global.morningstar.com/en-gb/news/alliance-news/1796835914208678000/london-market-close-ftse-100-makes-progress-ahead-of-us-rate-call"
CEO_ECON = "https://ceoeconomy.com/article/markets-wrap-2026-12-09"
MC_ETERNAL = "https://www.moneycontrol.com/news/business/markets/eternal-shares-surge-7-to-all-time-high-as-swiggy-jumps-10-on-easing-competition-in-quick-commerce-14099662.html"
CNBC_ETERNAL = "https://www.cnbctv18.com/market/eternal-share-price-surges-kotak-sets-450-target-on-easing-quick-commerce-competition-20051117.htm"
ET_ETERNAL = "https://economictimes.indiatimes.com/markets/stocks/news/eternal-overtakes-itc-bajaj-auto-in-market-cap-nears-rs-4-lakh-crore-after-42-rally-in-2026/articleshow/136594279.cms"
ET_INCRED = "https://economictimes.indiatimes.com/markets/ipos/fpos/kkr-backed-incred-holdings-ipo-day-1-rs-1494-cr-issue-booked-2-so-far-check-price-band-lot-size-and-key-details/articleshow/136585806.cms"
HDFCSKY = "https://hdfcsky.com/news/incred-holdings-ipo-subscription-status-day-1"
ET_VERITAS = "https://economictimes.indiatimes.com/markets/ipos/fpos/veritas-finance-incred-holdings-ipos-day-1-check-subscription-status-price-bands-and-key-details-about-the-issues/articleshow/136585342.cms"
CA = "https://stocks.events/date/10-Dec-2026"
BHAV = "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261209_F_0000.CSV"
GWORK = "https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace"
GCNBC = "https://www.cnbc.com/2026/12/09/google-gemini-minis-ai-agents.html"
GVB = "https://venturebeat.com/orchestration/google-launches-its-gemini-agent-for-workspace-with-support-for-anthropic-openai-and-new-minis-for-individual-employees"
GBLOG = "https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/"
BLS = "https://www.bls.gov/schedule/news_release/cpi.htm"
MOSPI = "https://www.mospi.gov.in/uploads/documents/releaseCalender/1774849665042-ADVANCE_RELEASE_CALENDAR_2026_27_FINAL.pdf"
HELIOUS = "https://helious.io/calendar/2026-w51"
INDINF = "https://indiainflation.com/release-calendar"

# ---------------- 1. The 5-minute lead route
E["groups"].append(g("The 5-minute lead route", [
 p("The Fed raised rates and its own projections say more are coming. The Federal Reserve lifted its target range by a quarter point to 4.00-4.25%% on Wednesday by a 12-0 vote, and the projections published with the decision put the median rate at 4.6%% at the end of 2027 against 4.1%% at the end of this year (%s; %s)." % (L(FED, "the Fed's statement"), L(SEP, "the projections"))),
 p("The EU cleared the India trade deal for signature. The Council of the European Union authorised signing the free trade agreement on Wednesday, and its provisional application, with the signature set for 16 December in Brussels; India will fully liberalise 93%% of the current trade value of EU imports and the EU 91.4%% of imports from India (%s)." % L(COUNCIL, "the Council's release")),
 p("Eight states have ratified. Arunachal Pradesh and Meghalaya approved the delimitation and women's-reservation amendment on Wednesday, taking the count to eight of the 14 needed, with Odisha and Gujarat holding special sessions today (%s; %s)." % (L(IANS, "IANS' report"), L(GUJ, "PTI's report on Gujarat"))),
 p("Nvidia filed, with minutes to spare. The delayed quarterly report arrived on Wednesday less than an hour before the deadline, and it confirms that the Securities and Exchange Commission and the Departments of Justice and Commerce are investigating the company's dealings with Megaspeed and its chief executive's relationships (%s; %s)." % (L(BI, "Business Insider's account of the filing"), L(AXIOS, "Axios' report"))),
 p("Oil closed at a two-week low. Brent settled at $89.70 a barrel, down 1.16%%, after a larger-than-expected build in US crude and fuel inventories, with attacks on commercial shipping near the Strait of Hormuz keeping a floor under prices (%s)." % L(REUTERS_OIL, "Reuters' settlement report")),
 p("Markets. The Sensex closed at 84,512.45 (+0.13%%) and the Nifty at 25,963.35 (+0.11%%), with the IT index up 1.41%% and breadth negative; in the United States the S&P 500 ended flat, the Dow a shade lower and the Nasdaq up 0.2%% (%s; %s)." % (L(NDTV, "NDTV Profit's close report"), L(RTT, "RTTNews' close report"))),
 p("The week ahead. US consumer prices for November are due today at 7:00 pm IST, Odisha and Gujarat hold their ratification sessions, and the India-EU agreement is set for signature in Brussels on 16 December (%s; %s)." % (L(BLS, "the BLS release schedule"), L(COUNCIL, "the Council's release"))),
]))

# ---------------- 2. Front page
E["groups"].append(g("Front page", [
 p("1. The Fed's quarter point. The Federal Reserve raised its target range for the federal funds rate by a quarter percentage point to 4.00-4.25%% on Wednesday, by a 12-0 vote, and said inflation %s and that %s. The projections published with the decision show the median participant's rate at 4.6%% at the end of 2027, against a 4.1%% median in September; the median for this year is 4.1%%, for 2028 4.1%% and for 2029 3.6%%, with a longer-run estimate of 3.4%%. Median inflation on the personal consumption measure is put at 3.7%% this year and 2.4%% next, unemployment at 4.1%% and 4.2%%, and growth at 2.9%% and 2.5%% (%s; %s)." % ('remains elevated', 'the Committee will deliver price stability', L(FED, "the FOMC statement"), L(SEP, "the Summary of Economic Projections"))),
 p("2. The green light from Brussels. The Council of the European Union authorised the signing of the free trade agreement with India on Wednesday, and its provisional application pending entry into force. The Council calls it the largest trade agreement either party has concluded, covering a trade relationship worth about 180 billion euros a year. India will fully liberalise 93%% of the current trade value of EU imports and partially liberalise a further 3.6%%, 96.6%% in total; the EU will fully liberalise 91.4%% of imports from India, with partial liberalisation taking coverage to almost 99%%. Indian tariffs on EU cars fall from as much as 110%% to 10%% with an annual quota of 250,000 vehicles, on machinery and electrical equipment from as much as 44%% to zero, on pharmaceuticals from 11%% to zero and on chemicals from as much as 22%% to zero; wine goes from 150%% to 20-30%%, spirits from as much as 150%% to 40%%, beer from 110%% to 50%%, and olive oil to zero. Some products phase in over three, five or seven years, and the Council says EU exporters are expected to save about 4 billion euros a year once the deal is in force (%s). It is authorisation to sign, not entry into force: the signature is due on 16 December in Brussels, then the European Parliament's consent, then the Council's decision on conclusion. India's own reading is narrower. Moneycontrol reports that steel and aluminium still face emissions requirements under the bloc's carbon border mechanism, that textile and apparel exporters face traceability rules including the coming Digital Product Passport, and that the Global Trade Research Initiative puts the cost of emissions-data systems at Rs 20 lakh or more; a commerce ministry official said the deal could let exporters claim credit for carbon costs incurred under India's own carbon credit trading scheme when their border liability is calculated (%s). Prime Minister Narendra Modi leaves today on a four-nation tour and is expected to sign in Brussels on 16 December (%s)." % (L(COUNCIL, "the Council's release"), L(MC_FTA, "Moneycontrol's report"), L(MC_FTA, "Moneycontrol's report"))),
 p("3. The count at eight. Arunachal Pradesh and Meghalaya approved the Constitution (132nd Amendment) Bill, 2026 on Wednesday, taking the number of ratifying states to eight. Andhra Pradesh, Assam, Bihar, Manipur and Madhya Pradesh were the first five, and Maharashtra followed on 8 December. The amendment needs 14 of the 28 state legislatures under Article 368. Odisha and Gujarat hold special sessions today, Uttarakhand is likely to convene one, and Goa, Sikkim, Tripura and Nagaland are listed for 11 December, when Uttar Pradesh's session also opens. The Centre expects the threshold to be crossed this week, with presidential assent possibly early next week and a Delimitation Commission to follow under the Delimitation Act, 2026 (%s; %s; %s)." % (L(IANS, "IANS' report"), L(GUJ, "PTI's report on Gujarat"), L(ODI, "PTI's report on Odisha"))),
 p("4. Nvidia files. Nvidia lodged its delayed Form 10-Q with the Securities and Exchange Commission on Wednesday, less than an hour before the deadline set by the five-day extension it had claimed (%s). The company had said it needed more time after identifying material weaknesses in its financial reporting guardrails, in connection with an investigation into chief executive Jensen Huang's relationship with a former Megaspeed International executive (%s)." % (L(AXIOS, "Axios' report"), L(BI, "Business Insider's account"))),
 p("5. What the filing said. The report confirms that the Securities and Exchange Commission and the Departments of Justice and Commerce are investigating the company's dealings with Megaspeed and the chief executive's relationships. It says the board reinstated Huang after deciding that his lack of candor about those relationships did not extend to any other aspect of his performance, and that senior White House staff assured the board the government had no evidence he had broken any law and no national security concern about his return. Nvidia says it is reviewing certain deliveries in Taiwan involving one customer, that it will self-report if it finds export-control violations, and that potential fines and penalties are reasonably possible and could be material (%s)." % L(BI, "Business Insider's account of the filing")),
 p("6. Oil's two-week low. Brent crude settled at $89.70 a barrel, down $1.05 or 1.16%%, its lowest close in more than two weeks, after a larger-than-expected build in US crude and fuel inventories. West Texas Intermediate settled at $82.01, down 28 cents or 0.34%%. Attacks on commercial shipping in the Strait of Hormuz kept a floor under prices (%s)." % L(REUTERS_OIL, "Reuters' settlement report")),
 p("7. Eternal's record close. Eternal closed at 402.00, up 6.18%%, after touching 405.60, and Swiggy closed at 182.40, up 3.64%%, after trading as high as 193.35, on reports that competition in quick commerce is easing as Swiggy trims Instamart's presence; Kotak Institutional Equities put a Rs 450 target on Eternal. Eternal's market value passed ITC's and Bajaj Auto's (%s; %s; %s; %s)." % (L(MC_ETERNAL, "Moneycontrol's report"), L(CNBC_ETERNAL, "CNBC-TV18's report"), L(ET_ETERNAL, "The Economic Times' report"), L(BHAV, "BSE's official bhavcopy"))),
]))

# ---------------- 3. Markets
E["groups"].append(g("Markets", [
 p("India, Wednesday: the Sensex closed at 84,512.45, up 105.51 points or 0.13%%, and the Nifty 50 at 25,963.35, up 28.00 points or 0.11%%, against Tuesday's 84,406.94 and 25,935.35. The Bank Nifty closed at 64,295.95, up 0.22%%. The Nifty Midcap 100 slipped 0.13%% while the Smallcap 100 rose 0.78%%, and the India VIX added 0.06%% to 14.44. Breadth was negative: of 3,748 stocks traded on the BSE, 1,948 fell, 1,669 rose and 131 were unchanged, and on the Nifty 50 thirty stocks declined against twenty that gained (%s; %s)." % (L(NDTV, "NDTV Profit's close report"), L(ET_MKT, "The Economic Times' close report"))),
 p("The sector board. The Nifty IT index rose 1.41%% to 35,143.75, with HCL Technologies up 3.41%% at 1,603.00 on the official prints, Mphasis up 2.66%% and Infosys up 1.73%%; the Nifty PSU Bank index added 1.36%%. Realty fell 1.24%% and consumer durables about 2%% (%s; %s)." % (L(CM_IT, "Capital Market's index wrap"), L(BHAV, "BSE's official bhavcopy"))),
 p("Flows, provisional: foreign investors bought a net Rs 3,412.23 crore of Indian shares on Wednesday, having bought Rs 21,051.96 crore and sold Rs 17,639.73 crore, and domestic institutions sold a net Rs 654.44 crore, after Tuesday's net foreign sale of Rs 10,230.39 crore (%s)." % L(CNBC_FII, "CNBC-TV18's report of the provisional data")),
 p("Rupee: the rupee closed at 92.53 per dollar against 92.5350 the previous session, little changed, with the one-year forward implied yield down 7 basis points at 4.59%% (%s)." % L(ET_RUPEE, "Reuters' report")),
 p("United States, Wednesday: the S&P 500 closed at 7,258.07, up 0.99 points or less than a tenth of a per cent, the Dow at 50,735.17, down 3.63 points, and the Nasdaq at 24,063.38, up 37.28 points or 0.2%%. The averages spent the session crossing the unchanged line before the Federal Reserve's decision and then settled close to where they started (%s)." % L(RTT, "RTTNews' close report")),
 p("Asia and Europe, Wednesday: Tokyo's Nikkei 225 fell 1.10%% to 59,354.99 and the TOPIX 0.57%% to 3,870.89, Shanghai slipped 0.12%% to 3,635.07, Hong Kong's Hang Seng 0.49%% to 22,443.29, and Seoul's Kospi 1.27%%, the steepest fall among the region's main indexes (%s; %s). In Europe the Stoxx 600 rose 0.43%% to 656.02 and the DAX 0.84%% to 25,975.26, while London's FTSE 100 also gained, with Melrose up sharply after a bid approach (%s; %s)." % (L(ASIA, "ReNews' Asian close table"), L(EDGE_ASIA, "The Edge's Asia wrap"), L(EU_MKT, "MarketWatch's European close"), L(FTSE, "Alliance News' London close"))),
 p("Commodities and rates: February gold futures settled at $3,868.20 an ounce, up 1.87%%. Treasury yields fell, the two-year to 4.78%% and the ten-year to 4.92%%, down 5 and 9 basis points, leaving the spread between them at 14 basis points, and the dollar index slipped 0.15%% to 104.58 (%s)." % L(CEO_ECON, "CME and Treasury settlement data via CEO Economy's markets wrap")),
]))

# ---------------- 4. IPOs
E["groups"].append(g("IPOs", [
 p("Day one for the two lenders. InCred Holdings, a Rs 1,494 crore issue at Rs 123 to Rs 130, closed its first day 0.36 times subscribed, with the retail portion at 0.05 times and the institutional portion at 0.67 times (%s; %s). Veritas Finance, a Rs 1,183.57 crore issue at Rs 333 to Rs 351 that includes an offer for sale of Rs 283.57 crore, closed its first day at about 0.01 times, with retail demand effectively nil (%s). Both issues close on 11 December." % (L(ET_INCRED, "The Economic Times' report"), L(HDFCSKY, "HDFC Sky's subscription tracker"), L(ET_VERITAS, "The Economic Times' report"))),
 p("Closing today: Mehta Hitech Industries, which was 1.31 times subscribed on its first day at Rs 22 a share for a Rs 153.50 crore issue. Milestone Gears is also scheduled to close this week."),
 p("Listings: TMC Transformers (India), Integris Medtech and Travelstack Tech, which closed on Tuesday at 3.32 times, 1.95 times and 0.96 times, list on 11 December. Mehta Hitech Industries and Milestone Gears are scheduled to list on 15 December."),
]))

# ---------------- 5. Top movers
E["groups"].append(g("Top movers - Wednesday's board", [
 p("Wednesday's verdicts from the official prints: TCS led the nine tracked names with a 0.99%% gain to 2,693.00, followed by Bharat Electronics at 412.00 (+0.73%%) and JSW Steel at 1,359.00 (+0.67%%). Asian Paints fell hardest, 0.84%% to 2,569.85, with Voltas at 1,235.30 (-0.67%%) and Kotak Mahindra Bank at 517.00 (-0.19%%) behind it (%s)." % L(BHAV, "BSE's official bhavcopy")),
 chart("TCS+0.99%BEL+0.73%JSW Steel+0.67%Shriram Fin+0.33%Hindalco+0.29%Bajaj Auto+0.17%Kotak Bank-0.19%Voltas-0.67%Asian Paints-0.84%"),
 p("The wider board, Wednesday: HCLTech 1,603.00 (+3.41%%), Infosys 1,251.30 (+1.73%%), Wipro 204.00 (+1.09%%), Tech Mahindra 964.75 (+0.88%%) and Sun Pharmaceutical 1,927.30 (+0.81%%) led the gainers; Titan 4,767.45 (-1.09%%), Bharti Airtel 2,016.00 (-0.88%%), Maruti Suzuki 13,520.00 (-0.74%%) and Adani Power 185.70 (-0.70%%) led the falls. Eternal and Swiggy were the session's stories, at 402.00 (+6.18%%) and 182.40 (+3.64%%) on easing quick-commerce competition. These are large names checked against the full file, not a ranking of every stock (%s)." % L(BHAV, "BSE's official bhavcopy")),
]))

# ---------------- 6. Corporate actions
E["groups"].append(g("Corporate actions", [
 p("Ex-dates today, 10 December: S.P. Apparels' split of its Rs 10 shares into five of Rs 2, with the record date the same day, and Kapston Services' split of Rs 5 shares into five of Rs 1. Alldigi Tech's buyback has its record date today (%s)." % L(CA, "Stocks.events' corporate-actions calendar for 10 December")),
 p("Board meetings today: Galaxy Surfactants on a split or consolidation, Oricon Enterprises on a buyback, HDB Financial Services and Abans Financial Services on fund raising, and Parin Enterprises on a bonus issue. On the listing calendar, TMC Transformers (India), Integris Medtech and Travelstack Tech begin trading on 11 December (%s)." % L(CA, "Stocks.events' corporate-actions calendar for 10 December")),
]))

# ---------------- 7. Finance Goldmine
E["groups"].append(g("Finance Goldmine", [
 p("A material weakness. Nvidia's filing says the company identified material weaknesses in its financial reporting guardrails. In accounting language a material weakness is a deficiency, or a combination of them, in internal control over financial reporting such that there is a reasonable possibility that a material misstatement of the statements would not be prevented or detected on time. It is a statement about the controls, not about the numbers: the filing did not restate the quarter (%s)." % L(BI, "Business Insider's account of the filing")),
 p("Ex-date and record date. S.P. Apparels' split carries an ex-date of 10 December and a record date of the same day. The record date is the day the company looks at its register to decide who is entitled; the ex-date is the first session on which a buyer no longer carries that entitlement. When the two coincide, a buyer on 9 December is on the register and receives the new shares, and a buyer on 10 December does not (%s)." % L(CA, "Stocks.events' corporate-actions calendar")),
 p("Provisional and confirmed flows. The foreign and domestic flow numbers published each evening, such as Wednesday's net foreign purchase of Rs 3,412.23 crore, are provisional exchange figures and are revised. The confirmed figures come later from the depositories, which is why this paper labels the evening numbers provisional every time it prints them (%s)." % L(CNBC_FII, "CNBC-TV18's report of the provisional data")),
]))

# ---------------- 8. AI Race
E["groups"].append(g("AI Race", [
 p("Google put agents inside the office suite. Google began a global rollout of its Gemini agent on Wednesday and introduced minis, AI co-workers that hold their own corporate email addresses, calendars and Drive accounts, work inside shared documents and group chats, and can be given ongoing responsibilities. Companies decide what each mini can reach, and Google's product director for Cloud AI, Jamie de Guerre, described the access as what a team would share with a new employee (%s; %s)." % (L(GWORK, "Google Workspace's announcement"), L(GCNBC, "CNBC's report"))),
 p("The models are not all Google's. The agent is built around Gemini 4 Neon, one of Google's own models, but businesses can run Anthropic's Claude inside it, and OpenAI's models enter preview next week. It works across Microsoft 365, Slack and Salesforce as well as Google's own apps, and most users let Google choose the model for each task by quality, speed and cost (%s; %s)." % (L(GCNBC, "CNBC's report"), L(GVB, "VentureBeat's report"))),
 p("The commercial shape. Businesses pay by monthly subscription or by usage, and individual minis do not count as extra paid seats. Google Cloud expects the release to contribute to Cloud revenue this quarter, and the launch is aimed at Microsoft's Copilot Cowork and Anthropic's Claude Cowork, with OpenAI's Dots the consumer-facing comparison. Sundar Pichai has said agents will operate as a unifying layer across Google's products (%s; %s)." % (L(GCNBC, "CNBC's report"), L(GBLOG, "Google's announcement of the global expansion"))),
]))

# ---------------- 9. One concept
E["groups"].append(g("One concept: the dot plot", [
 p("The problem it solves. A rate decision says where policy is today; markets also want to know where the committee thinks it is going. Four times a year the Federal Reserve publishes a Summary of Economic Projections in which each participant writes down a path for the federal funds rate, and the chart of those individual dots is what the market calls the dot plot (%s)." % L(SEP, "the Fed's projections materials")),
 p("This week's dots. Eighteen participants submitted projections. The median path puts the rate at 4.1%% at the end of this year, 4.6%% at the end of 2027, 4.1%% at the end of 2028 and 3.6%% at the end of 2029, against a longer-run estimate of 3.4%%. The central tendency for 2027 runs from 4.6%% to 4.9%%, and the full range from 3.6%% to 4.9%%. In September the median for the end of 2027 was 4.1%%, so the projected path itself moved up with this decision (%s)." % L(SEP, "the Fed's projections materials")),
 p("How to read it. The dots are individual forecasts made under each participant's own assumption about appropriate policy, not a committee commitment, and the statement that carries the decision promises nothing beyond the move already made. The median is a summary of eighteen opinions, and the spread between them is the part the median hides: this week's 2027 range covers both a cut and two more increases (%s)." % L(SEP, "the Fed's projections materials")),
]))

# ---------------- 10. Setup board
sb_text = ("Open lines, BSE official closes, Wednesday 9 December: <b>Kotak Mahindra Bank</b> 517.00 (-0.19%) - trigger holds, thirty-first session above 437.55; the close is 18.2% above it and the line has not triggered (day's low 513.05); stop far away at 420. <b>ONGC</b> 221.75 (-1.00%) - nineteenth session below the 228 breakout line (high 226.10), the coil floor 218.50 intact but only 1.5% below the close (low 221.65). <b>JSW Steel</b> 1,359.00 (+0.67%) - target 1,370 untouched and now 0.8% away (high 1,360.40); floor 1,158.95 far. <b>Hindalco</b> 929.85 (+0.29%) - closed above the 911-912 zone (range 922.00 to 938.55); no stop was published, so nothing ends. Ledger: <b>HCLTech</b> 1,603.00 (+3.41%), resolved earlier at the 1,468.00 exit; <b>Infosys</b> 1,251.30 (+1.73%). Shelved: <b>Voltas</b> 1,235.30 (-0.67%); <b>Tech Mahindra</b> 964.75 (+0.88%).")
jsw_svg = ('<svg viewBox="0 0 760 125" role="img" aria-label="JSW Steel: floor to target, Wednesday close marked">'
 '<text x="8" y="44" font-size="23">JSW Steel</text>'
 '<line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
 '<circle cx="571.2" cy="38" r="10" fill="#172b3c"/>'
 '<text x="204.5" y="82" font-size="19" text-anchor="middle">floor 1,158.95</text>'
 '<text x="591.3" y="82" font-size="19" text-anchor="middle">target 1,370</text>'
 '<text x="571.2" y="18" font-size="19" text-anchor="middle">Wed close 1,359.00</text>'
 '<text x="386.0" y="82" font-size="19" text-anchor="middle" fill="#64748b">0.8% to the target</text></svg>')
E["groups"].append(g("Setup board", [
 p("Wednesday's closes against the open lines; nothing resolved, no target or stop hit, and no new setup published. Kotak's trigger is unhit for a thirty-first session: the close has stayed above the price that would activate the line every session since it published, and Wednesday's 517.00 is 18.2%% above the 437.55 trigger (day's low 513.05). ONGC closed 221.75, a nineteenth session below the 228 breakout line, with the 218.50 coil floor intact at 1.5%% below the close (range 221.65 to 226.10). JSW Steel closed 1,359.00, its 1,370 target untouched and now 0.8%% away (high 1,360.40). Hindalco closed 929.85, above the 911-912 zone (range 922.00 to 938.55); it is a watchlist line with no published stop, so nothing ends, and the close is stated without inference (%s)." % L(BHAV, "BSE's official bhavcopy")),
 p("Ledger and shelved lines: HCLTech closed 1,603.00 (+3.41%) and Infosys 1,251.30 (+1.73%); Voltas, shelved, 1,235.30 (-0.67%); Tech Mahindra, shelved, 964.75 (+0.88%). Voltas and Tech Mahindra were not re-scored. Cash-only swing setups under Rs 1,500 a share; research, not advice. The vocabulary: a trigger is the price that would activate a line, the coil floor its lower bound, the breakout line the level above which a move resumes, and the zone the band a close must hold."),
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
  {"n": "1", "title": "Thu 10 Dec", "detail": "US November consumer price data at 8:30 AM Eastern, 7:00 PM IST (%s). Odisha and Gujarat hold special ratification sessions, with Uttarakhand likely to convene one (%s; %s). Mehta Hitech Industries closes its IPO. S.P. Apparels and Kapston Services trade ex-split, and Alldigi Tech's buyback has its record date (%s). Prime Minister Modi begins a four-nation tour (%s)." % (L(BLS, "BLS release schedule"), L(IANS, "IANS' report"), L(GUJ, "PTI's report on Gujarat"), L(CA, "Stocks.events' calendar"), L(MC_FTA, "Moneycontrol's report"))},
  {"n": "2", "title": "Fri 11 Dec", "detail": "Goa, Sikkim, Tripura and Nagaland are listed to take up the ratification resolution, and Uttar Pradesh's assembly session opens (%s). InCred Holdings and Veritas Finance close their IPOs, and TMC Transformers (India), Integris Medtech and Travelstack Tech list (%s; %s)." % (L(IANS, "IANS' report"), L(ET_INCRED, "The Economic Times' IPO report"), L(CA, "Stocks.events' calendar"))},
  {"n": "3", "title": "Sat 12 Dec", "detail": "The Ministry of Statistics' advance release calendar lists the November consumer price index for 12 December (%s)." % L(MOSPI, "MoSPI's advance release calendar")},
  {"n": "4", "title": "Mon 14 Dec", "detail": "November wholesale price data at 12 noon IST, per IndiaInflation's release calendar (%s)." % L(INDINF, "IndiaInflation's calendar")},
  {"n": "5", "title": "Tue 15 Dec", "detail": "US producer price data at 8:30 AM Eastern (%s). Mehta Hitech Industries and Milestone Gears are scheduled to list (%s)." % (L(HELIOUS, "the helious economic calendar for the week"), L(CA, "Stocks.events' calendar"))},
  {"n": "6", "title": "Wed 16 Dec", "detail": "The EU-India free trade agreement is scheduled to be signed in Brussels at the EU-India leaders' meeting; the European Parliament's consent and the Council's decision on conclusion follow (%s). US retail sales for November are due at 8:30 AM Eastern (%s)." % (L(COUNCIL, "the Council's release"), L(HELIOUS, "the helious economic calendar for the week"))},
 ]),
]))

# ---------------- 13. Notes on this edition
E["groups"].append(g("Notes on this edition", [
 bullets([
  "Sources read for this edition: the Federal Reserve's statement and its Summary of Economic Projections for the rate decision; the Council of the European Union's press release and Moneycontrol's report for the India trade agreement; IANS, PTI and ThePrint for the ratification count; Nvidia's Form 10-Q as reported by Business Insider and Axios for the filing; Reuters' settlement report for oil; NDTV Profit, The Economic Times, Capital Market, CNBC-TV18, Reuters and RTTNews for markets; MarketWatch, Alliance News and ReNews for the global closes; CME and Treasury settlement data via CEO Economy for gold, yields and the dollar; The Economic Times and HDFC Sky for the IPOs; Stocks.events for the corporate-actions calendar; Google's Workspace, Cloud and company blogs, CNBC and VentureBeat for the AI items; and the BLS, MoSPI, IndiaInflation and helious calendars for the week ahead.",
  "The Sensex change is printed as 105.51 points, from NDTV Profit's close and Tuesday's official close; one aggregator printed 84,507.89 and a 100.95-point gain, which does not reconcile with the previous close. Individual stock percentages are the official bhavcopy's wherever a wire's differ: HCL Technologies is +3.41% here against Capital Market's 3.19%, and Infosys +1.73% against 1.94%. Eternal and Swiggy are printed at their closes, +6.18% and +3.64%, not at the intraday gains of about 7% and 10% that several reports led with. Brent is Reuters' settlement of $89.70; another feed carried $89.76. One report said gold fell on Wednesday; the CME settlement and two spot references put it up about 2%, so the settlement is printed. IPO subscription figures are trackers' relays of exchange data and vary slightly between trackers, so only the totals are printed.",
  "The India-EU agreement is printed as authorised for signature, not as signed or in force, and the carbon border and product-passport consequences are Moneycontrol's reporting, not the Council's. The ratification-session dates after 10 December are IANS' listing and may change. The setup board's percentages are computed from the official bhavcopy's close and previous close.",
  "This paper reports and explains; it does not predict.",
 ]),
 p("See you tomorrow."),
]))

out = {"day": 66, "meta": {"date": "Thursday 10 December 2026", "short": "Thu 10 Dec", "longread": "66"}, "edition": E}
json.dump(out, open("editions-src/day-66.json", "w"), indent=1, ensure_ascii=False)

# rough word count of prose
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
print("approx words:", words)
