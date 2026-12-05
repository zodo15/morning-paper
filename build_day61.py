#!/usr/bin/env python3
import json, copy
R='/downloads/morning-paper/editions-src/'
def A(u,t): return '<a href="%s" target="_blank" rel="noopener">%s</a>'%(u,t)
BSE4=A('https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261204_F_0000.CSV',"BSE's official bhavcopy")
RBI=A('https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx/BS_PressReleaseDisplay.aspx?prid=64116',"the Reserve Bank's own statement")
REUT=A('https://www.brecorder.com/news/40452095/indian-stocks-rise-bonds-fall-as-rbi-intensifies-inflation-fight-with-jumbo-hike',"Reuters' report")
HIND=A('https://www.thehindu.com/business/markets/markets-end-3-day-losing-run-as-bank-stocks-lead-rally-after-rbi-rate-hike/article71776773.ece',"The Hindu's PTI close report")
NT=A('https://www.streetinsider.com/SEC+Filings/Form+NT+10-Q+NVIDIA+CORP+For%3A+Dec+04/27439946.html',"Nvidia's Form 12b-25 filing, as relayed by StreetInsider")
CNBCNV=A('https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html',"CNBC's report")
CNBCOA=A('https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html',"CNBC's report on the Journal story")
REUTTAB=A('https://www.investing.com/news/economy-news/wall-st-futures-retreat-as-openai-report-rekindles-ai-concerns-5066825',"Reuters' market table")
JOBS=A('https://www.cnbc.com/2026/12/04/jobs-report-november-2026-.html',"CNBC's jobs report")
NSQ=A('https://www.nasdaq.com/press-release/anthropic-pbc-join-nasdaq-100-indexr-inclusion-coincide-annual-december',"Nasdaq's own release")
OILN=A('https://www.newsquawk.com/headlines/crude-wrap-wti-f7-settles-usd-121-lower-at-8315bbl',"Newsquawk's crude wrap")
HZ=A('https://english.alarabiya.net/News/gulf/2026/12/04/tanker-catches-fire-off-uae-s-fujairah-crew-members-reportedly-injured-ukmto-says',"AFP's report via Al Arabiya")
BTC=A('https://www.cnbc.com/2026/12/04/bitcoin-price-today-quantum-fears.html',"CNBC's bitcoin report")
XIN=A('https://english.news.cn/20261204/5249d8ff78e7430b852bbd2dbef26973/c.html',"Xinhua's Asia report")
EDGE=A('https://edgeconsultancykw.com/asia-market-wrap-4-december-2026/',"The Edge's Asia wrap")
NEWSQ=A('https://www.newsquawk.com/headlines/european-closes-euro-stoxx-50--021-at-6208-dax-40-037-at-25908-ftse-100-049-at-10981-cac-40--022-at-8347-ftse-mib--037-at-49909-ibex-35--063-at-19466-psi--023-at-9624-smi-029-at-15173-aex-011-at-1118',"Newsquawk's European close")
MW=A('https://www.marketwatch.com/data-news/european-stocks-fall-for-first-time-in-six-days-eead2f2d-1e1a2',"MarketWatch's European stocks wrap")
MORN=A('https://www.morningstar.com/news/dow-jones/202612043927/us-treasury-european-bond-yields-extend-falls-after-payrolls-miss-2nd-update',"Dow Jones' bond report via Morningstar")
GOLD=A('https://www.morningstar.com/news/dow-jones/202612046003/comex-gold-ends-the-week-321-higher-at-375640-data-talk',"Dow Jones' settlement data via Morningstar")
FII=A('https://economictimes.indiatimes.com/markets/stocks/news/fiis-hit-the-sell-button-for-second-straight-day-dump-rs-456-crore-despite-rbi-easing-foreign-debt-norms/articleshow/136458070.cms',"The Economic Times' flows report")
RUP=A('https://www.cnbctv18.com/market/rupee-falls-3-paise-to-close-at-93-against-us-dollar-after-rbi-policy-decision-20048625.htm',"CNBC-TV18's PTI report")
ETB=A('https://bfsi.economictimes.indiatimes.com/articles/bfsi-stocks-this-week-bank-nifty-gains-1-71-kotak-bob-rally-after-rbi-rate-hike-nbfcs-insurers-slip/136459265',"ETBFSI's weekly wrap")
IT=A('https://www.cnbctv18.com/market/why-indian-it-stocks-hcltech-techm-coforge-tcs-rallied-on-friday-openai-wsj-exclusive-factors-explained-20048140.htm',"CNBC-TV18's explainer")
IPO=A('https://upstox.com/news/market-news/ipo/upcoming-ip-os-dec-7-week-gujarat-victory-forging-mehta-hitech-milestone-gears-in-cred-holdings-7-other-issues-to-open-10-listings-scheduled/article-204498/',"Upstox's IPO calendar")
BLF=A('https://www.thehindubusinessline.com/markets/stocks-to-focus-today-tech-mahindra-iex-dr-reddys-ireda-refex-ind-nbcc-tvs-motor-and-others/article71775661.ece',"The Hindu BusinessLine's stocks-to-focus")
GEM=A('https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/',"Google's own announcement")
MUSE=A('https://www.meta.com/blog/meet-muse-charm-the-first-device-made-for-your-muse/',"Meta's own post")
MUSER=A('https://www.investing.com/news/stock-market-news/meta-starts-selling-299-muse-charm-ai-device-5064930',"Reuters' report")
import re as _re
def F(s): return _re.sub(r'\{(\w+)\}',lambda m:globals()[m.group(1)],s)
def P(h): return {'t':'p','html':h.replace('%%','%')}
G=[]
# ---- lead route
G.append(('The 5-minute lead route',[
P("The Reserve Bank raised the repo rate by 50 basis points to 6.00%%. The Monetary Policy Committee voted five to one for the half-point move, and the statement keeps the stance at calibrated tightening; a Reuters poll had expected a quarter point (%s; %s)."%(RBI,REUT)),
P("India's three-day fall ended. The Sensex closed at 83,796.94, up 429.57 points or 0.52%%, and the Nifty at 25,698.90, up 50.40 points or 0.20%%, after both dropped sharply in the minutes following the announcement and then recovered; bank stocks led the rebound (%s)."%HIND),
P(F("Nvidia led Wall Street lower. A Semafor report during the session said the company would likely delay its quarterly filing; the stock fell 7.81% to $138.81, and after the close a Form 12b-25 confirmed the delay, an independent board investigation and material weaknesses in internal controls; the S&P 500 fell 1.47% ({REUTTAB}; {NT}).")),
P(F("An OpenAI revenue report added to the AI sell-off. The Wall Street Journal reported OpenAI ended November at about $50 billion in annualised revenue, nearly 20% below its internal fourth-quarter target; the Philadelphia chip index fell 6.4% on the day ({CNBCOA}; {REUTTAB}).")),
P("US jobs shrank. Payrolls fell by 6,000 in November, against a Dow Jones forecast of 86,000 gains; unemployment was 4.0%% as the labour force shrank by 178,000 (%s)."%JOBS),
P("India's IT stocks rose as the US tech sell-off hit. HCLTech closed 4.31%% higher at 1,438.50 on the official print, Kotak Mahindra Bank 2.71%% higher at 530.00, and TCS 1.84%% higher at 2,546.00 (%s)."%BSE4),
P("Oil and the Gulf. Brent settled at $91.63, down $1.31, and WTI at $83.15; the UK maritime agency UKMTO reported a tanker fire at anchor off Fujairah, with the cause not confirmed (%s; %s)."%(OILN,HZ)),
P("Today. Markets in India and the US are closed on Saturday. The week ahead: the Reserve Bank of Australia meets 7-8 December, the Federal Reserve meets 8-9 December, and US inflation data lands on 10 December. The long read: Kotak Mahindra Bank - the two names on the signboard."),
]))
# ---- front page
G.append(('Front page',[
P("The Reserve Bank's jumbo hike. The Monetary Policy Committee, in its 64th meeting, raised the policy repo rate by 50 basis points to 6.00%%, with the standing deposit facility at 5.75%% and the marginal standing facility and bank rate at 6.25%%. Five members - Bhattacharya, Singh, Bhattacharyya, Gupta and Governor Sanjay Malhotra - voted for 50 basis points; Dr Nagesh Kumar voted for 25. On the stance, Ram Singh preferred neutral while the other five kept calibrated tightening. The statement puts the October consumer price rise at 6.1%%, up from 5.5%% in September and above the upper tolerance level for the first time in two years, with core at 4.5%%, and second-quarter growth at 7.9%%. In its own words: 'The quantum and duration of the tightening cycle is unknown at this juncture and will depend on incoming data.' The minutes are due 18 December (%s)."%RBI),
P("Markets took it in two beats. The Sensex fell as far as 82,962.25, down 405.12 points, immediately after the announcement and the Nifty to 25,457.15, then both rebounded within minutes to close higher: Sensex 83,796.94, up 429.57 points, Nifty 25,698.90, up 50.40. HCL Tech, Kotak, Axis, HUL, Tech Mahindra and TCS were the Sensex's top gainers; Trent, Bajaj Finance, UltraTech and Bajaj Finserv its laggards. The Nifty Bank index rose 1.3%% on the day and 1.71%% on the week. Reuters counts the cumulative hikes since October at 75 basis points (%s; %s; %s)."%(HIND,REUT,ETB)),
P("The flows and the rupee. Foreign investors sold a net Rs 456.31 crore of shares on Friday, a second straight selling day, while domestic institutions bought Rs 743.19 crore - provisional figures from the exchanges; Thursday's foreign sale was Rs 1,096.08 crore (%s). The rupee closed at a provisional 93.00 against the dollar, down 3 paise by PTI's count; Reuters had it at 92.97, little changed, so this paper prints the PTI close and no comparison (%s; %s)."%(FII,RUP,REUT)),
P("Nvidia's late filing. In a Form 12b-25 signed by chief financial officer Colette Kress, Nvidia says it cannot file its Form 10-Q for the quarter ended 25 October by the due date and intends to file within the extension period. The board began an independent investigation on 8 November into whether chief executive Jensen Huang's relationship with a former executive of Megaspeed, a company the filing names, broke company policy or US law, and is also reviewing other relationships and possible export-control violations. CNBC notes it is Nvidia's first missed 10-Q since September 2006; the stock fell 7.81%% to $138.81 (%s; %s; %s)."%(NT,CNBCNV,REUTTAB)),
P("What the filing admits. Management found material weaknesses in internal control: senior management 'failed to set an appropriate tone at the top' and did not report relationships as policy requires. The filing says these did not cause a misstatement of previously issued financial statements, but on 3 December Nvidia concluded that its internal-control conclusions in the fiscal 2026 annual report and the disclosure-controls conclusions in the annual report and the April and July quarterly reports 'should no longer be relied upon' (%s)."%NT),
P("The OpenAI report, and the sell-off. The Wall Street Journal reported, citing people familiar, that OpenAI ended November at about $50 billion in annualised revenue, roughly flat since the end of September and nearly 20%% under its internal fourth-quarter target after the muted debut of GPT-6.2. An OpenAI spokesperson told CNBC its enterprise run-rate doubled in the third quarter, advertising is scaling and ChatGPT has 1.2 billion weekly users. On the day: CoreWeave, an AI cloud provider, fell 12.23%%, Oracle 9.44%%, AMD 8.01%%, Broadcom 7.82%% and Intel 7.22%% (%s; %s)."%(CNBCOA,REUTTAB)),
P("The American numbers. Nonfarm payrolls fell 6,000 in November against a Dow Jones consensus of 86,000 gains; October was revised down to 144,000 and September down to 3,000, for a three-month average of 47,000. Unemployment was 4.0%% as the labour force fell by 178,000, average hourly earnings rose 0.2%% on the month and 3.0%% on the year, government employment fell 12,000 and healthcare added 17,000 (%s)."%JOBS),
P("The Gulf. UKMTO reported a fire in the engine room of a tanker at anchor 9 nautical miles east of Fujairah, UAE, with some crew injured; the cause was 'not confirmed at this stage'. (%s)."%HZ),
P("Bitcoin broke $50,000. It traded below that level for the first time in two years, touching about $47,468 by CoinMetrics' data, after Thursday's liquidations; Glassnode called Thursday the largest capitulation day on record, with about $4 billion of realised losses. CNBC quotes the NSA and others saying the cryptography advances do not pose an 'immediate and widespread threat' (%s)."%BTC),
]))
# ---- markets
G.append(('Markets',[
P("US, Friday: S&P 500 7,297.07 (-1.47%%), Nasdaq 24,186.78 (-2.37%%), Dow 50,760.79 (-0.77%%). The weekly gains were erased: Reuters has the S&P and the Dow about flat on the week and the Nasdaq up 0.2%%. The Philadelphia chip index closed 6.4%% lower, still up 32%% for 2026, and the S&P technology sector fell 3.8%%; SentinelOne rose 20%% after results (%s)."%REUTTAB),
P("Yields after the jobs miss. Dow Jones' midday Tradeweb prints had the ten-year Treasury at 5.025%%, down 4.8 basis points, and the two-year at 4.802%%, down 5.4; these are intraday readings, not closes, and the paper holds no verified closing yield (%s)."%MORN),
P("Asia and Europe, Friday: the Kospi fell 5.01%% to 5,241.55, ending a six-session winning run; the Nikkei fell 2.70%%, Taiwan's Taiex 2.57%% and the Hang Seng 1.17%% to 22,272.52; Shanghai lost 1.24%% to 3,618.69 and the Shenzhen Component 3.03%%. Europe: the STOXX 600 closed 656.60 (-0.01%%) (%s); the DAX 25,908 (+0.37%%), the FTSE 100 10,981 (+0.49%%) and the CAC 40 8,347 (-0.22%%) (%s; %s; %s)."%(MW,XIN,EDGE,NEWSQ)),
P("India, Friday: Sensex 83,796.94 (+0.52%%), Nifty 25,698.90 (+0.20%%); on NSE data, 1,944 stocks fell against 1,674 that rose, the midcap 100 slipped 0.02%% and the smallcap 100 0.20%%. The ten-year bond yield stood at 7.3067%% off the day's high, by Reuters' count (%s; %s)."%(FII,REUT)),
P("Commodities and the rupee, Friday: Brent settled at $91.63 (-$1.31, -1.4%%), WTI at $83.15 (-$1.21) (%s). Comex December gold settled at $3,756.40, up 0.34%% on the day and 3.21%% on the week, by Dow Jones' settlement data; other gold prints conflict and are not used (%s). The rupee closed at a provisional 93.00 (%s)."%(OILN,GOLD,RUP)),
]))
# ---- IPOs
G.append(('IPOs',[
P("Five mainboard issues open next week, by Upstox's calendar: Gujarat Victory Forging, Rs 281.20 crore, 7-9 December at Rs 142 to 152; Mehta Hitech Industries, Rs 153.50 crore, 8-10 December at Rs 225 to 240; Milestone Gears, Rs 975 crore, 8-10 December at Rs 211 to 222; InCred Holdings, a retail-focused lender, Rs 1,494.05 crore, 9-11 December at Rs 123 to 130; and Veritas Finance, a small-business lender, Rs 1,183.57 crore, 9-11 December at Rs 333 to 351 (%s)."%IPO),
P("The same calendar lists ten listings next week, among them Matangi Rubber, Monomark Engineering, Swara Baby Products, Integris MedTech and Vishwas Refoils & Consumer. Mahanadi Coalfields closed Friday at 135.20, down 2.66%% and back under its Rs 136 issue price (%s)."%(IPO.replace("Upstox's IPO calendar","Upstox's IPO calendar")+"; "+BSE4)),
]))
# ---- movers
G.append(("Top movers - Friday's board",[
P("Friday's verdicts, from the official prints: Kotak Mahindra Bank +2.71%% to 530.00 led the nine tracked names, with TCS +1.84%% to 2,546.00 and Asian Paints +0.04%% to 2,580.00 behind it. Voltas -1.49%% to 1,192.20 fell hardest, with Shriram Finance -1.33%% to 903.00 and Bajaj Auto -1.28%% to 10,030.00 behind it (%s)."%BSE4),
{'t':'chart','svg':'__BAR__'},
P("The wider board: HCLTech +4.31%% to 1,438.50, Axis Bank +2.43%% to 1,440.00, Hindustan Unilever +2.24%% to 2,205.50 and Infosys +1.66%% to 1,169.90 on the gain side; Trent -2.38%% to 3,360.00 and Bajaj Finance -2.30%% to 1,060.00 on the loss side. CNBC-TV18's explainer ties the IT rally to the OpenAI report, an analyst view (%s; %s)."%(BSE4,IT)),
]))
# ---- corporate
G.append(('Corporate actions',[
P("Tech Mahindra and Google Cloud expanded their partnership, with Gemini Enterprise going to 50,000 Tech Mahindra employees, per a joint statement. Tech Mahindra closed Friday at 913.90, up 2.00%%. Dr Reddy's named S Damodharan chief executive of its API business from 3 December (%s; %s)."%(BLF,BSE4)),
P(F("Smaller items from the same stocks-to-focus list: Indian Energy Exchange (IEX), the power-trading platform, reported November volume of 13,606 million units, up 19.3% on the year, with a record real-time market volume of 5,896 million units; and IREDA, the Indian Renewable Energy Development Agency, and the State Bank of India agreed a $100 million external commercial borrowing ({BLF}).")),
]))
# ---- goldmine
G.append(('Finance Goldmine',[
P("Term of the day: the jumbo hike. Markets use 'jumbo' for a rate rise larger than the usual quarter point - here 50 basis points, twice what the Reuters poll expected. The word describes the surprise as much as the size (%s)."%REUT),
P("Material weakness, in one paragraph. When a company's internal controls over financial reporting have a flaw serious enough that a material error could go undetected, auditors and management must call it a material weakness. It is not a finding of misstatement. Nvidia's filing says exactly that: weaknesses found, no misstatement of past financials (%s)."%NT),
P(F("Annualised run-rate, in one paragraph. A run-rate takes a recent period's revenue and scales it to a year, so 'about $50 billion annualised' describes a pace, not money already booked over twelve months. Companies differ in how they build the figure; this one is the Journal's report of OpenAI's own measure, and OpenAI's spokesperson disputes the framing by pointing to enterprise and advertising growth ({CNBCOA}).")),
]))
# ---- AI race
G.append(('AI Race',[
P("Nvidia's other disclosures. Beyond the board's Megaspeed review, the board is looking at Huang's relationships with employees and at Ajay K Puri's - the former executive vice president of worldwide field operations - relationship with a former Super Micro sales leader, and Nvidia is re-evaluating certain shipments of controlled products in Taiwan and its disclosures after the congressional hearings. Outside counsel was retained by the independent directors. A Form 12b-25 allows a quarterly report to be filed on or before the fifth calendar day after the due date, which here is 9 December; that is the rule as printed, not a forecast of the filing (%s)."%NT),
P("Google's Gemini 4 Live. Google says time to first audio is cut by more than three times against Gemini 3.8 Live, Gemini 4 Live Translate starts nearly twice as fast across more than 70 languages, and more than 2,000 preset voices are available, rolling out in AI Studio and the Live API, the Gemini app and Search; Translate is coming to Google Translate and Meet. Meta put its $299 Muse Charm pocket device on sale on 3 December (%s; %s; %s)."%(GEM,MUSE,MUSER)),
P("Anthropic joins the Nasdaq-100. Nasdaq announced that Anthropic, PBC will join the index effective before the market opens on Monday 21 December under its fast-entry rule, with the full annual reconstitution results to be announced after the close on Friday 11 December. Anthropic's shares rose 4.1%% on Friday to $126.00 (%s; %s)."%(NSQ,REUTTAB)),
]))
# ---- concept
G.append(('One concept: the rate corridor',[
P(F("Three rates around one number. A central bank's policy rate is the middle of a corridor: the Reserve Bank's standing deposit facility rate sits below it, 5.75%, and its marginal standing facility rate and the bank rate sit above it, 6.25%, with the repo at 6.00%. Banks with spare cash can park it at the lower rate; banks short of cash can borrow at the upper one, so the market's overnight rate has to stay inside the corridor ({RBI}).")),
P(F("How it moved. The corridor is 25 basis points either side of the repo. Before Friday the repo stood at 5.50%, which put the edges at 5.25% and 5.75%; the 50-basis-point hike moved the repo and both edges up together and left the corridor's width unchanged. The Committee changes the repo; the edges follow by rule ({RBI}).")),
P(F("Where it shows up. Every short-term rate in the economy is priced off that middle number: what banks pay each other overnight, and so what they charge on loans and pay on deposits. That is why a 50-basis-point move is read as a signal beyond the policy room, and why Friday's bank stocks rose on a hike, as markets weighed lending margins against the inflation problem the statement describes ({RBI}; {HIND}).")),
]))
# ---- setup board
G.append(('Setup board',[
P("All four open lines stay on the watchlist after Friday: Kotak's trigger is unhit for a twenty-eighth session - the close has stayed above the price that would activate the line every session since it published; ONGC's coil floor holds a sixteenth; JSW Steel's 1,370 target stays untested; and Hindalco closed below its zone - 909.10 against the 911-912 band after trading between 900.25 and 914.10. Hindalco is a watchlist line, not a published setup, so it carries no stop and nothing ends; the close is the print, and it is stated without inference (%s)."%BSE4),
P("Ledger and shelved lines, corrected against the official files: HCLTech closed 1,438.50 (+4.31%%) and Infosys 1,169.90 (+1.66%%) on Friday; Voltas, shelved, 1,192.20 (-1.49%%); Tech Mahindra, shelved, 913.90 (+2.00%%) against a bonus-adjusted 896.00 the day before. Cash-only swing setups under Rs 1,500 a share; research, not advice. The vocabulary: a trigger is the price that would activate a line, the coil floor its lower bound, the breakout line the level above which a move resumes, and the zone the band a close must hold."),
{'t':'chart','svg':'<p style="color:#64748b;font-size:13px">TABLE61</p>'},
{'t':'chart','svg':'__RANGE__'},
]))
# ---- scores
d60=json.load(open(R+'day-60.json'))['edition']
rows=[g for g in d60['groups'] if g['heading']=='How the board scores'][0]
G.append(('How the board scores',copy.deepcopy(rows['blocks'])))
WK=lambda n,t,d: {'n':n,'title':t,'detail':d}
FED='Federal Reserve calendar: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm'
G.append(('The week ahead',[{'t':'rows','items':[
WK('1','Mon 7 Dec','Gujarat Victory Forging opens its Rs 281.20 crore issue, open to 9 December (Upstox IPO calendar: https://upstox.com/news/market-news/ipo/upcoming-ip-os-dec-7-week-gujarat-victory-forging-mehta-hitech-milestone-gears-in-cred-holdings-7-other-issues-to-open-10-listings-scheduled/article-204498/). The Reserve Bank of Australia board meets 7-8 December (RBA schedule: https://www.rba.gov.au/schedules-events/board-meeting-schedules.html).'),
WK('2','Tue 8 Dec','Mehta Hitech Industries and Milestone Gears open (Upstox IPO calendar, as above). The Federal Reserve meets 8-9 December (%s).'%FED),
WK('3','Wed 9 Dec','InCred Holdings and Veritas Finance open. Day five after the due date for Nvidia\'s quarterly report under the Rule 12b-25 extension printed in its filing (Nvidia\'s Form 12b-25: https://www.streetinsider.com/SEC+Filings/Form+NT+10-Q+NVIDIA+CORP+For%3A+Dec+04/27439946.html).'),
WK('4','Thu 10 Dec','US November consumer price data at 8:30 AM Eastern, 7:00 PM IST (BLS release schedule: https://www.bls.gov/schedule/news_release/cpi.htm).'),
WK('5','After that','Nasdaq announces the annual Nasdaq-100 reconstitution results after the close on Friday 11 December, and Anthropic joins the index before the open on Monday 21 December (Nasdaq\'s release: https://www.nasdaq.com/press-release/anthropic-pbc-join-nasdaq-100-indexr-inclusion-coincide-annual-december). The Reserve Bank publishes the minutes of this meeting on 18 December (the Reserve Bank\'s statement: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx/BS_PressReleaseDisplay.aspx?prid=64116).'),
]}]))
G.append(('Notes on this edition',[
{'t':'bullets','items':[
"Sources read for this edition: the Reserve Bank's own monetary policy statement and Reuters for the rate decision; PTI via The Hindu, The Economic Times and ETBFSI for the India close and flows; Nvidia's Form 12b-25 (read through StreetInsider's filing relay) and CNBC for the filing; CNBC and Reuters' market table for the OpenAI report and the US close; CNBC for the jobs data and bitcoin; Newsquawk for oil and the European close; AFP via Al Arabiya for the tanker; Xinhua and The Edge for Asia; Dow Jones via Morningstar for yields and gold; Upstox for the IPO calendar; The Hindu BusinessLine for corporate items; Google, Meta and Nasdaq's own releases; BSE's official bhavcopy for every stock price; and the bank's own filings, RBI releases, interviews and press for the long read.",
"The Wall Street Journal's OpenAI figures are printed as the Journal's report; OpenAI's own numbers are its statement. The tanker fire prints as UKMTO worded it, cause not confirmed. FII and DII figures are provisional. The rupee prints PTI's close; Reuters' figure differs slightly. Intraday yields are labelled as such and no closing yield is printed. Gold is printed only from Dow Jones' settlement data because other prints conflict. Nvidia's 7.81% fall came during the session on Semafor's report; its filing followed after the close. In the setup board, the ledger and shelved prices were checked against BSE's official files and corrected.",
"This paper reports and explains; it does not predict."]},
P("See you tomorrow."),
]))
ed={'fact':'__FACT__','intro':"The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. The long read: how two names on a signboard, a bill-discounting loan book and a buyout in a boardroom became Kotak Mahindra Bank - the first Indian finance company converted into a bank, and now preparing to hand over to a new chief executive.",'groups':[{'heading':h,'blocks':b} for h,b in G]}
# charts
data=[('Kotak Bank',2.71),('TCS',1.84),('Asian Paints',0.04),('Hindalco',-0.44),('JSW Steel',-0.46),('Bharat Elec',-0.66),('Bajaj Auto',-1.28),('Shriram Fin',-1.33),('Voltas',-1.49)]
s='<svg viewBox="0 0 760 456" role="img" aria-label="Leaders and laggards among the large names this paper tracks, Friday 4 Dec (%% vs Thursday close), BSE official prints">'
for i,(n,v) in enumerate(data):
    y=30+48*i; w=abs(v)*40
    col='#15803d' if v>=0 else '#b91c1c'
    s+='<text x="8" y="%d" font-size="21" fill="#334155">%s</text>'%(y+17,n)
    if v>=0:
        s+='<rect x="440" y="%d" width="%.1f" height="26" fill="%s" rx="3"/><text x="%.1f" y="%d" text-anchor="start" font-size="20" fill="%s">+%.2f%%</text>'%(y,max(w,1),col,440+max(w,1)+0.0,y+19,col,v)
    else:
        s+='<rect x="%.1f" y="%d" width="%.1f" height="26" fill="%s" rx="3"/><text x="%.1f" y="%d" text-anchor="end" font-size="20" fill="%s">%.2f%%</text>'%(440-w,y,w,col,440-w-7,y+19,col,v)
s+='<line x1="440" y1="14" x2="440" y2="436" stroke="#94a3b8" stroke-width="1"/></svg>'
x=lambda v:204.5+(v-218.5)*19.10
rng='<svg viewBox="0 0 760 125" role="img" aria-label="ONGC: coil floor to coil top, Friday close marked"><text x="8" y="44" font-size="23">ONGC</text><line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/><circle cx="%.1f" cy="38" r="10" fill="#172b3c"/><text x="204.5" y="82" font-size="19" text-anchor="middle">floor 218.50</text><text x="591.3" y="82" font-size="19" text-anchor="middle">coil top 238.75</text><text x="%.1f" y="18" font-size="19" text-anchor="middle">Fri close 222.00</text><text x="386.0" y="82" font-size="19" text-anchor="middle" fill="#64748b">breakout line 228</text></svg>'%(x(222.0),x(222.0))
tbl='<p style="color:#64748b;font-size:13px">Open lines, BSE official closes, Friday 4 December: <b>Kotak Mahindra Bank</b> 530.00 (+2.71%) - trigger holds, twenty-eighth session above 437.55 - the price that would activate the line; the close at 530.00 is 21.1% above it and the line has not triggered (day\'s low 514.20); stop far away at 420. <b>ONGC</b> 222.00 (-0.52%) - sixteenth session below the 228 breakout line (high 223.45); coil floor 218.50 intact (low 220.70). <b>JSW Steel</b> 1,305.10 (-0.46%) - target 1,370 untouched (high 1,318.65); floor 1,158.95 far. <b>Hindalco</b> 909.10 (-0.44%) - closed below the 911-912 zone (range 900.25 to 914.10); no stop was published, so nothing ends. Ledger: <b>HCLTech</b> 1,438.50 (+4.31%), resolved earlier at the 1,468.00 exit; <b>Infosys</b> 1,169.90 (+1.66%). Shelved: <b>Voltas</b> 1,192.20 (-1.49%); <b>Tech Mahindra</b> 913.90 (+2.00%).</p>'
for g in ed['groups']:
    for b in g['blocks']:
        if b['t']=='chart':
            b['svg']={'__BAR__':s,'__RANGE__':rng}.get(b['svg'],tbl if 'TABLE61' in b['svg'] else b['svg'])
out={'day':61,'meta':{'date':'Saturday 5 December 2026','short':'Sat 5 Dec','longread':'61'},'edition':ed,'audio':{},'times':{}}
json.dump(out,open(R+'day-61.json','w'),ensure_ascii=False,indent=2)
print('ok')
