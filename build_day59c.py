#!/usr/bin/env python3
"""Ed59 groups 10-13 + assemble editions-src/day-59.json"""
import json

def L(url, txt):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)

U_BHAV = 'https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261202_F_0000.CSV'
U_RBI_OCT = 'https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742'
U_NDTV = 'https://www.ndtvprofit.com/markets/stock-market-today-all-you-need-to-know-going-into-trade-on-dec-3-12409252'

card = ("<p style=\"color:#64748b;font-size:13px\">Open lines, BSE official closes, Wednesday 2 December: "
        "<b>Kotak Mahindra Bank</b> 519.00 (-0.38%) - trigger holds, twenty-sixth session above 437.55 (day's low 512.60); stop far away at 420. "
        "<b>ONGC</b> 221.20 (-1.25%) - fourteenth session below the 228 breakout line (high 225.85); coil floor 218.50 intact (low 220.80). "
        "<b>JSW Steel</b> 1,318.05 (-1.56%) - target 1,370 untouched (high 1,338.65); floor 1,158.95 far. "
        "<b>Hindalco</b> 921.25 (+1.04%) - closed back above the 911-912 zone after dipping to 906.40 intraday; no stop was published, so the dip ends nothing. "
        "Ledger: <b>HCLTech</b> 1,394.30 (-2.75%), resolved earlier at the 1,468.00 exit; <b>Infosys</b> 1,156.00 (-1.83%). "
        "Shelved: <b>Voltas</b> 1,181.00 (-0.59%); <b>Tech Mahindra</b> 906.50 (-1.89%), a normal post-bonus quote.</p>")

cx = round(204.5 + (221.20 - 218.50) * ((591.3 - 204.5) / (238.75 - 218.50)) / 2, 1)
# match Ed58 geometry: they used half-scale (19.09 px/rupee); recompute exactly:
cx = round(204.5 + (221.20 - 218.50) * 19.09, 1)
ongc = ('<svg viewBox="0 0 760 125" role="img" aria-label="ONGC: coil floor to coil top, Wednesday close marked">'
        '<text x="8" y="44" font-size="23">ONGC</text>'
        '<line x1="204.5" x2="591.3" y1="38" y2="38" stroke="#15803d" stroke-width="10"/>'
        '<circle cx="%s" cy="38" r="10" fill="#172b3c"/>'
        '<text x="204.5" y="82" font-size="19" text-anchor="middle">floor 218.50</text>'
        '<text x="591.3" y="82" font-size="19" text-anchor="middle">coil top 238.75</text>'
        '<text x="%s" y="18" font-size="19" text-anchor="middle">Wed close 221.20</text>'
        '<text x="386.0" y="82" font-size="19" text-anchor="middle" fill="#64748b">breakout line 228</text></svg>' % (cx, cx))

groups = []

groups.append({'heading': 'Setup board', 'blocks': [
    {'t': 'p', 'html': "Wednesday resolved nothing. All four open lines stay on the watchlist: Kotak's trigger holds a twenty-sixth session, ONGC's coil floor a fourteenth, JSW Steel's 1,370 target untested, and Hindalco back above its zone - the close at 921.25 recovered the 911-912 band after an intraday dip to 906.40. No stop was published on the Hindalco line, so the dip ends nothing; the close is the print, and it is stated without inference (%s)." % L(U_BHAV, "BSE's official bhavcopy")},
    {'t': 'p', 'html': "Tech Mahindra remains a normal quote: 906.50, down 1.89%%, and the shelved line stays shelved unless it clears the published screen afresh. Cash-only swing setups under Rs 1,500 a share; research, not advice. The vocabulary: a trigger is the price that would activate a line, the coil floor its lower bound, the breakout line the level above which a move resumes, and the zone the band a close must hold."},
    {'t': 'chart', 'svg': card},
    {'t': 'chart', 'svg': ongc},
]})

scores = json.load(open('/downloads/morning-paper/editions-src/day-58.json'))['edition']['groups'][10]
groups.append(scores)

groups.append({'heading': 'The week ahead', 'blocks': [
    {'t': 'rows', 'items': [
        {'n': '1', 'title': 'Thu 3 Dec', 'detail': "The Reserve Bank's meeting continues, decision Friday. Matangi Rubber's issue closes; Vishwas Refoils opens on the BSE SME board; Monomark Engineering and Swara Baby Products trade their second day. Bank unions strike at PNB, IDBI Bank and Indian Bank (NDTV Profit). Jensen Huang appears publicly before the US Senate Banking Committee at 10:00 AM Eastern."},
        {'n': '2', 'title': 'Fri 4 Dec', 'detail': "The Reserve Bank's rate decision lands, with the repo rate at 5.50% since the October rise (the Reserve Bank's October statement: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742). Monomark and Swara close; Integris Medtech opens; US November jobs data arrives."},
        {'n': '3', 'title': 'Next week', 'detail': "The NYSE and Nasdaq move to 23-hour trading from 6 December; Monomark's allotment is expected 7 December; Matangi's listing is tentatively 8 December; the Federal Reserve decides on 9 December."},
        {'n': '4', 'title': 'After that', 'detail': "OpenAI's gpt-5 line and o3 retire on 11 December, the same day Tata Sons' compliance response is due to the Reserve Bank - Fortune India reports the plan goes by 10 December. The European Central Bank decides on 17 December."},
    ]},
]})

groups.append({'heading': 'Notes on this edition', 'blocks': [
    {'t': 'bullets', 'items': [
        "Sources read for this edition: Anadolu and Reuters via Al Arabiya for Iran's claims; the UK Maritime Trade Operations centre's own warning for the confirmed incident; CNBC for oil, the region and the rhetoric; The Hindu BusinessLine, India Today and Reuters for the India close; PTI and Moneycontrol for the rupee; The Hindu BusinessLine's preview for the policy calls; CNBC-TV18 for flows and corporate filings; NDTV Profit for the day-one IPO tallies and morning corporate brief; Stooq for the dollar index; Dow Jones for gold; Sharecast for the US close; Nikkei's own market data for Tokyo; SquawkNews for the ten-year yield; Axios for the NSA; the BBC for Anthropic's claim; CFO Dive and Reuters for Nvidia's filing; the Senate committee's own page for the testimony; CNBC, Salesforce's own release and Dow Jones for earnings; PTI and ET for the IPOs; BSE's official bhavcopy for every Indian price.",
        "Iran's tanker claims are printed as claims, alongside the UK watchdog's confirmed incident, each worded as the source worded it - 'mines' and 'unknown projectile' are not the same sentence, and this paper does not merge them. The rupee is printed on the market-close series; the news wires disagree on the exact paise move, so the paper prints the close, not the gap. FII and DII figures are provisional, compiled by the exchanges and reported by CNBC-TV18. After-hours moves are market pricing, printed as such. Rate calls cited in market reports are market calls, not forecasts; no predictions are printed.",
        "This paper reports and explains; it does not predict.",
    ]},
    {'t': 'closing', 'html': 'See you tomorrow.'},
]})

a = json.load(open('/tmp/ed59_groups_a.json'))
b = json.load(open('/tmp/ed59_groups_b.json'))
allg = a + b + groups
d = {
    'day': 59,
    'meta': {'date': 'Thursday 3 December 2026', 'short': 'Thu 3 Dec', 'longread': '59'},
    'edition': {
        'fact': "Edition 59. Thursday 3 December 2026. This edition runs WORDCOUNT words. Iran's Revolutionary Guards claimed two more tankers struck mines in the Strait of Hormuz overnight, while the UK's maritime watchdog confirmed an LNG tanker struck by an 'unknown projectile', crew safe; the Sensex fell 852 points into the Reserve Bank's decision window and the rupee slid to a provisional 92.97; the NSA called for urgent encryption upgrades after private AI warnings; and Jensen Huang testifies publicly in Washington today. The long read: L&T - two Danes, a desk too small for both, and the firm that built India's refineries, reactors and a submarine hull.",
        'intro': "The 5-minute lead route is first - the whole front page in five minutes; sections carry the detail. The long read: how a two-man Danish agency in wartime Bombay became L&T - the company with no promoter that outbuilt the licence raj, fought off two of India's biggest business houses, and fabricated the hull of INS Arihant.",
        'groups': allg,
    },
}
json.dump(d, open('/downloads/morning-paper/editions-src/day-59.json', 'w'), ensure_ascii=False, indent=2)
print('day-59.json written,', len(allg), 'groups')
for g in allg:
    print(' ', g['heading'], [b['t'] for b in g['blocks']])
