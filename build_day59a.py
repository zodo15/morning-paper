#!/usr/bin/env python3
"""Ed59 groups 1-7 -> /tmp/ed59_groups_a.json"""
import json

def L(url, txt):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)

U_AA = 'https://www.aa.com.tr/en/middle-east/2-oil-tankers-explode-after-striking-naval-mines-in-strait-of-hormuz-iran-says-/4144875'
U_ALARABIYA = 'https://english.alarabiya.net/News/middle-east/2026/12/02/iran-s-irgc-says-two-oil-tankers-hit-sea-mines-in-strait-of-hormuz'
U_UKMTO = 'https://www.ukmto.org/-/media/ukmto/products/20261202-ukmto_warning_229-26.pdf'
U_CNBC_OIL = 'https://www.cnbc.com/2026/12/02/oil-price-shipping-hormuz-wti-brent.html'
U_HBL = 'https://www.thehindubusinessline.com/markets/sensex-nifty50-today-stock-market-highlights-2nd-december-2026/article71765417.ece'
U_ITODAY = 'https://www.indiatoday.in/business/market/story/market-closing-sensex-ends-852-points-lower-nifty-below-25700-tcs-down-3-it-stocks-fall-3052055-2026-12-02'
U_BREC = 'https://www.brecorder.com/news/40451742/indian-shares-extend-losses-as-high-crude-us-yields-intensify-profit-taking'
U_HINDU_R = 'https://www.thehindu.com/business/rupee-drops-55-paise-to-settle-at-9297-against-us-dollar/article71768820.ece'
U_MC_R = 'https://www.moneycontrol.com/news/business/banks/rupee-falls-48-paise-to-two-week-low-of-92-98-on-higher-crude-omc-dollar-demand-14094141.html'
U_HBL_MPC = 'https://www.thehindubusinessline.com/money-and-banking/rbi-mpc-begins-three-day-review-amid-divided-calls-for-25-50-bps-rate-hike/article71767874.ece'
U_AXIOS = 'https://www.axios.com/2026/12/02/nsa-ai-encryption-upgrade-warning'
U_BBC = 'https://www.bbc.com/news/articles/c6y80vl349zko'
U_CFODIVE = 'https://www.cfodive.com/news/nvidia-cfo-says-10q-delayed-diligence-sec-legal-regulation/876058/'
U_REUTERS_SEC = 'https://www.reuters.com/3fec1b0a85a0/world/us-secs-nvidia-probe-is-examining-potential-accounting-issues-sources-say-2026-11-20/'
U_SENATE = 'https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls'
U_CNBC_CRM = 'https://www.cnbc.com/2026/12/02/salesforce-crm-q3-earnings-report-2027.html'
U_CRM_PR = 'https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/'
U_DJ_CRM = 'https://www.morningstar.com/news/dow-jones/202612028365/salesforce-stock-slumps-as-stronger-dollar-will-weigh-on-4q-2nd-update'
U_STOOQ_DXY = 'https://stooq.com/q/d/?i=y&o=0000001&s=dx.f'
U_DJ_GOLD = 'https://www.morningstar.com/news/dow-jones/202612026300/comex-gold-settles-143-higher-at-365190-data-talk'
U_SQUAWK_10Y = 'https://squawknews.com/news/1005929-india-10-year-benchmark-bond-yield-ends-at-7-3107'
U_NIKKEI = 'https://indexes.nikkei.co.jp/en/nkave/archives/summary?dt=12022026&idx=nk225'
U_CNBC_FII = 'https://www.cnbctv18.com/market/fiis-diis-remain-net-buyers-on-december-2-foreign-investors-purchase-rs-1288-crore-in-equities-20046785.htm'
U_PTI_MAT = 'https://www.ptinews.com/detail/business/Matangi-Rubber-IPO-subscribed-31-21-times-on-Day-2/4316350'
U_ET_MONO = 'https://m.economictimes.com/markets/ipos/fpos/monomark-engineering-ipo-opens-today-check-the-price-band-and-other-key-details-should-you-subscribe/amp_articleshow/136358004.cms'
U_BT_SWARA = 'https://www.businesstoday.in/markets/ipo-corner/story/swara-baby-products-ipo-opens-for-subscription-today-should-you-apply-check-rating-reviews-570636-2026-12-02'
U_NDTV = 'https://www.ndtvprofit.com/markets/stock-market-today-all-you-need-to-know-going-into-trade-on-dec-3-12409252'
U_CNBC_S2W = 'https://www.cnbctv18.com/photos/market/stocks-to-watch-for-december-3-bse-jio-platforms-indigo-fortis-healthcare-share-price-20046660.htm'
U_BHAV = 'https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261202_F_0000.CSV'
U_RBI_OCT = 'https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742'
U_LTTS = U_CNBC_S2W

groups = []

groups.append({'heading': 'The 5-minute lead route', 'blocks': [
    {'t': 'p', 'html': "Day two of the tanker claims. Iran's Revolutionary Guards said two more oil tankers exploded and caught fire after striking naval mines in the Strait of Hormuz on Tuesday night - one near Oman's port of Khasab, the other in the eastern strait - after claiming three strikes on Tuesday; it named no vessels (%s; %s)." % (L(U_AA, "Anadolu's report"), L(U_ALARABIYA, "Reuters via Al Arabiya"))},
    {'t': 'p', 'html': "What the watchdog confirmed. The UK Maritime Trade Operations centre reported a verified incident: an LNG tanker struck by an 'unknown projectile' while outbound in the strait, crew safe. Note the wording - Iran says mines, the watchdog says a projectile; this paper prints both, attributed (%s)." % L(U_UKMTO, "UKMTO's warning 229-26")},
    {'t': 'p', 'html': "Oil steadied after Tuesday's surge. Brent settled at $95.33, up 54 cents, and WTI at $86.99, up 58 cents; US crude inventories rose 3.3 million barrels against a 363,000 build expected, and Gulf exports ran above 80%% of pre-war levels in November on tanker-tracking data (%s)." % L(U_CNBC_OIL, "CNBC's oil report")},
    {'t': 'p', 'html': "India falls again into the RBI's decision window. The Sensex dropped 852.39 points, 1.01%%, to 83,630.69 and the Nifty 0.86%% to 25,670, a second day of losses as crude rose and the central bank's three-day meeting opened; TCS fell 3%% (%s; %s)." % (L(U_HBL, "The Hindu BusinessLine's highlights"), L(U_ITODAY, "India Today's close report"))},
    {'t': 'p', 'html': "The rupee's weakest close in two weeks. It settled at a provisional 92.97, about half a percent lower, as the Reserve Bank scaled back its special dollar window for state refiners and crude jumped; the policy decision lands Friday (%s; %s)." % (L(U_HINDU_R, "PTI's report"), L(U_MC_R, "Moneycontrol's report"))},
    {'t': 'p', 'html': "The NSA's encryption warning. The US National Security Agency called for an immediate acceleration in encryption upgrades, saying AI companies have privately disclosed discoveries that put existing systems at risk - days after Anthropic published its encryption research (%s)." % L(U_AXIOS, "Axios' report")},
    {'t': 'p', 'html': "Nvidia's delayed filing. The finance chief said the quarterly filing is delayed for 'more diligence' amid a reported SEC look at its accounting; Jensen Huang testifies publicly before the Senate Banking Committee today at 10:00 AM Eastern (%s; %s)." % (L(U_CFODIVE, "CFO Dive's report"), L(U_SENATE, "the committee's page"))},
    {'t': 'p', 'html': "Today. Matangi Rubber's issue closes after a 31-times second day; Vishwas Refoils opens; the Reserve Bank's meeting continues, decision Friday. The long read: L&T - two Danes, a desk too small for both, and the firm that built India's refineries, reactors and a submarine hull."},
]})

groups.append({'heading': 'Front page', 'blocks': [
    {'t': 'p', 'html': "What Iran claimed, day two. The Revolutionary Guards' navy said two more tankers struck naval mines and caught fire in the strait on Tuesday night, one near Khasab and one in the eastern part, repeating Tuesday's claim of three strikes; again no vessel names, flags or owners were given (%s; %s)." % (L(U_AA, "Anadolu's report"), L(U_ALARABIYA, "Reuters via Al Arabiya"))},
    {'t': 'p', 'html': "What the UK watchdog confirmed. The UK Maritime Trade Operations centre issued warning 229-26: a 'verified report of an incident involving an LNG Tanker struck by an unknown projectile whilst transiting outbound the Strait of Hormuz', with the crew safe. The word is projectile, not mine - the two accounts are printed as they were made, not merged (%s)." % L(U_UKMTO, "UKMTO's warning")},
    {'t': 'p', 'html': "The rhetoric around it. Iran's armed forces chief, Ali Abdollahi, said Tehran would target regional energy infrastructure if Iran's own is attacked; President Trump said he is fine with a change of Iran's leadership, and US officials say an attack on Iran remains on the table (%s)." % L(U_CNBC_OIL, "CNBC's report")},
    {'t': 'p', 'html': "The numbers behind the tape. US crude inventories rose 3.3 million barrels last week against an expected 363,000, the Energy Information Administration said; tanker-tracking data shows Gulf exports above 80%% of pre-war levels in November; ING says significantly higher prices are unlikely - a bank's view, printed as one (%s)." % L(U_CNBC_OIL, "CNBC's oil report")},
    {'t': 'p', 'html': "The market's answer. Brent settled at $95.33, up 54 cents, and WTI at $86.99, up 58 cents - a pause after Tuesday's near-5%% jump, holding most of the war premium (%s)." % L(U_CNBC_OIL, "CNBC's oil report")},
    {'t': 'p', 'html': "Saudi Arabia, the same night. The Saudi-led coalition said it intercepted a Houthi ballistic missile fired toward Jazan, extending the week's exchange of strikes across the region (%s)." % L(U_CNBC_OIL, "CNBC's report")},
    {'t': 'p', 'html': "India's session, framed. The Sensex's 852-point fall was the second straight daily loss, wiping Rs 6.6 lakh crore off investor wealth by India Today's count; foreign investors were net buyers of Rs 1,288 crore and domestic institutions Rs 2,268 crore, per exchange data reported by CNBC-TV18. Reports attribute the fall to crude, US yields and pre-policy caution - and Reuters notes foreign inflows thinned as global AI-heavy markets recovered (%s; %s; %s)." % (L(U_ITODAY, "India Today's close report"), L(U_CNBC_FII, "CNBC-TV18's flow report"), L(U_BREC, "Reuters' market report"))},
    {'t': 'p', 'html': "The rupee, in detail. It settled at a provisional 92.97 against the dollar, about half a percent weaker on the day - the news wires disagree on the exact paise move, so this paper prints the close, not the gap. The drivers reported: a fresh crude surge and the Reserve Bank's decision to scale back the special dollar-supply window for state refiners, which pushes oil companies' dollar demand into the market. It is the weakest close in two weeks, not a record (%s; %s)." % (L(U_HINDU_R, "PTI's report"), L(U_MC_R, "Moneycontrol's report"))},
    {'t': 'p', 'html': "The RBI setup. The Monetary Policy Committee began its three-day review on Wednesday; the decision is Friday. The Hindu BusinessLine reports the calls are divided between a quarter- and a half-point rise - market calls, printed as such. The repo rate has been 5.50%% since the October rise (%s; %s)." % (L(U_HBL_MPC, "The Hindu BusinessLine's preview"), L(U_RBI_OCT, "the Reserve Bank's October statement"))},
]})

groups.append({'heading': 'Markets', 'blocks': [
    {'t': 'p', 'html': "US, Wednesday: Dow 51,257.32 (+0.63%), S&P 500 7,401.26 (+0.04%), Nasdaq 24,689.01 (-0.45%) - the Dow carried by healthcare and financials while AI-linked stocks were sold; Nvidia fell 3%. ADP's November tally came in at 76,000 jobs against 80,000 expected, with October revised to 67,000. Macy's comparable sales rose 1% and it raised its full-year outlook for a third time (Sharecast's close report)."},
    {'t': 'p', 'html': "Yields and the dollar. The ten-year Treasury yield sat at 5.066%%. The dollar index was little changed near 104.7 - 104.703 on Stooq's series, up 0.02%% - holding its highest levels since March 2025 (%s)." % L(U_STOOQ_DXY, "Stooq's dollar index data")},
    {'t': 'p', 'html': "Asia and Europe, Wednesday: the Nikkei rose 276 points to 60,632, a fifth straight gain (%s). Europe's STOXX 600 added 1.12%% to 656.02, a two-week high, with defence shares leading (Dow Jones' data note; Reuters' report)." % L(U_NIKKEI, "Nikkei's own market data")},
    {'t': 'p', 'html': "India, Wednesday: Sensex 83,630.69 (-1.01%%), Nifty 25,670.00 (-0.86%%); the Sensex's day low was 83,215.06. TCS, IndiGo, HCLTech, Titan, Airtel and PowerGrid were the laggards; Trent, Adani Ports, Axis Bank and M&M the winners. The ten-year yield ended at 7.3107%% from 7.2884%% (%s; %s; %s)." % (L(U_HBL, "The Hindu BusinessLine's highlights"), L(U_ITODAY, "India Today's close report"), L(U_SQUAWK_10Y, "the bond-yield flash"))},
    {'t': 'p', 'html': "Commodities and the rupee, Wednesday: Brent $95.33 (+54 cents) and WTI $86.99 (+58 cents) (%s). Gold snapped a two-session losing streak: December Comex settled 1.43%% higher at $3,651.90, its best since 19 November (%s). The rupee settled at a provisional 92.97, about half a percent weaker (%s)." % (L(U_CNBC_OIL, "CNBC's oil report"), L(U_DJ_GOLD, "Dow Jones' data note"), L(U_HINDU_R, "PTI's report"))},
]})

groups.append({'heading': 'IPOs', 'blocks': [
    {'t': 'p', 'html': "Matangi Rubber's second day: subscribed 31.21 times - non-institutional 60.32 times, retail 30.51 times, institutions 10.61 times - with bids for 15.9 crore shares against 50.9 lakh on offer, per NSE data reported by PTI. The Rs 125.16-crore issue (Rs 163 to 172 a share) closes today; listing is tentatively 8 December (%s)." % L(U_PTI_MAT, "PTI's report")},
    {'t': 'p', 'html': "Two new issues opened Wednesday. Monomark Engineering (Rs 60-65, Rs 120 crore, closing Friday) ended day one subscribed 8.07 times - non-institutional 13.06 times, retail 10.09 times. Swara Baby Products (Rs 105-111, Rs 800 crore, 2-4 December) closed day one 0.17 times subscribed (%s; %s; %s). Vishwas Refoils opens today on the BSE SME board; Integris Medtech opens Friday. Mahanadi closed 135.90, up 1.53%%, still under its Rs 136 issue price (BSE's official bhavcopy)." % (L(U_ET_MONO, "ET's issue note"), L(U_BT_SWARA, "Business Today's issue note"), L(U_NDTV, "NDTV Profit's IPO tally"))},
]})

json.dump(groups, open('/tmp/ed59_groups_a.json', 'w'), ensure_ascii=False, indent=1)
print('part A ok:', len(groups), 'groups')
