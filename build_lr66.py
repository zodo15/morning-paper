import json, re

R = '/downloads/morning-paper/editions-src/'
A = 'target="_blank" rel="noopener"'
def L(href, label): return '<a href="%s" %s>%s</a>' % (href, A, label)
def p(html): return {"t": "p", "html": html}
def fig(img, alt, caption): return {"t": "figure", "img": img, "alt": alt, "caption": caption}
def g(heading, blocks): return {"heading": heading, "blocks": blocks}

CNBC = "https://www.cnbctv18.com/business/companies/from-a-delhi-barsati-to-hcl-how-six-young-men-bet-on-the-microprocessor-in-1976-19967141.htm"
REDIFF = "https://www.rediff.com/business/special/bspec1/20070609.htm"
DQ = "https://www.dqindia.com/the-making-of-a-giant/"
ETHIST = "https://economictimes.indiatimes.com/hcl-technologies-ltd/infocompanyhistory/companyid-4291.cms"
FY26 = "https://www.hcltech.com/sites/default/files/documents/investor-reports/hcltech-q4-fy26-investor-release.pdf"
Q2FY27 = "https://www.hcltech.com/sites/default/files/documents/investor-reports/hcltech-Q2-fy27-Investor-release.pdf"
AXON = "https://www.livemint.com/Companies/CkXYm8CnfTVl7lPXGCtF6O/HCL-completes-acquisition-of-UK8217s-Axon.html"
FORBES = "https://www.forbesindia.com/article/special/shiv-nadar-steps-back-at-hcl-tech-daughter-roshni-named-chairperson/60887/1"
MCGUIDE = "https://www.moneycontrol.com/news/business/information-technology/hcltech-increases-fy27-revenue-growth-guidance-to-2-5-4-retains-operating-margin-estimates-14050297.html"
Q2FY26 = "https://www.hcltech.com/press-releases/hcltech-delivers-robust-performance-q2fy26-revenue-growth-46"
BHAV = "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_20261209_F_0000.CSV"

lr = {
 "title": "The company that sold the box",
 "fact": "A Slow Burn long read, Thursday 10 December 2026. Six engineers left a Delhi calculator division in 1976 and built computers in a country that would not let them import the technology. Fifty years later the company they founded reported revenue of Rs 130,144 crore, employs 230,339 people, and sells AI work to the same kind of enterprises it once sold machines to. HCL Technologies closed at 1,603.00 on Wednesday, up 3.41 per cent, the best of the nine names this paper tracks.",
 "thumb": "photos/lr66-hero.jpg",
 "hero": {"img": "photos/lr66-hero.jpg",
          "alt": "Abstract plate: a small rooftop room at dawn with a workbench, a calculator, a bare circuit board and a soldering iron, city rooftops beyond the parapet",
          "caption": "The barsati in Delhi's Golf Links where the company began."},
 "groups": [
  g("1. The canteen at DCM", [
   p("The company began as a complaint. In 1976 a group of six young engineers in the calculator division of Delhi Cloth Mills were talking over lunch in the office canteen about work they wanted to do and were not doing. They had jobs that paid well and they were unhappy in them. They decided to quit and start something of their own. The man pushing hardest was Shiv Nadar, then thirty, an engineer from Tamil Nadu who had joined DCM as a management trainee (%s)." % L(REDIFF, "Rediff's account of the founding")),
   p("They had the technical grounding, from calculators, and no money. Nadar floated a company called Microcomp, which sold teledigital calculators, and the calculator trade threw off enough cash to pay for the attempt they actually wanted to make. They put together Rs 1.87 lakh to start it (%s; %s)." % (L(CNBC, "CNBC-TV18's account"), L(DQ, "Dataquest's history"))),
   p("There was a wall in the way and it was made of paper. Building a computer in India then required a manufacturing licence, and the six did not have one. The Uttar Pradesh government was willing to back the venture. With that support the founders assembled Rs 20 lakh, and Hindustan Computers Limited was born in August 1976. Two more colleagues joined, taking the founding group to eight (%s; %s)." % (L(REDIFF, "Rediff's account"), L(DQ, "Dataquest's history, quoting Ajai Chowdhry"))),
  ]),
  g("2. Selling a machine that did not exist", [
   p("The first product was the Micro 2200, built on a 4-bit microprocessor from Rockwell and aimed at engineering research customers. Importing technology was not allowed; components and sub-assemblies could be brought in, expensively, which pushed the young company into designing its own boards. There were no products to show, so the sales teams carried a bread-board model and a brochure and asked customers to order a machine that did not exist yet (%s)." % L(DQ, "Dataquest's history")),
   p("It worked more often than it should have. The first orders came from IIT Kharagpur and IIT Madras. The commercial orders took longer. At Premier Mills in Coimbatore the company pitched second, after DCM, a far larger and better known competitor, and won the order (%s)." % L(CNBC, "CNBC-TV18's account")),
   fig("photos/lr66-int1.jpg",
       "Abstract plate: a workbench in a dim workshop with a bare circuit board, a soldering iron and a bread-board model of a machine, papers beside it",
       "A bread-board model was often the only machine a customer could see."),
   p("The habit that came out of those years was described by Ajai Chowdhry as selling computerisation rather than computers. When HCL went abroad for the first time it took the whole package, hardware and software and solution and service, and presented that (%s)." % L(REDIFF, "Rediff's account, quoting Chowdhry")),
  ]),
  g("3. The licence Raj's gift", [
   p("The young company's largest piece of luck was a decision taken against foreign companies. In 1977 the Janata government under industry minister George Fernandes told IBM and Coca-Cola to Indianise or leave, and both left. IBM's departure opened a hole in the market for business machines, and HCL stepped into it. Gita Piramal's reading is that Nadar spotted the vacuum and customers began to trickle in (%s)." % L(REDIFF, "Rediff's account, quoting Gita Piramal")),
   p("HCL was shipping its own microcomputers at around the same time as Apple was shipping its first, and it took two more years to bring out a 16-bit machine. By 1983 it had developed a relational database system, a networking operating system and a client-server architecture in-house, at close to the same time as its global peers (%s)." % L(REDIFF, "Rediff's account")),
   p("The first move abroad came in 1979, when the company set up a venture in Singapore called Far East Computers. HCL was three years old and worth about Rs 3 crore. Nadar set a target for the first year there and the venture sold Rs 10 lakh (%s)." % L(REDIFF, "Rediff's account")),
  ]),
  g("4. Education and the personal computer", [
   p("In 1981 the company went into a business that had nothing to do with making machines: computer education. NIIT was set up to teach programming and systems work at a time when demand for trained people was running ahead of supply. Nadar's account is that they formed an advisory panel of people from the IITs and the Indian Institute of Science to help design it, and that the panel was shaken when the company began advertising education commercially in Bombay (%s)." % L(REDIFF, "Rediff's account")),
   p("The 1984 computer policy opened the market and permitted imports of technology. HCL took the opening. The founders flew around the world to bring back personal computers they could take apart, study and rebuild for Indian conditions, and the first one was ready in three weeks. They called it the Busybee (%s)." % L(REDIFF, "Rediff's account")),
   p("The same policy said that bank computers had to run UNIX, so the company bought the UNIX source code and built a UNIX machine for the banks, as Chowdhry puts it, out of nothing. Within two years HCL was one of the largest information technology companies in India, recruiting on campuses and offering about Rs 2,000 a month to start, which outbid some of the best known firms of the time (%s)." % L(REDIFF, "Rediff's account, quoting Chowdhry")),
  ]),
  g("5. The American mistake", [
   p("The expansion outran the company. In 1989, on the basis of a report by McKinsey and Company, HCL entered the American computer hardware market as HCL America, and the venture failed. The machines did not get the environmental clearances the market required. Piramal calls it probably Nadar's biggest mistake, and adds the part that matters: he saw he was making it, saw Infosys and Wipro doing well in software, and changed gear rather than defend the decision (%s)." % L(REDIFF, "Rediff's account, quoting Gita Piramal")),
   p("The recovery was a partnership. In 1991, with foreign exchange scarce and no funds to compete in hardware, HCL formed a joint venture with Hewlett-Packard. Three years later it added distribution of Nokia phones and Ericsson switches. The logic was Chowdhry's: without the capital to fight in hardware globally, the company would have to globalise in something else (%s)." % L(REDIFF, "Rediff's account")),
   fig("photos/lr66-int2.jpg",
       "Abstract plate: a wide office floor at night, rows of desks with monitors, a glass wall, one lamp left on",
       "The software business was built on the same floors that once assembled machines."),
  ]),
  g("6. The software company", [
   p("The vehicle for the pivot was incorporated quietly. HCL Overseas Limited was registered on 12 November 1991, renamed HCL Consulting Limited in July 1994, and became HCL Technologies Limited on 6 October 1999, a name change the company said better reflected its line of business. The public issue followed in November 1999: 1,42,00,000 equity shares of Rs 4 each, in a book-built portion and a fixed-price portion (%s)." % L(ETHIST, "The Economic Times' company history")),
   p("The 1990s were a sequence of partnerships and exits. A joint venture with Perot Systems gave access to that company's clients, and HCL sold its stake in 2003 for $105.3 million. In 2001 came a business process outsourcing operation in Ireland with British Telecom as partner; 2005 brought a software agreement with Boeing for the 787 programme, a venture with NEC of Japan, and contact centre joint ventures with Deutsche Bank and British Telecom. In 1998 Arjun Malhotra, one of the six from the DCM canteen, left to start his own company in California (%s; %s)." % (L(ETHIST, "The Economic Times' company history"), L(REDIFF, "Rediff's account"))),
   p("Vineet Nayar, who had joined in the 1990s, became chief executive in October 2007, with Shiv Nadar moving to chairman and chief strategy officer (%s)." % L(ETHIST, "The Economic Times' company history")),
  ]),
  g("7. The acquisition that changed its size", [
   p("In December 2008 HCL completed the purchase of Axon Group, a British consulting business built around SAP software, for 441.1 million pounds. At the time it was the largest technology acquisition by an Indian company. Infosys had offered 407.1 million pounds in cash and was outbid. HCL described the combination of Axon with its own SAP practice as a way to bring a full suite of services to market on a global delivery model (%s)." % L(AXON, "Livemint's report of the completion")),
   p("The deal changed what the company was. A business that had grown by winning infrastructure and application contracts now owned a consulting practice with its own clients, its own margins and its own culture, in Europe, and the acquisition closed into the financial crisis, so the integration was done through it."),
   p("The years after were spent widening the base rather than repeating the size of the bet: engineering services, infrastructure management, business process work, and a software products business the company now reports separately as HCLSoftware."),
  ]),
  g("8. The handover", [
   p("In July 2020 the board elevated Roshni Nadar Malhotra, then thirty-eight, to chairperson, and Shiv Nadar stepped back to the role of chief strategy officer. She was the first woman to head a listed Indian information technology company. The quarter she took over in was the first of the pandemic, when profit rose 31.7 per cent from a year earlier to Rs 2,925 crore on revenue of Rs 17,841 crore (%s)." % L(FORBES, "Forbes India's report")),
   p("The family's money had been going out through a different door for a long time. Nadar set up the Shiv Nadar Foundation in 1994; by 2019 he had put more than $800 million of his personal wealth into it, and its six institutions had reached over 30,000 students directly (%s)." % L(FORBES, "Forbes India's report")),
  ]),
  g("9. The ledger today", [
   p("The numbers for the year to March 2026, from the company's own investor release: revenue of Rs 130,144 crore, up 11.2 per cent in rupees and 3.9 per cent in constant currency; dollar revenue of $14,664 million, up 6.0 per cent; operating profit of Rs 22,397 crore, 17.2 per cent of revenue; net income of Rs 17,361 crore, 13.3 per cent of revenue and 0.2 per cent lower than the year before; earnings of Rs 64.01 a share; and a full-year dividend of Rs 60 a share, 97.6 per cent of earnings and the 93rd consecutive quarter of payout. Return on invested capital was 40.3 per cent, and annualised Advanced AI revenue reached $620 million in the March quarter (%s)." % L(FY26, "HCLTech's Q4 and annual FY2026 investor release")),
   p("The most recent quarter, to 30 September 2026: revenue of Rs 35,620 crore, up 3.0 per cent on the June quarter and 11.5 per cent on the year; net income of Rs 5,132 crore, the highest for any quarter, up 11.0 per cent on the quarter and 21.2 per cent on the year; an operating margin of 18.2 per cent, 131 basis points wider than in the June quarter; new bookings of $3,258 million, up 27 per cent on the year; Advanced AI revenue of $219 million, up 28.4 per cent on the quarter and 78.0 per cent on the year in constant currency; and a dividend of Rs 12 a share (%s)." % L(Q2FY27, "HCLTech's Q2 FY27 investor release")),
   p("The company employed 230,339 people at the end of September, with attrition of 12.8 per cent over the trailing twelve months, women making up 30.0 per cent of the workforce, and a trailing return on invested capital of 41.2 per cent. For the year to March 2027 it guides to revenue growth of 2.5 to 4 per cent in constant currency and an operating margin of 17.5 to 18.5 per cent (%s; %s)." % (L(Q2FY27, "HCLTech's Q2 FY27 investor release"), L(MCGUIDE, "Moneycontrol's report of the guidance"))),
  ]),
  g("10. What fifty years built", [
   p("The company that turned fifty this year is not the company the six engineers set out to build. They wanted to make computers in a country that would not let them import the technology to do it, and for about twenty years they did exactly that: writing their own systems software when nothing suitable could be bought, selling machines to institutes and mills and banks, opening in Singapore before the company was four years old."),
   p("What survived the failure in America was not the product but the method. Find the gap, sell the whole package, change the business when the ground moves. The hardware went. The distribution agreements went. The consulting practice bought in 2008 is now one part of a company that earns most of its money maintaining and modernising other companies' systems, and that booked $219 million of Advanced AI revenue in the September quarter alone (%s; %s)." % (L(FY26, "HCLTech's FY2026 investor release"), L(Q2FY27, "HCLTech's Q2 FY27 investor release"))),
   p("On Wednesday the shares closed at 1,603.00, up 3.41 per cent, the best of the nine names this paper tracks, on a day when the Nifty IT index rose 1.41 per cent to 35,143.75 (%s). Fifty years after a rooftop room in Golf Links, the company sells the thing it once refused to be: other people's software, run to their specifications, with its own people doing the running." % L(BHAV, "BSE's official bhavcopy")),
  ]),
 ],
 "audio": {}
}

data = json.load(open(R + 'longreads.json'))
data['66'] = lr
json.dump(data, open(R + 'longreads.json', 'w'), indent=1, ensure_ascii=False)
words = 0
for grp in lr['groups']:
    for b in grp['blocks']:
        if b['t'] == 'p':
            words += len(re.sub('<[^>]+>', ' ', b['html']).split())
print('LR words:', words, 'groups:', len(lr['groups']))
