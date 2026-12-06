#!/usr/bin/env python3
import json
R='/downloads/morning-paper/editions-src/'
def L(u,t): return '<a href="%s" target="_blank" rel="noopener">%s</a>'%(u,t)
def p(h): return {'t':'p','html':h.replace('%%','%')}
STORY=L('https://homeloans.hdfc.bank.in/about-us/our-story',"HDFC Bank's own account")
FOUND=L('https://www.htparekhfoundation.com/about-htparekh',"the H.T. Parekh Foundation's record")
ML=L('https://www.moneylife.in/article/remembering-ht-parekh-the-man-who-brought-home-loans-to-india/14560.html',"Moneylife's birth-centenary remembrance")
BL=L('https://www.thehindubusinessline.com/money-and-banking/the-time-is-right-for-hdfc-to-find-a-new-home-deepak-parekh/article65289966.ece',"BusinessLine's timeline")
BS=L('https://www.business-standard.com/article/companies/40-years-ago-and-now-deepak-parekh-the-man-with-a-penchant-for-doing-things-right-115031800023_1.html',"Business Standard's 2015 profile of Deepak Parekh")
REUT=L('https://www.reuters.com/world/india/indias-hdfc-sets-july-13-record-date-merger-with-hdfc-bank-2023-06-30/',"Reuters' report")
CNBC=L('https://www.cnbc.com/2023/07/03/indias-hdfc-bank-completes-40-billion-merger-with-mortgage-lender-hdfc.html',"CNBC's report")
HIND=L('https://www.thehindu.com/business/Industry/hdfc-bank-completes-merger-formalities-rebrands-hdfc-ltd-offices-branches/article67030718.ece',"The Hindu's report")
G=[]
G.append({'heading':'1. The proposal, 1951','blocks':[
p("Hasmukh Thakoredas Parekh was born on 10 March 1911 in Rander, Surat, into a banking family, and took a BSc in Banking and Finance at the London School of Economics. Back in Bombay he joined the broking firm Harkisandass Lukhmidass in 1936 and lectured at St Xavier's College; in 1956 he moved to ICICI as deputy general manager, and by 1972 he was its chairman (%s; %s)."%(STORY,FOUND)),
p("The idea that became HDFC was first written down on 16 February 1951, when Parekh drafted a proposal for a housing finance company, on the lines of Britain's building societies, for Harkisandass Lukhmidass. It fell through. He tried again more than two decades later: on 25 July 1973, as ICICI's chairman, he proposed a housing-finance subsidiary to the Bank of Baroda. That, too, did not happen (%s)."%ML),
]})
G.append({'heading':'2. Sixty-six, and no government money','blocks':[
p("The Housing Development Finance Corporation was registered on 17 October 1977. Parekh was sixty-six and newly retired from ICICI; it was India's first housing finance company, started without government financial assistance. The promoters were ICICI, the International Finance Corporation in Washington, and the Aga Khan (%s; %s; %s)."%(STORY,BL,FOUND)),
p("The lending idea inverted the norm. Where lenders of the day geared loans to capital, HDFC geared them to income - what a borrower earned, not what they already owned. 'You can trust a middle-class person to repay,' Deepak Parekh said in a 2010 interview, recalling the founding bet; he also recalled that both HDFC and Reliance were dismissed as 'bubbles'. The Foundation's record keeps the founder's own footing in the story: H.T. Parekh lived in a rented flat all his life and never owned a home (%s; %s)."%(ML,FOUND)),
{'t':'figure','img':'photos/lr62-int1.jpg','alt':'Abstract plate: a young clerk at a small office counter handing a single paper cheque across a wooden partition, a quiet queue of families behind him, 1970s Bombay in faded print tones','caption':'The first loans went across a counter like this one, to salaried families.'},
]})
G.append({'heading':'3. The pragmatics','blocks':[
p("For years the lending limit was Rs 70,000. Appraisal did the rest: HDFC would lend 70%% of the appraised value of a property, capped at the agreement value, which left a 30-40%% gap the borrower funded in cash - a workaround for a market where part of the price moved in unaccounted money. The choice of a lowercase logotype, Moneylife records, was deliberate (%s)."%ML),
p("Colleagues remember the temperament more than the techniques. I.G. Patel, the former Reserve Bank governor, spoke of Parekh's 'ability to turn dreams into reality'. Narayana Murthy's anecdote has him stopping at Ramon House - the headquarters he could not yet afford - to say a prayer that one day his own company would have such a building. HDFC's bank now occupies it (%s)."%ML),
]})
G.append({'heading':'4. The institution factory','blocks':[
p("HDFC kept seeding institutions around the core business: GRUH in 1986, and a hand in IL&FS, CRISIL, SBI Home Finance (as HPFC) and Can Fin Homes. In 1993 it became the first Indian company to receive the Reserve Bank's in-principle approval for a private bank; HDFC Bank was inaugurated in 1995 by the finance minister, Manmohan Singh. The first overseas office opened in Dubai in 1996; the first adjustable-rate home loans came in 1999; HDFC AMC, a joint venture, in 2000; HDFC Standard Life became the first private insurer registered with the IRDA in 2000; and HDFC co-founded CIBIL in 2001 with the State Bank of India, Dun & Bradstreet and TransUnion (%s; %s)."%(BL,STORY)),
p("The numbers that closed the arc: cumulative approvals crossed Rs 1 lakh crore in 2006; Credila, the education lender, in 2009; a 50.8%% stake in Apollo Munich in 2019. By December 2021 HDFC's assets under management stood at Rs 6,18,917 crore, against LIC Housing Finance's Rs 2,43,412 crore (%s)."%BL),
]})
G.append({'heading':'5. The nephew','blocks':[
p("In 1978 the founder's nephew joined. Deepak Parekh, born 18 October 1944, a Sydenham graduate of 1965, had worked at Ernst & Young in New York and then Chase Manhattan; he took a 50%% pay cut to become HDFC's deputy general manager. The company's first home loan, that year, went to a Mumbai borrower named D.B. Remedios. Deepak became chairman in 1993 (%s; %s; %s)."%(BS,BL,ML)),
p("The nephew became the system's repairman: he ran the UTI turnaround and the Satyam rescue, served on the Malhotra insurance-reforms and Narasimham banking-reforms committees, and was IDFC's founding chairman for fifteen years. Business Standard's 2015 profile records the yellow 'compliance' signboards he gifted colleagues, and the 2001 merger that folded Times Bank into HDFC Bank (%s)."%BS),
]})
G.append({'heading':'6. The way home','blocks':[
p("On 4 April 2022 Deepak Parekh announced the end of the standalone company. 'After 45 glorious years of providing home loans to over 9 million customers,' he said, 'the time is right for HDFC to find a new home... bigger, better and significantly more promising.' The new home was its own bank (%s)."%BL),
{'t':'figure','img':'photos/lr62-int2.jpg','alt':'Abstract plate: two glass office towers of different heights flowing into a single building, the taller tower\'s nameplate lifting off and settling onto the shorter one, Mumbai skyline at first light','caption':'2023: the parent dissolved into its own bank, and the nameplate moved.'},
p("The merger was priced at $40 billion, the largest in India's corporate history: 42 shares of HDFC Bank for every 25 of HDFC, with HDFC's shareholders taking 41%% of the combined lender, no identified promoter thereafter, Deepak's successor Sashidhar Jagdishan at its head, and Keki Mistry and Renu Karnad joining the board. The combined loan book ran to over Rs 22 trillion, behind only the State Bank of India, with home loans about a third of the portfolio, officials told Reuters; by Refinitiv's count the merged bank ranked among the world's ten largest by market value (%s)."%REUT),
p("The formalities ran through mid-2023: boards set the effective date for 1 July and the record date for 13 July. HDFC Investments and HDFC Holdings folded into HDFC Ltd, which then folded into HDFC Bank and was dissolved without winding up on the NCLT's filing with the Registrar of Companies. HDFC Life, HDFC AMC and HDFC Ergo became the bank's subsidiaries; from the early morning of 1 July, the Ramon House nameplate - the building the founder's protégé once prayed outside - was rebranded with the bank's name (%s; %s)."%(HIND,CNBC)),
p("The company that began as a rejected 1951 proposal ended, on paper, inside the institution it had created. What remains is the template: lend on income, trust the middle-class borrower, and build the institutions the market is missing (%s; %s)."%(ML,BL)),
]})
lr={'title':'The company that went home','fact':'__FACT__','thumb':'photos/lr62-hero.jpg','hero':{'img':'photos/lr62-hero.jpg','alt':'Abstract plate: a late-1970s Bombay office at dusk, a middle-aged man in shirtsleeves at a wooden desk with a paper scale model of a small house, ledgers and a rotary phone, monsoon light','caption':'Bombay, 1977: a first housing-finance company, founded at sixty-six.'},'groups':G,'audio':{}}
lp=R+'longreads.json'
J=json.load(open(lp)); J['62']=lr
json.dump(J,open(lp,'w'),ensure_ascii=False,indent=2)
print('ok')
