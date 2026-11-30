#!/usr/bin/env python3
"""Add longreads.json['56'] - Tata Steel, Monday 30 November 2026."""
import json

def p(html):
    return {"t": "p", "html": html}

def A(url, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)

A_HER = A('https://www.tatasteel.com/heritage/heritage.html', "Tata Steel's heritage timeline")
A_TATA = A('https://www.tata.com/about-us/tata-group-our-heritage/Our-Timeline-The-Early-Years-1868-1917', "the group's own timeline")
A_FD = A('https://www.tatasteel.com/newsroom/press-releases/india/2021/tata-steel-celebrates-its-115th-foundation-day/', "the company's foundation-day record")
A_100 = A('https://www.tatasteel.com/newsroom/press-releases/india/2007/tata-steel-a-100-years-and-still-counting/', "the centenary record")
A_FY26 = A('https://www.tatasteel.com/newsroom/press-releases/india/2026/tata-steel-4qfy2026-and-fy2026-production-and-delivery-volumes-provisional/', "the FY26 production report")
A_AGM = A('https://www.tatasteel.com/newsroom/press-releases/india/2026/119th-annual-general-meeting-agm-speech-by-natarajan-chandrasekaran-chairman-tata-steel/', "the chairman's July address")

groups = [
 {"heading": "1. The geologist's letter", "blocks": [
  p("The idea arrived as paperwork. In 1882 Jamsetji Tata read a German geologist's report on the iron-working prospects of the Chanda district, pointing to rich ore at Lohara; the plan died there, because suitable coal was nowhere near it. He was a textile man then, running the Empress Mills he had planted in Nagpur rather than Bombay, but he kept the thought of steel for nearly two decades. In 1900 he took it to Lord George Hamilton, the Secretary of State for India, in England, and set the project officially rolling. The decisive document came in 1904: a letter from the Indian geologist P N Bose, reporting rich iron-ore deposits in Mayurbhanj with limestone and coalfields close by, and a Maharaja willing to help. Ore, fuel, flux and water on one patch of ground. The site chosen was a village called Sakchi, near the meeting of two rivers (%s; %s)." % (A_HER, A_TATA)),
  p("What Jamsetji wanted was not a mill but an argument: that Indians could fund and run heavy industry themselves. He died in 1904, the year the letter arrived. The execution fell to his son Dorabji (%s)." % A_HER),
  p("The company's own account of those years reads like a checklist of everything a steel town needs, gathered one report at a time: a geologist for the ore, a viceroy's government for the permissions, a princely state for the land, and then the public for the money (%s)." % A_HER),
 ]},
 {"heading": "2. Three weeks", "blocks": [
  p("The raise is the part that still startles. In 1907, at the height of the Swadeshi movement, the Tata Iron and Steel Company went to Indian investors for its seed capital: Rs 2,31,75,000. It was raised within three weeks. On 26 August 1907 the company was registered, with a plant planned at 100,000 tonnes a year, and shares in Indian hands (%s; %s)." % (A_FD, A_100)),
  p("There was no development bank, no foreign partner, no sovereign guarantee in that number. Three weeks of subscriptions from a country that British industrial opinion considered a customer, not a competitor, is as close as Indian capitalism has to a founding transaction (%s)." % A_FD),
  p("Dorabji Tata spent the next years turning paper into ground: the first colliery in 1910, the first general manager, R G Wells, in 1909, and the town rising around the works at Sakchi (%s)." % A_HER),
 ]},
 {"heading": "3. Sakchi to Jamshedpur", "blocks": [
  p("The 'A' blast furnace began operations in 1911. In February 1912 the first ingot of steel rolled out of the Sakchi plant; the bar mills followed that October, and the second furnace came up the same year. That year the company also introduced the eight-hour working day, decades before Indian law required it (%s)." % A_100),
  p("Then the world caught fire. Through the First World War the works supplied steel for the war effort in India, and in acknowledgment of that contribution Lord Chelmsford, the Viceroy, visited Sakchi after the war and renamed it Jamshedpur, after the founder. A city had been built to feed a furnace, and now it carried his name (%s)." % A_100),
  p("The pattern set early: the company ran the town, and the town's standards became the industry's. The Jamshedpur Technical Institute opened in 1921 with 23 students; the rail mill, merchant mill and sheet mill went into operation in 1925 (%s)." % A_100),
 ]},
]

groups += [
 {"heading": "4. Welfare before law", "blocks": [
  p("The ledger of firsts is long and oddly dated: free medical care in 1915, paid leave and a provident fund in 1920, maternity benefit in 1928, a profit-sharing bonus in 1934, the first of its kind in India, and a retirement gratuity in 1937. Each preceded the law that would eventually require it. Whatever the motive, paternalism or strategy, the result was an industrial peace the company itself celebrated at seventy-five years in 2004 (%s)." % A_100),
  p("The Second World War turned the works to armour. In 1942 and 1943 the company produced special steels for defence, including the armoured cars called Tatanagars, and in 1943 its steel went into the construction of the Howrah Bridge (%s)." % A_100),
  p("After independence came the long modernisation: the two-million-tonne expansion of the 1950s, the Growth Shop in 1968, the LD converter shop in 1982 that made liquid steel in forty-five minutes where open-hearth furnaces took nearer five hundred, and, in 1967, an IBM 1401 that made Tata Steel the first institution in India to computerise its operations end to end (%s)." % A_100),
 ]},
 {"heading": "5. The auction", "blocks": [
  p("By the mid-2000s the company had renamed itself Tata Steel, in 2005, and begun buying abroad: NatSteel in Singapore, a BlueScope venture in Australia. Then came the bid that made it global. In 2006 Tata Steel agreed to buy Corus, the Anglo-Dutch producer formed from British Steel, at 455 pence a share. Brazil's CSN countered at 475. Tata raised to 500; CSN went to 515. On 31 January 2007 an auction settled it: Tata Steel's final bid of 608 pence valued Corus at 6.7 billion pounds, about 12 billion dollars. Corus then produced roughly four times as much steel as its buyer. The acquisition completed on 2 April 2007 (%s)." % A_100),
  p("It was the largest outward acquisition an Indian company had made, and it defined the next decade: Europe's costs and cycles inside an Indian balance sheet. The story of the years that followed, restructuring the UK and steadying the Netherlands, runs into the present tense (%s)." % A_100),
  p("What matters for this story is the shape of the bet: the company that India funded in three weeks was now buying the industrial core of the country that had once dismissed it (%s)." % A_100),
 ]},
 {"heading": "6. The furnace that outgrew the town", "blocks": [
  p("The numbers of the latest year belong to a different scale. In FY26 Tata Steel India produced a best-ever 23.48 million tonnes of crude steel, up 8%%, as the Kalinganagar plant in Odisha ramped up. Kalinganagar's second phase is now commissioned: the site's capacity went from 3 to 8 million tonnes, taking India capacity to 26.1 million tonnes, behind what the company calls India's largest blast furnace. The stated destination is 40 million tonnes. Consolidated revenue grew 6%% to Rs 2,32,140 crore, EBITDA rose 35%% to Rs 34,848 crore, profit after tax rose 243%% to Rs 10,886 crore, and net debt came down to Rs 80,144 crore (%s; %s)." % (A_FY26, A_AGM)),
  p("Abroad, the group has broken ground on a 1.25-billion-pound electric-arc furnace at Port Talbot, the UK's largest low-carbon steelmaking transition, while the Netherlands business is being renegotiated against environmental rules the company says its legacy assets cannot meet on the required clock. Group capacity stands at 35 million tonnes a year (%s; %s)." % (A_FY26, A_AGM)),
  p("Today the question returns to the top of the pyramid. The Tata Sons board meets this morning with a listing of the holding company on the proposed agenda, a Reserve Bank deadline the company cited in court, and a family of trusts divided over the route. Tata Steel has lived on the other side of that question since 1907: it asked the Indian public for money before it had a furnace, got it in three weeks, and has answered to shareholders every quarter since. Whatever the board decides, the oldest company in the room is the one that has already run the experiment (%s)." % A_AGM),
 ]},
]

lr = {
 "title": "The city that steel built",
 "fact": "A Slow Burn long read, Monday 30 November 2026. Tata Steel was registered on 26 August 1907 after Indian investors subscribed its seed capital of Rs 2,31,75,000 within three weeks. It produced its first steel ingot at Sakchi in February 1912, gave India its first eight-hour working day and first profit-sharing bonus, bought Corus for 6.7 billion pounds in 2007, and made a record 23.48 million tonnes of steel in India in FY26. Today the board of Tata Sons, the company it founded the fortune for, meets with a listing on the proposed agenda.",
 "thumb": "photos/lr56-hero.jpg",
 "hero": {"img": "photos/lr56-hero.jpg", "alt": "Abstract plate: a blast furnace silhouette against a pale early sky, a small town's rooftops below it, one lit window", "caption": "Abstract plate for the long read - the furnace, and the town."},
 "groups": groups,
}

p_ = 'editions-src/longreads.json'
l = json.load(open(p_))
assert '56' not in l
l['56'] = lr
json.dump(l, open(p_, 'w'), ensure_ascii=False, indent=1)
print('LR56 written,', sum(len(g['blocks']) for g in groups), 'paras')
