#!/usr/bin/env python3
"""Add longreads.json['59'] - the L&T long read, Thursday 3 December 2026."""
import json

def L(url, txt):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)

def p(html):
    return {'t': 'p', 'html': html}

MINT = 'https://www.livemint.com/Companies/nOERCf3SZR2jQwmPEyVoNN/Larsen-and-Toubro-Danish-duos-Indian-legacy.html'
FORBES = 'https://www.forbesindia.com/article/leadership/lampt-and-the-growth-of-a-selfdependent-india-after-1947/93894/1'
GOODRET = 'https://www.goodreturns.in/company/larsen-toubro/history.html'
MAG = 'https://rmaward.asia/rmawardees/holck-larsen-henning/'
LT = 'https://www.larsentoubro.com/corporate/about-lt-group'
WIKI = 'https://en.wikipedia.org/wiki/Larsen_%26_Toubro'
BS_ARI = 'https://www.business-standard.com/article/economy-policy/we-played-a-vital-role-in-arihant-l-t-109072700002_1.html'
FE = 'https://www.financialexpress.com/business/industry-lampt-q2-results-net-profit-jumps-32-to-rs-5202-crore-order-inflows-rise-28-4370653/'
HINDU_NAIK = 'https://www.thehindu.com/news/cities/mumbai/the-man-who-took-on-ambani-birla-to-save-lt/article20553489.ece'

l_mint = L(MINT, "Mint's company profile")
l_forbes = L(FORBES, "Forbes India's profile")
l_goodret = L(GOODRET, "the company's timeline")
l_mag = L(MAG, "the Magsaysay citation")
l_lt = L(LT, "L&T's own overview")
l_wiki = L(WIKI, "the public record")
l_bs = L(BS_ARI, "Business Standard's report")
l_fe = L(FE, "Financial Express' results report")
l_hindu = L(HINDU_NAIK, "The Hindu's account")

groups = [
    {'heading': '1. A desk too small for two', 'blocks': [
        p(f"In 1938, a year before the world went to war, two Danish engineers arrived in Bombay to represent a dairy-equipment maker from home. Henning Holck-Larsen and Soren Kristian Toubro had been friends since school; their new agency, Larsen & Toubro, ran from an office so small it could not fit both of them at once. The founding team was the two of them, a clerk and a messenger, and a motto: 'In Service Lies Success' ({l_mint}; {l_mag})."),
        p(f"The war made the company. When Europe closed in 1939, imports from Denmark, Norway and Germany stopped, and the agency business was finished. The partners opened a workshop instead - repairing and refitting war-struck ships, running what the Magsaysay citation calls the first emergency floating dock in Bombay harbour, converting Allied merchant vessels for war. When German engineers could no longer serve India, the Tatashanded the unknown Danes a job: a soda ash plant, in 1940. They executed it, and the reputation never left ({l_mint}; {l_mag})."),
        p("Neither man went home. They had come to sell someone else's machines; they stayed to build a country that would need its own. Holck-Larsen would later call India his karmabhoomi - the land of his work - and he meant it literally: he lived there the rest of his life."),
    ]},
    {'heading': '2. The country walks in', 'blocks': [
        p(f"Peace brought a choice. War-surplus Caterpillar earthmovers were suddenly available at attractive prices, and buying them took more capital than two partners had - so on 7 February 1946 they incorporated Larsen & Toubro Private Limited, and asked Indian investors in. The same year they set up Engineering Construction & Contracts, ECC, to build rather than sell; offices followed in Calcutta, Madras and New Delhi in 1947, and in 1948 the company bought 55 acres of marsh and jungle at Powai, in what was then Bombay's outskirts, for a factory ({l_wiki}; {l_forbes}; {l_goodret})."),
        p(f"In December 1950, L&T listed, with a paid-up capital of Rs 20 lakh and that year's turnover of Rs 1.09 crore. Independent India's five-year plans were the business plan: the company made equipment for cement, steel and power - the machinery of import substitution - and when Verghese Kurien drew up his blueprint for the Amul milk cooperative in Gujarat's Kaira district, L&T built India's first indigenous dairy machinery for it. Its switchgear made its name for quality ({l_forbes}; {l_mag}; {l_mint})."),
        p(f"By 1976, when the Ramon Magsaysay Award honoured Holck-Larsen for international understanding, the citation recorded what the founding had become: more than 25,000 Indian shareholders owning 97% of the company, orders from 28 countries, and only two foreign technicians left to Indianise. Toubro had retired from active management in 1962; Holck-Larsen retired as chairman in 1978. L&T became something rare anywhere - a large company with no promoter ({l_mag}; {l_mint})."),
    ]},
    {'heading': '3. The man from the shopfloor', 'blocks': [
        p(f"In November 1964, a 22-year-old engineering graduate from Gujarat answered an L&T recruitment ad. Anil Manibhai Naik was the son of a Gandhian freedom fighter, new to Bombay, new to English, joining a company that hired mostly from the IITs. On his first day a workshop foreman, T Baker, told him: 'Since 1958, I've recruited 41 engineers and sacked 38. I don't want you to be the 39th.' Naik went to the grease of the Powai shopfloor and stayed ({l_forbes})."),
        p(f"In the 1980s Naik drove the transformation of another marshland - Hazira, on the Gujarat coast - into a mega engineering complex. Out of it came the first hydrocracker reactor to carry a Made in India label, in 1989-90, then nuclear reactors. The heavy-engineering ledger runs through the country's strategic programme: end-shields for the Kakrapar atomic power project in 1985, 400 kV transmission works from 1987, and the forgings joint venture with the Nuclear Power Corporation that can press 120-tonne pieces ({l_forbes}; {l_goodret}; {l_wiki})."),
        p(f"ECC, meanwhile, had grown past its own balance sheet: when it bid for an airport in Abu Dhabi in 1976 and could not meet the financial qualification, it was merged into L&T. It survives as L&T Construction, today the largest slice of the group's revenue ({l_wiki})."),
        {'t': 'figure', 'img': 'photos/lr59-int1.jpg', 'alt': "Abstract plate: a vast fabrication hall at first light, a reactor shell on its side ringed by welders' arcs, a measuring chain and plumb line in the foreground", 'caption': "Hazira: the shopfloor that outgrew the licence raj."},
    ]},
    {'heading': '4. The hull', 'blocks': [
        p(f"In July 2009, India launched its first nuclear-powered submarine, INS Arihant - at the time the largest and heaviest vessel ever built in the country. The Navy and the Defence Research and Development Organisation owned the design; the detailed engineering, in 3D modelling, came from L&T's submarine design centre, and the company said its own contribution was the single largest, from the first plate cut to the launch ({l_bs})."),
        p(f"Defence is now an industry line, not a favour: as of 2024 L&T is India's largest private-sector defence manufacturer by revenue, production partner with DRDO for the Zorawar light tank, and an entrant into space launch vehicles and satellites ({l_wiki})."),
        p("The thread from 1939 is direct. A firm that learned fabrication by repairing warships in a wartime harbour ended up building the hull of India's most guarded machine. The skills did not change direction; they changed scale."),
    ]},
    {'heading': '5. The siege years', 'blocks': [
        p(f"A blue chip with no promoter is an invitation. 'Between 1987 and 2004, we were under the constant threat of takeover,' Naik says. Dhirubhai Ambani's Reliance accumulated a stake in the late 1990s; when financial institutions opposed a buyout, Reliance sold its 10% to Grasim, the Aditya Birla Group company that competed with L&T in cement, and the second siege began ({l_forbes}; {l_hindu})."),
        p(f"Naik's answer was surgery, not a moat. He sold or shut sixteen non-core businesses collected over the licence-raj years - footwear, bottles, shipping among them - and demerged the cement division, which Grasim acquired in a settlement mediated by S. Gurumurthy. 'We are in the very specialised business of building dams, coastal roads, undersea tunnels,' Naik says. 'Cement is a commodity.' Joint ventures with Komatsu, Case and Niro were exited; the land became a real-estate play ({l_forbes}; {l_hindu})."),
        p(f"The lock that holds it is people. The L&T Employees' Trust is the company's largest shareholder at 14.18%, an ownership answer to the raiders that Kumar Mangalam Birla acknowledged at the truce: employee ownership of the company. Options plus five bonus issues between 2006 and 2019 made, by Naik's estimate, 6,000 employee millionaires. The warts are real too: a 2014 run at a banking licence failed, and in January 2025 the current chairman, S N Subrahmanyan, drew public anger for endorsing a 90-hour work week ({l_forbes}; {l_hindu}; {l_mint}; {l_wiki})."),
    ]},
    {'heading': '6. What the order book says', 'blocks': [
        p(f"The company that began at a desk too small for two now employs, directly and on contract, in the hundreds of thousands, works in over 50 countries, and carries a record order book of Rs 8.5 lakh crore. In the quarter to September 2026 it won Rs 1.48 lakh crore of new orders, up 28% on the year; revenue rose 16% to Rs 78,750 crore and profit 32% to Rs 5,202 crore, with 58% of revenue international. Its chairman calls the order book multi-year revenue visibility ({l_fe}; {l_lt})."),
        p(f"The public record of what it has built reads like a map of the republic's landmarks: the Lotus Temple in Delhi, the Statue of Unity in Kevadia, the Narendra Modi Stadium in Ahmedabad, the Ram Mandir in Ayodhya - alongside the refineries, reactors, metros and transmission lines that never get postcards ({l_wiki})."),
        p("The decision scene is 1939, not a boardroom: two foreigners whose import business the war had just killed, choosing to stay and make the thing they could no longer sell. Every later choice - Indian capital in 1946, an Indian listing in 1950, Indian engineers over foreign ones, employees over raiders - is that first decision repeated. The motto they painted on a cubicle wall in Ballard Estate is still the one the company prints: In Service Lies Success."),
        {'t': 'figure', 'img': 'photos/lr59-int2.jpg', 'alt': "Abstract plate: a city skyline under construction at dusk, tower cranes in silhouette, a small yellow flag with a black logo on the highest scaffold", 'caption': "Eight decades on: the skyline is the ledger."},
    ]},
]

lr = {
    'title': 'The desk too small for two',
    'fact': "A Slow Burn long read, Thursday 3 December 2026. In 1938 two Danish engineers opened a Bombay agency so small it could not fit both of them; the war killed their import business and made their company instead. Larsen & Toubro became the firm with no promoter that built India's dairy machinery, refineries, reactors and the hull of INS Arihant, survived sieges by the Ambani and Birla groups, and today carries a record order book of Rs 8.5 lakh crore.",
    'thumb': 'photos/lr59-hero.jpg',
    'hero': {'img': 'photos/lr59-hero.jpg', 'alt': "Abstract plate: a tiny 1930s Bombay office desk by a harbour window, two chairs that do not quite fit, ship silhouettes and scaffolding sketched outside", 'caption': "Abstract plate for the long read - the agency office the war outgrew."},
    'groups': groups,
    'audio': {},
}

d = json.load(open('/downloads/morning-paper/editions-src/longreads.json'))
d['59'] = lr
json.dump(d, open('/downloads/morning-paper/editions-src/longreads.json', 'w'), ensure_ascii=False, indent=2)
words = sum(len(b.get('html','').split()) for g in groups for b in g['blocks'] if b['t']=='p')
print("lr59 written,", len(groups), "groups, ~", words, "raw words (incl. markup)")
