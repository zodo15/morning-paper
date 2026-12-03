#!/usr/bin/env python3
"""Ed59 groups 5-9 -> /tmp/ed59_groups_b.json"""
import json

def L(url, txt):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)

U_CNBC_S2W = 'https://www.cnbctv18.com/photos/market/stocks-to-watch-for-december-3-bse-jio-platforms-indigo-fortis-healthcare-share-price-20046660.htm'
U_NDTV = 'https://www.ndtvprofit.com/markets/stock-market-today-all-you-need-to-know-going-into-trade-on-dec-3-12409252'
U_BHAV = 'https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261202_F_0000.CSV'
U_AXIOS = 'https://www.axios.com/2026/12/02/nsa-ai-encryption-upgrade-warning'
U_BBC = 'https://www.bbc.com/news/articles/c6y80vl349zko'
U_CFODIVE = 'https://www.cfodive.com/news/nvidia-cfo-says-10q-delayed-diligence-sec-legal-regulation/876058/'
U_REUTERS_SEC = 'https://www.reuters.com/3fec1b0a85a0/world/us-secs-nvidia-probe-is-examining-potential-accounting-issues-sources-say-2026-11-20/'
U_SENATE = 'https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls'
U_CNBC_CRM = 'https://www.cnbc.com/2026/12/02/salesforce-crm-q3-earnings-report-2027.html'
U_CRM_PR = 'https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/'
U_DJ_CRM = 'https://www.morningstar.com/news/dow-jones/202612028365/salesforce-stock-slumps-as-stronger-dollar-will-weigh-on-4q-2nd-update'
U_FE_LT = 'https://www.financialexpress.com/business/industry-lampt-q2-results-net-profit-jumps-32-to-rs-5202-crore-order-inflows-rise-28-4370653/'
U_FORBES_LT = 'https://www.forbesindia.com/article/leadership/lampt-and-the-growth-of-a-selfdependent-india-after-1947/93894/1'

def bar(y, name, chg):
    w = round(abs(chg) * 40, 1)
    if chg >= 0:
        return ('<text x="8" y="%d" font-size="21" fill="#334155">%s</text>'
                '<rect x="440" y="%d" width="%s" height="26" fill="#15803d" rx="3"/>'
                '<text x="%s" y="%d" text-anchor="start" font-size="20" fill="#15803d">+%.2f%%</text>'
                % (y + 17, name, y, w, 440 + w, y + 19, chg))
    return ('<text x="8" y="%d" font-size="21" fill="#334155">%s</text>'
            '<rect x="%s" y="%d" width="%s" height="26" fill="#b91c1c" rx="3"/>'
            '<text x="%s" y="%d" text-anchor="end" font-size="20" fill="#b91c1c">%.2f%%</text>'
            % (y + 17, name, 440 - w, y, w, 433 - w, y + 19, chg))

movers = [('Hindalco', 1.04), ('Bajaj Auto', 0.10), ('Shriram Fin', -0.34),
          ('Kotak Bank', -0.38), ('Voltas', -0.59), ('Bharat Elec', -0.60),
          ('Asian Paints', -0.87), ('JSW Steel', -1.56), ('TCS', -3.46)]
svg = ['<svg viewBox="0 0 760 456" role="img" aria-label="Leaders and laggards among the large names this paper tracks, Wednesday 2 Dec (%% vs Tuesday close), BSE official prints">']
for i, (nm, chg) in enumerate(movers):
    svg.append(bar(30 + 48 * i, nm, chg))
svg.append('<line x1="440" y1="14" x2="440" y2="436" stroke="#94a3b8" stroke-width="1"/></svg>')
chart_movers = ''.join(svg)

groups = []

groups.append({'heading': "Top movers - Wednesday's board", 'blocks': [
    {'t': 'p', 'html': "Wednesday's verdicts, from the official prints: Hindalco +1.04%% to 921.25 and Bajaj Auto +0.10%% to 10,275.00 were the only tracked names to rise. TCS -3.46%% to 2,525.00 fell hardest - it was also the index's biggest drag - with JSW Steel -1.56%% to 1,318.05 and Asian Paints -0.87%% to 2,561.50 behind it (%s)." % L(U_BHAV, "BSE's official bhavcopy")},
    {'t': 'chart', 'svg': chart_movers},
    {'t': 'p', 'html': "The paper's own names: Asian Paints 2,561.50 (-0.87%%), Bharat Electronics 417.00 (-0.60%%), ONGC 221.20 (-1.25%%) and Hindalco 921.25 (+1.04%%). Tech Mahindra closed 906.50 (-1.89%%), a normal post-bonus quote. All are BSE official closes (%s)." % L(U_BHAV, "BSE's official bhavcopy")},
]})

groups.append({'heading': 'Corporate actions', 'blocks': [
    {'t': 'p', 'html': "BSE's new derivatives line. The exchange received SEBI approval to launch derivative contracts on the MSCI BSE India Index - 165 constituents representing around 85%% of the Indian equity market - as cash-settled monthly futures and options expiring the last Thursday of each month. Separately, Jio Platforms and Accenture agreed a 50:50 joint venture to build autonomous products for enterprises globally, with an initial commitment of about Rs 4,460 crore ($480 million), Rs 2,230 crore from each; it targets US and European customers first and expects to be operational by mid-to-late 2027, with Senthil Ramani as CEO (%s; %s)." % (L(U_CNBC_S2W, "CNBC-TV18's stocks-to-watch"), L(U_NDTV, "NDTV Profit's morning brief"))},
    {'t': 'p', 'html': "Buybacks, mergers and a twin. Supriya Lifescience's board approved a buyback of up to Rs 85 crore at a maximum Rs 835 a share - up to 10.17 lakh shares, 1.26%% of capital - through the open market, a day after the consideration was flagged. The Competition Commission cleared ITC Infotech's acquisition of a 22.106%% stake in Happiest Minds, followed by Happiest Minds' merger into ITC Infotech. L&T Technology Services unveiled an Nvidia-powered platform that builds patient-specific digital twins of the lung, brain, liver and heart, shown at RSNA 2026 in Chicago. And the DGCA fined IndiGo Rs 3.75 lakh over maintenance-related lapses; the airline said it expects no significant financial impact, and the stock fell 2.96%% (%s; %s; %s)." % (L(U_CNBC_S2W, "CNBC-TV18's stocks-to-watch"), L(U_NDTV, "NDTV Profit's morning brief"), L(U_BHAV, "BSE's official bhavcopy"))},
]})

groups.append({'heading': 'Finance Goldmine', 'blocks': [
    {'t': 'p', 'html': "Term of the day: the bhavcopy. The exchanges publish an end-of-day file of official prints - every open, high, low and close, security by security. Every Indian price in this paper comes from BSE's bhavcopy rather than a vendor screen, which is why the numbers here match the exchange's record even when a ticker shows a different tick (%s)." % L(U_BHAV, "BSE's official bhavcopy")},
    {'t': 'p', 'html': "Order book, in one paragraph. An engineering firm's order book is work it has won but not yet executed - revenue contracted, not yet earned. L&T's stood at a record Rs 8.5 lakh crore after a quarter in which new orders rose 28%% to Rs 1.48 lakh crore; the chairman says it gives multi-year revenue visibility. It is the single number that separates a construction company's past from its pipeline (%s)." % L(U_FE_LT, "Financial Express' results report")},
    {'t': 'p', 'html': "Lattice encryption, in one paragraph. The post-quantum standards designed to survive quantum computers rest on lattice mathematics - problems believed to stay hard even for such machines. Anthropic says one of its models found theoretical weaknesses in that mathematics; the company stresses, and the BBC repeats, that today's systems face no practical threat. The NSA's answer, reported Wednesday, is to accelerate the upgrade anyway (%s; %s)." % (L(U_BBC, "the BBC's report"), L(U_AXIOS, "Axios' report"))},
]})

groups.append({'heading': 'AI Race', 'blocks': [
    {'t': 'p', 'html': "The NSA's response. The National Security Agency on Wednesday called for an immediate acceleration in efforts to upgrade modern encryption, saying AI companies have privately disclosed discoveries that put existing systems at risk (%s). It follows Anthropic's Monday papers claiming theoretical weaknesses in the lattice cryptography behind post-quantum standards - a claim the company says carries no practical threat to today's systems (%s)." % (L(U_AXIOS, "Axios' report"), L(U_BBC, "the BBC's report"))},
    {'t': 'p', 'html': "Nvidia's delayed filing. Finance chief Colette Kress said the quarterly 10-Q is delayed for 'more diligence' on risk disclosures, amid a reported SEC examination of Nvidia's accounting (%s; %s). Jensen Huang's public Senate Banking testimony - 'Protecting America's AI Advantage: Oversight of U.S. Export Controls' - is today at 10:00 AM Eastern, after this paper's deadline; it is printed as the day's schedule, nothing more (%s)." % (L(U_CFODIVE, "CFO Dive's report"), L(U_REUTERS_SEC, "Reuters' investigation report"), L(U_SENATE, "the committee's page"))},
    {'t': 'p', 'html': "Salesforce's after-hours drop. The stock fell 10%% in extended trading after its fourth-quarter revenue and profit guidance missed estimates; the third quarter itself beat, with revenue of $11.63 billion, up 13%%, and adjusted earnings of $4.14 a share, and the company raised its full-year revenue midpoint by $75 million. Dow Jones reports a stronger dollar weighing on the current quarter. Extended-hours moves are market pricing, printed as such (%s; %s; %s)." % (L(U_CNBC_CRM, "CNBC's report"), L(U_CRM_PR, "Salesforce's own release"), L(U_DJ_CRM, "Dow Jones' report"))},
]})

groups.append({'heading': 'One concept: the employee trust', 'blocks': [
    {'t': 'p', 'html': "An employee trust can be a fortress. L&T has had no promoter since its founders stepped back, which made it a target: between 1987 and 2004 it lived under what its former chairman calls the constant threat of takeover, including runs by the Ambani and Birla groups. The defense ended in an unusual ownership structure - the L&T Employees' Trust is today the company's largest shareholder with 14.18%%, and the chairman credits employee ownership with ring-fencing the company. The same structure, plus stock options and five bonus issues between 2006 and 2019, made what he estimates are 6,000 employee millionaires (%s). The long read tells the whole story." % L(U_FORBES_LT, "Forbes India's profile")},
]})

json.dump(groups, open('/tmp/ed59_groups_b.json', 'w'), ensure_ascii=False, indent=1)
print('part B ok:', len(groups), 'groups')
