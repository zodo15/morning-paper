import io, re, sys
p='build67.py'; s=io.open(p,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    assert s.count(old)==count, (s.count(old), old[:70])
    s=s.replace(old,new)

# --- constants
rep('ARS = "https://arstechnica.com/information-technology/2013/05/adobes-creative-suite-is-dead-long-live-the-creative-cloud/"',
    'ARS = "https://arstechnica.com/information-technology/2013/05/adobes-creative-suite-is-dead-long-live-the-creative-cloud/"\n'
    'KITCO = "https://www.kitco.com/news/off-the-wire/2026-12-10/gold-falls-fed-signals-higher-rate-outlook-cpi-data-focus"\n'
    'HBL_IPO = "https://www.thehindubusinessline.com/markets/3-ipos-close-today-tmc-transformers-fully-subscribed-integris-medtech-and-travelstack-tech-see-weak-demand/article71790584.ece"\n'
    'NEWS9 = "https://www.news9live.com/india/delimitation-amendment-ratification-tracker-state-wise-voting-status-3031000"\n'
    'ANCHOR = "https://doi.org/10.1126/science.185.4157.1124"')

# --- group 0
rep('down 672.89 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent, snapping a four-session winning streak; every NSE sector index closed lower, media, IT and metal the worst, and Reliance fell nearly 4 per cent, its steepest single-day fall in seven months (',
    'down 672.68 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent, snapping a four-session winning streak; every NSE sector index closed lower, media, IT and metal the worst, and Reliance fell 3.29 per cent to 1,277.75, its steepest single-day fall in seven months (')
rep('Nscale delayed a $45 billion data centre for Anthropic. The company said full financing is not yet secured and that market conditions are slowing the process; it will wind down and eventually pause work at the Monarch Project in West Virginia, and neocloud shares fell on it (',
    'Nscale delayed the West Virginia campus behind Anthropic\'s compute commitment. The company said full financing is not yet secured and that market conditions are slowing the process; it will wind down and eventually pause work at the Monarch Project, and neocloud shares fell on it (')
rep('ending a six-session run; West Texas Intermediate for January settled at $81.91, down 0.12 per cent, and Brent for February at $90.18, up 0.54 per cent (" + L(GOLD, "Dow Jones\' settlement data") + "; " + L(OIL, "Xinhua\'s settlement report") + ").',
    'ending a six-session run as hawkish signals from the Fed pushed bullion off a three-week high; West Texas Intermediate for January settled at $81.91, down 0.12 per cent, and Brent for February at $90.18, up 0.54 per cent (" + L(GOLD, "Dow Jones\' settlement data") + "; " + L(KITCO, "Reuters\' report via Kitco") + "; " + L(OIL, "Xinhua\'s settlement report") + ").')
rep('The week ahead. The International Energy Agency publishes its monthly oil market report today at 09:00 GMT, InCred Holdings and Veritas Finance close their IPOs today, and the EU-India trade agreement is due to be signed in Brussels on 16 December (',
    'The week ahead. The International Energy Agency publishes its monthly oil market report today at 09:00 GMT, InCred Holdings and Veritas Finance close their IPOs today, TMC Transformers, Integris Medtech and Travelstack Tech list on the exchanges this morning, and the EU-India trade agreement is due to be signed in Brussels on 16 December (')

# --- group 1
rep('after the November consumer price report and a Federal Reserve projection that implies another 50 basis points of tightening next year (',
    'after the November consumer price report, a Federal Reserve projection that implies another 50 basis points of tightening next year and Nscale\'s halt on the West Virginia campus behind Anthropic\'s compute commitment, which dragged the AI-infrastructure complex down with it (')
rep('down 672.89 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent, ending a four-session winning streak and giving back the previous three sessions\' gains.',
    'down 672.68 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent, ending a four-session winning streak and giving back the previous three sessions\' gains.')
rep('Reliance was the biggest Nifty loser, down nearly 4 per cent, its steepest single-day fall in seven months; on the official prints it closed at 1,277.75, down 3.29 per cent, after trading between 1,275.00 and 1,324.95 (',
    'Reliance was the biggest Nifty loser, down 3.29 per cent to 1,277.75, its steepest single-day fall in seven months, after trading between 1,275.00 and 1,324.95; the selling came from the metal and oil-and-gas heavyweights after four sessions of gains (')
rep('The rupee closed at 92.75 a dollar, down 17 paise from 92.58, snapping a three-day winning streak, after trading between 92.42 and 92.81 (',
    'The rupee closed at 92.75 a dollar, down 17 paise from 92.58 and snapping a three-day winning streak, as the Fed\'s hike firmed the dollar; it traded between 92.42 and 92.81 (')
rep('5. Nscale\'s $45 billion delay. Nscale said it will delay a $45 billion data centre project in West Virginia for Anthropic, saying full financing is not yet secured and that market conditions are slowing the process.',
    '5. Nscale\'s delay. Nscale said late on Wednesday, New York time, that it will delay the West Virginia campus that anchors a $45 billion, six-year compute commitment from Anthropic, saying full financing is not yet secured and that market conditions are slowing the process.')

# --- group 2
rep('down 672.89 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent. The Nifty Bank index fell 426 points to 63,870 and the midcap index 554 points to 62,282. Breadth was poor: 38 of the 50 Nifty constituents closed lower and the exchange-wide advance-decline ratio stood at 1:2 (" + L(CM_CLOSE, "Capital Market\'s provisional close") + "; " + L(CNBC_IN, "CNBC-TV18\'s close report") + ").',
    'down 672.68 points or 0.80 per cent, and the Nifty 50 at 25,719.45, down 243.90 points or 0.94 per cent. The Nifty Bank index fell 426 points to 63,870 and the midcap index 554 points to 62,282. Breadth was poor: 38 of the 50 Nifty constituents closed lower, and of the 3,709 stocks traded on the NSE, 1,306 advanced against 2,297 that declined, with 106 unchanged (" + L(HBL_NIFTY, "The Hindu BusinessLine\'s report of the exchange data") + "; " + L(CNBC_IN, "CNBC-TV18\'s close report") + ").')
rep('with media, IT and metal the weakest, and the IT names and JSW Steel among the biggest losers on the day (',
    'with media, IT and metal the weakest; IT, metal and oil and gas bore the selling, with the IT names and JSW Steel among the biggest losers on the day (')
rep('Rupee: the rupee closed at 92.75 a dollar, down 17 paise from 92.58, snapping a three-day winning streak, after touching 92.42 and 92.81 during the session.',
    'Rupee: the rupee closed at 92.75 a dollar, down 17 paise from 92.58 and snapping a three-day winning streak, as the dollar firmed after the Fed\'s hike; it touched 92.42 and 92.81 during the session.')
rep('ending a six-session winning streak and the lowest settlement since 2 December; it is 30.01 per cent below the record $5,318.40 of 29 January and down 13.95 per cent this year (" + L(GOLD, "Dow Jones Market Data\'s settlement note") + ").',
    'ending a six-session winning streak and the lowest settlement since 2 December, as hawkish signals from the Fed pushed bullion off a three-week high; it is 30.01 per cent below the record $5,318.40 of 29 January and down 13.95 per cent this year (" + L(GOLD, "Dow Jones Market Data\'s settlement note") + "; " + L(KITCO, "Reuters\' report via Kitco") + ").')

# --- group 3
rep('p("Closing today: InCred Holdings and Veritas Finance. Subscription figures are the exchanges\' own tallies relayed by trackers and are revised through the day, so only the closing-day totals are final."),',
    'p("Closing today: InCred Holdings and Veritas Finance. Subscription figures are the exchanges\' own tallies relayed by trackers and are revised through the day, so only the closing-day totals are final. Three companies list this morning: TMC Transformers, Integris Medtech and Travelstack Tech (" + L(HBL_IPO, "The Hindu BusinessLine\'s listing schedule") + ")."),')

# --- group 5 (corporate actions)
rep('p("These are a published preview rather than exchange notices, and this paper has not seen the BSE corporate-actions page for 11 December itself, so treat the list as the day\'s expected actions rather than as confirmed filings. Encube Ethicals, which listed on Thursday at a 51.71 per cent premium, is the week\'s only new listing so far (" + L(CM_CLOSE, "Capital Market\'s listing report") + ")."),',
    'p("Each entry is taken from ET Now Swadesh\'s calendar for 11 December, which carries Milkfood\'s and Patanjali Foods\' interim dividends as separate entries at Rs 1.25 a share each, and lists JOJO\'s 5:1 split and Avenique\'s 6:1 bonus with a record date of 11 December (" + L(ETNOW_CA, "ET Now Swadesh\'s calendar for 11 December") + "). Encube Ethicals listed on Thursday at a 51.71 per cent premium, and three more companies list this morning (" + L(CM_CLOSE, "Capital Market\'s listing report") + "; " + L(HBL_IPO, "The Hindu BusinessLine\'s listing schedule") + ")."),')

# --- group 6: add the ARR explainer paragraph
old6 = 'p("Why guidance moves a share price more than a year\'s revenue. Adobe\'s revenue for the year just closed rose 12 per cent and its operating cash flow was a record, and the shares still fell. A subscription business is valued on the base it will bill next year, so the market looked past the $26.64 billion it collected and at the 3 per cent growth the company said it expects in the recurring base it starts the new year with. When a company\'s own forecast of its next twelve months is lower than the growth it has just delivered, the shares re-rate on the forecast, not the results (" + L(ADOBE_PDF, "Adobe\'s results release") + "; " + L(SC_US, "Sharecast\'s US close") + ")."),'
new6 = old6 + '\n p("Annualised recurring revenue. A subscription company bills a base of customers every month or year, and annualising that base on the last day of the period gives the run-rate the next twelve months start from. Adobe exited the year at $28.10 billion, up 9.5 per cent, and then guided that base to grow about 3 per cent. ARR is not revenue and not cash: it is a contracted run-rate that can fall if customers cancel, and it says nothing about what it costs to keep them, which is why this paper prints the base, the growth in it and the company\'s own expectation for it side by side (" + L(ADOBE_PDF, "Adobe\'s results release") + ")."),'
rep(old6, new6)

# --- group 7 (AI Race)
rep('p("Nscale stopped work on a $45 billion campus. Nscale said it will delay a $45 billion data centre project in West Virginia built for Anthropic, because full financing is not yet secured and market conditions are slowing the process.',
    'p("Nscale stopped work on Anthropic\'s West Virginia campus. Nscale said late on Wednesday, New York time, that it will delay the campus that anchors a $45 billion, six-year compute commitment from Anthropic, because full financing is not yet secured and market conditions are slowing the process.')
rep('Nvidia, meanwhile, stayed on the back foot after its delayed quarterly filing, and its chief executive Jensen Huang attended a confidential House Intelligence Committee hearing on concerns about AI chips reaching China (" + L(SC_US, "Sharecast\'s US close") + ").',
    'Nvidia fell 6.04 per cent to $125.57 after a delayed quarterly filing with the Securities and Exchange Commission, and its chief executive Jensen Huang attended a confidential House Intelligence Committee hearing on concerns about AI chips reaching China (" + L(SC_US, "Sharecast\'s US close") + ").')

# --- group 8: replace the ARR concept with anchoring
i = s.index('# ---------------- 9. One concept')
j = s.index('# ---------------- 10. Setup board')
concept = '''# ---------------- 9. One concept
E["groups"].append(g("One concept: anchoring", [
 p("The experiment. In 1974 Amos Tversky and Daniel Kahneman asked people to estimate the share of African countries in the United Nations. Before they answered, each participant watched a wheel of fortune spin and stop on a number the experimenters had fixed at either 10 or 65. The people who saw 10 guessed 25 per cent on average; the people who saw 65 guessed 45 per cent. The number on the wheel had nothing to do with the question, and it still moved the average answer by twenty points (" + L(ANCHOR, "Tversky and Kahneman's study in Science") + ")."),
 p("Why it matters in a market. A price you have already seen becomes the reference for the next one. What someone paid for a share, the level an index reached in January, the first number in a negotiation: each works like the wheel, and the estimates that follow gather around it whether or not it says anything about value. It is why a holder who bought at 1,400 finds 1,316 hard to sell and tempting to average, while a buyer with no position finds the same price neither."),
 p("How to read it. Ask what the number you are comparing against is evidence of. A published trigger, a stop or a multiple of earnings is a claim about the business that can be checked; the last price you saw is a fact about the past and nothing more. When a view moves only because a number moved, the number is the anchor talking (" + L(ANCHOR, "the same study") + ")."),
]))

'''
s = s[:i] + concept + s[j:]

# --- group 11 week ahead row 1
rep('"The International Energy Agency publishes its monthly oil market report at 09:00 GMT (" + L(EDGE_ASIA, "the IEA\'s schedule via The Edge") + "). On the corporate calendar',
    '"The International Energy Agency publishes its monthly oil market report at 09:00 GMT (" + L(EDGE_ASIA, "the IEA\'s schedule via The Edge") + "). TMC Transformers, Integris Medtech and Travelstack Tech list on the exchanges this morning (" + L(HBL_IPO, "The Hindu BusinessLine\'s listing schedule") + "), and the assemblies of Rajasthan, Haryana, Sikkim, Tripura and Nagaland are listed to take up the ratification resolution (" + L(NEWS9, "News9Live\'s ratification tracker") + "). On the corporate calendar')

# --- notes bullets
rep('Capital Market, CNBC-TV18, The Hindu BusinessLine and PTI for the Indian session, the flows and the rupee;',
    'Capital Market, CNBC-TV18, The Hindu BusinessLine and PTI for the Indian session, the flows and the rupee; Reuters via Kitco and Dow Jones Market Data for gold; the Hindu BusinessLine\'s IPO schedule for Friday\'s listings and News9Live\'s tracker for the ratification calendar; Tversky and Kahneman\'s 1974 study in Science for the concept;')
rep('"Three source conflicts were resolved and are recorded here. Capital Market\'s quick-session report gives the NSE breadth as 1,306 declining against 2,297 advancing, which contradicts its own account of a session in which the benchmarks fell about 1 per cent and CNBC-TV18\'s count of 38 of 50 Nifty names closing lower with an advance-decline ratio of 1:2; the CNBC-TV18 count is printed and Capital Market\'s breadth line is not used.',
    '"Four source conflicts were resolved and are recorded here. The NSE breadth is printed as 1,306 advanced and 2,297 declined, the tally in The Hindu BusinessLine\'s report of the exchange data; Capital Market\'s quick-session report has the same two numbers with the words swapped, and CNBC-TV18\'s 1:2 ratio is not used. The Sensex point change is printed as 672.68, which is Wednesday\'s 84,512.45 against Thursday\'s 83,839.77; Capital Market printed 672.89, which does not reconcile with its own index level.')
rep('"Every percentage attached to an individual Indian stock in this paper is computed from the official bhavcopy\'s close against its previous close, not taken from a report\'s intraday figure. Reliance is printed at 1,277.75 and -3.29 per cent from the file, while the reports describe it as nearly 4 per cent lower; both statements are true of different measures, and the file\'s is the one this paper uses.",',
    '"Every percentage attached to an individual Indian stock in this paper is computed from the official bhavcopy\'s close against its previous close, not taken from a report\'s intraday figure. Reliance is printed at 1,277.75 and -3.29 per cent on that basis throughout, and the reports\' \\"nearly 4 per cent\\" is not used. The setup board, its reference prices and the JSW Steel chart are all built from the same Thursday file, so no stock is printed at two different closes.",')

io.open(p,'w',encoding='utf-8').write(s)
print('build67.py patched')
