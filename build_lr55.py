#!/usr/bin/env python3
"""Add LR55 (Coal India) to editions-src/longreads.json."""
import json

def A(url, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)

S1 = A('http://coal.gov.in/about-us/history-background', "the Ministry of Coal's history")
S2 = A('https://archive.coalindia.in/en-us/company/history.aspx', "Coal India's own archive")
S3 = A('https://www.orfonline.org/expert-speak/43036-70-policies-nationalisation-of-coal-mines-1971', "Gautam Chikermane's chapter for the Observer Research Foundation")
S4 = A('https://www.coalindia.in/about-us/', "the company's own site")
S5 = A('https://www.thehindubusinessline.com/companies/coal-india-fy26-profit-falls-production-dips-government-to-sell-2-stake/article71025887.ece', "Hindu BusinessLine's report on the results and the sale")
S6 = A('https://www.thehindubusinessline.com/companies/coal-india-misses-fy26-annual-production-target-by-wide-margin/article70811923.ece', "Hindu BusinessLine's report on the miss")
S7 = A('https://www.vccircle.com/coal-india-ipo-oversubscribed-more-14-times', "VCCircle's report that day")
S8 = A('https://www.chittorgarh.com/ipo/coal_india_ipo/258/', "the IPO record")
S9 = A('https://www.cnbctv18.com/market/mahanadi-coalfields-mcl-coal-india-subsidiary-listing-ipo-subscription-financials-production-offtake-dividends-share-price-20042647.htm', "CNBC-TV18's listing report")
S10 = A('https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261127_F_0000.CSV', "BSE's official prints")

def p(html):
    return {"t": "p", "html": html}

def fig(img, alt, caption):
    return {"t": "figure", "img": img, "alt": alt, "caption": caption}

lr = {
 "title": "The 937 mines that became one company",
 "fact": "A Slow Burn long read, Sunday 29 November 2026. Coal India was incorporated in November 1975 as a holding company for the 937 coal mines the government had nationalised in two waves. It grew from 79 million tonnes a year to become the world's largest coal producer, and its 2010 public offer broke every Indian record. On Friday its subsidiary Mahanadi Coalfields became the first of its children to face the market alone. Coal India, the 937 mines that became one company.",
 "thumb": "photos/lr55-hero.jpg",
 "hero": {
   "img": "photos/lr55-hero.jpg",
   "alt": "Abstract plate: a pithead frame and winding wheel in soft silhouette against a pale morning sky, a line of coal wagons below, one warm lamp still lit",
   "caption": "Abstract plate for the long read - the pithead, and the lamp."
 },
 "groups": [
  {"heading": "1. The riverbank", "blocks": [
    p("Commercial coal mining in India began in 1774, when two East India Company men, Sumner and Heatly, worked the Raniganj coalfield along the western bank of the Damodar. Demand came slowly until the steam locomotive arrived in 1853; production then rose to an average of a million tonnes a year, reaching 6.12 million tonnes by 1900, 18 million by 1920 and 29 million by 1942 (" + S1 + ")."),
    p("Independence turned coal into a plan. At the start of the First Five Year Plan the country produced about 33 million tonnes a year, and a 1951 working party of industry, unions and government recommended amalgamating the small, fragmented collieries. In 1956 the government set up the National Coal Development Corporation, with the railways' own collieries as its nucleus, the state's first coal vehicle; the Singareni collieries, running since 1945, were already a government company (" + S1 + "; " + S2 + ")."),
    p("But most mines stayed private, and the case against the private owners hardened: investment was not forthcoming, mining was unscientific and wasteful - selective \"slaughter mining\" that took the best seams and abandoned the rest - and conditions for miners were sub-standard. The oil shock of the early seventies forced the question; a Fuel Policy Committee named coal the country's primary source of commercial energy (" + S2 + ")."),
  ]},
  {"heading": "2. Four acts of Parliament", "blocks": [
    p("The takeover came in two waves. The Coking Coal Mines (Emergency Provisions) Act of 16 October 1971 first took over the management of the coking mines; the Coking Coal Mines (Nationalisation) Act followed, and on 1 May 1972 the government nationalised 226 coking coal mines and coke oven plants - all but the captive mines of Tata Iron and Steel, Indian Iron and Steel, and the Damodar Valley Corporation - and gathered them into a new company, Bharat Coking Coal Limited (" + S1 + "; " + S2 + ")."),
    p("The second wave took the rest. An ordinance of 31 January 1973 took over the management of 711 non-coking mines, and the Coal Mines (Nationalisation) Act 1973 nationalised them from 1 May 1973, placing them under a new Coal Mines Authority Limited. Between the two waves, 937 mines changed hands. The ministry notes the 1973 Act still determines who may mine coal in India (" + S1 + "; " + S3 + ")."),
    p("The objectives were set down by Mohan Kumaramangalam, the minister who drove nationalisation: conserve the scarce coking-coal resource, plan the development of what remained, raise safety standards, invest for growth, and improve the life of the workforce (" + S2 + "). The verdict on the first decade, from economic historians cited in " + S3 + ": piecemeal takeover meant some mines were stripped of plant and equipment before the state arrived, and the years that followed brought \"political patronage of mafia activities\" and bureaucratic corruption. That is the historians' assessment, quoted here as theirs."),
    fig("photos/lr55-int1.jpg", "Abstract plate: four bound acts of Parliament stacked on a wooden desk, a brass lamp and a pair of miner's gloves beside them, soft window light", "Four acts, and what they were meant to fix."),
  ]},
  {"heading": "3. The holding company", "blocks": [
    p("In November 1975 the government folded the two companies into a single holding company, Coal India Limited (" + S1 + "; " + S2 + "). Its first year produced 79 million tonnes. The subsidiaries followed the geography: Eastern Coalfields, Western Coalfields, Central Coalfields, Bharat Coking Coal and the planning institute CMPDIL at the start; Northern Coalfields and South Eastern Coalfields carved out in 1985-86; and in 1992-93, Mahanadi Coalfields, formed to run the Talcher and Ib valley mines of Orissa (" + S2 + ")."),
    p("The scale took decades to build. The company and its subsidiaries passed 100 million tonnes in 1980-81, 200 million in 1991-92, 300 million in 2003-04 and 400 million in 2008-09. The money turned earlier than the tonnage: after the loss-making seventies and eighties, profits began a steady rise in 1991-92, and in 1995-96 the government approved a financial restructuring that waived Rs 891.7 crore of interest, converted Rs 904.18 crore of loan arrears into preference equity and granted a moratorium on the rest (" + S2 + ")."),
    p("Prices were slowly handed to the market. Retention pricing, under which the state fixed what coal cost, was amended in 1982 and then dismantled: the mid-nineties deregulated certain grades and closed the Coal Price Regulation Account, and in 1996-97 financial viability became the basis for approving new projects. In 2005-06 the company introduced sale by e-auction (" + S2 + ")."),
  ]},
  {"heading": "4. The biggest offer India had seen", "blocks": [
    p("By 2008 Coal India was a Navratna, a status giving its board more freedom, and in 2009-10 it converted into a public limited company (" + S2 + "). In October 2010 the government put a tenth of it on sale: an offer for sale of 63,16,36,440 shares in a band of Rs 225 to Rs 245, retail buyers and employees getting a Rs 12.25 discount (" + S8 + ")."),
    p("The offer closed on 21 October 2010 and broke every record the Indian market had. It was subscribed 15.3 times; aggregate demand came to Rs 2,35,276.55 crore; institutions bid 24.62 times their reserve, with foreign investors alone putting in about $27 billion; and 16.36 lakh retail applications arrived, the most for any state-run offer (" + S2 + "). VCCircle reported applications worth $52 billion, against the previous record, Reliance Power's Rs 1.9 lakh crore in 2008 (" + S7 + "). One corner stayed cold: fewer than a tenth of the reserved employee shares were taken, after unions called for a boycott and workers in the interiors struggled to open demat accounts (" + S7 + ")."),
    p("The shares listed on 4 November 2010 at Rs 291 against the Rs 245 issue price and closed their first day above Rs 342 (" + S2 + "; " + S8 + "). Nine months later, on 8 August 2011, Coal India entered the Sensex, the fastest entry the index had seen. Nine days after that, on 17 August 2011, it became the most valuable company in the country, at Rs 2,51,296 crore - a state coal company at the top of the market. The government had granted it Maharatna status that April (" + S2 + ")."),
    fig("photos/lr55-int2.jpg", "Abstract plate: a thick prospectus on a stock-exchange counter, a brass listing bell behind it slightly out of focus, morning light across the paper", "The offer that broke the records."),
  ]},
  {"heading": "5. Scale, and the miss", "blocks": [
    p("The half-billion-tonne year came in 2015-16, 538.75 million tonnes, a single-year jump of 44.51 million tonnes that remains the company's largest, and gross sales crossed a lakh crore for the first time. The 600-million-tonne mark fell in 2018-19. Along the way the company settled national wage agreements for a workforce that numbered 3.63 lakh non-executive staff in 2012 (" + S2 + ")."),
    p("Today the company describes itself as the world's largest coal producer and one of the largest corporate employers anywhere: 2,12,066 employees as of 1 April 2026, 295 working mines - 121 underground, 163 opencast, 11 mixed - across 85 mining areas in eight states. It says it supplies about 75% of India's coal, feeds about 55% of the country's power generation and meets about 40% of its primary commercial energy needs; its Gevra mine in Chhattisgarh is Asia's largest opencast (" + S4 + ")."),
    p("The latest year was a miss, and it is stated plainly. In 2025-26 Coal India produced 768.19 million tonnes against a target of 875 million, down 1.7% from 781.06 million the year before; four of its seven producing subsidiaries declined, with heavy rains in Jharkhand and Maharashtra cited. Offtake fell to 744.88 million tonnes. Net profit dropped to Rs 31,094.29 crore from Rs 35,505.79 crore, on higher revenue; the board declared a final dividend of Rs 5.25 a share (" + S6 + "; " + S5 + "). Even so, March's e-auction prices ran 45% above notified prices, and stocks at pitheads rose to 129.96 million tonnes (" + S6 + "; " + S5 + ")."),
  ]},
  {"heading": "6. Selling slices", "blocks": [
    p("The state, which held over 63% at the start of this year, has begun selling pieces. In May it sold up to 2% of Coal India through an offer for sale at a floor of Rs 412 a share, expected to raise over Rs 5,000 crore (" + S5 + ")."),
    p("Then came Friday. Mahanadi Coalfields, the 1992 subsidiary, listed on BSE after an offer for sale of 66.18 crore shares at Rs 136 - Rs 9,000 crore, subscribed 1.52 times, every rupee of it going to Coal India, which sold a tenth and keeps the rest (" + S9 + "). The debut was nothing like its parent's: Mahanadi opened at Rs 133.15 and closed at Rs 132.60, down 2.5% (" + S10 + "). Sixteen years apart, the same government sold the same product by the same route; the market embraced the parent and shrugged at the child."),
    p("The company itself is hedging the long term: 257 megawatts of solar capacity installed, with targets of 3 gigawatts by 2027-28 and 9.5 gigawatts by 2029-30; coal-gasification ventures with BHEL, GAIL and BPCL; and a push into critical minerals (" + S4 + "). A company nationalised to secure the country's energy now sells pieces of itself to the market and plants solar panels on mined-out land - while supplying three-quarters of the coal India burns. The imprint of 1975 holds: the state still owns it, sets its targets, and decides what is sold."),
    fig("photos/lr55-int3.jpg", "Abstract plate: a share certificate beside a small potted sapling on a mine-office windowsill, spoil heaps soft in the distance, late afternoon light", "The certificate and the sapling - what the company sells, and what it plants."),
  ]},
 ],
}

path = '/downloads/morning-paper/editions-src/longreads.json'
d = json.load(open(path))
d['55'] = lr
json.dump(d, open(path, 'w'), ensure_ascii=False, indent=1)
print('added LR55; keys now:', sorted(d.keys(), key=int)[-3:])
