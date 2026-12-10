import json

A = 'target="_blank" rel="noopener"'
def L(h, t): return '<a href="' + h + '" ' + A + '>' + t + '</a>'
def p(html): return {"t": "p", "html": html}
def fig(img, alt, cap): return {"t": "figure", "img": img, "alt": alt, "caption": cap}
def g(heading, blocks): return {"heading": heading, "blocks": blocks}

WARNOCK = "https://qwern.net/doc/design/typography/2019-warnock.pdf"
IEEE88 = "https://spectrum.ieee.org/adobe-postscript"
ADOBE_PDF = "https://www.adobe.com/cc-shared/assets/investor-relations/pdfs/90216202/ay5t34tarergf.pdf"
CAMELOT = "https://pdfa.org/resource/the-camelot-project/"
MACRO = "http://www.theregister.com/2005/12/05/adobe_completes_macromedia_acquisition/"
ARS = "https://arstechnica.com/information-technology/2013/05/adobes-creative-suite-is-dead-long-live-the-creative-cloud/"
SC_US = "https://www.sharecast.com/news/market-report-us-close/us-close-stocks-tumble-amid-fears-surrounding-ai-buildout-sticky-inflation--24442308.html"
CHM = "https://www.computerhistory.org/collections/catalog/102738759/"
MKT = "https://www.marketplace.org/story/2019/02/11/star-wars-graphic-design-origin-photoshop"

LR = {
 "title": "The creek behind the houses",
 "fact": "A Slow Burn long read, Friday 11 December 2026. Two Xerox researchers left in November 1982 because management would not publish the printing protocol they had built until a printer existed to run it, which they were told would take seven years. They turned down five million dollars from Steve Jobs, took a million from Apple for a fifth of the company, and put a tax form on the LaserWriter. Forty-four years later Adobe reported revenue of 26.64 billion dollars for the year and told the market its recurring base would grow about 3 per cent.",
 "thumb": "photos/lr67-hero.jpg",
 "hero": {"img": "photos/lr67-hero.jpg", "alt": "Abstract plate: a creek running behind two suburban houses at dawn, a workbench visible through a lit window", "caption": "Adobe Systems was named for the creek in Los Altos that ran behind the founders' homes."},
 "groups": []
}

LR["groups"].append(g("1. The straw", [
 p("The decision that created Adobe was a refusal, and it came from a committee that did not think it was making one. By 1982 John Warnock and Charles Geschke had spent four years together at Xerox's Palo Alto Research Center, and with Bob Sproull, Butler Lampson, Brian Reid and Jerry Mendelson they had written a printing protocol for the company's office computers, eventually called Interpress. Geschke had been pulled into the work by a phone call from the team building the Xerox Star, whose leader told him: we need to print, and we do not know how to do that. His lab went into what he called crash mode (" + L(WARNOCK, "Warnock and Geschke's account in IEEE Annals of the History of Computing") + ")."),
 p("Interpress worked. Selling it inside Xerox took two years and, by the founders' account, succeeded. Then management told them they could not publish the protocol until Xerox shipped a printer that supported it, which was expected to take seven years. The two men had become friends and partners over those four years, and they wanted their work used. In Warnock's recollection it was the straw that broke the camel's back. He flew to Salt Lake City to see David Evans, his old doctoral adviser, and said what he wanted to do. Evans introduced him to Bill Hambrecht (" + L(WARNOCK, "the founders' account") + "; " + L(CHM, "Warnock's oral history with the Computer History Museum") + ")."),
]))

LR["groups"].append(g("2. Two and a half million dollars and a creek", [
 p("Hambrecht's question was the useful one. Warnock recalled that he said: if you can put out of business all of the financial printers, I will invest anything into you as a revenge investment. Then he asked how much they needed and where they would start. In the autumn of 1982 Hambrecht &amp; Quist agreed to put up $2.5 million over two years, the second half released only if the first year's milestones were met (" + L(WARNOCK, "the founders' account") + ")."),
 p("There was one piece of housekeeping before the money. The design software Warnock had reimplemented at PARC had begun as Evans &amp; Sutherland's, so he licensed it back from Evans and paid for it in stock. They resigned from Xerox in November 1982 and started the company on 2 December 1982, naming it for the creek in Los Altos that ran behind their homes. The business plan described high-end document production: workstations and laser printers producing high-quality printed pages through a framework they were already calling PostScript (" + L(WARNOCK, "the founders' account") + ")."),
 fig("photos/lr67-int1.jpg", "Abstract plate: a suburban street at dusk with a creek running behind the houses and a lit garage window", "The name was the least ambitious thing about the plan."),
]))

LR["groups"].append(g("3. Print anything", [
 p("Warnock's spur was a machine's refusal. In his earliest attempts at controlling laser printers he kept getting the same message back: page too complex. He vowed that any system he designed would have a print-anything architecture, and that vow became the design principle of PostScript (" + L(IEEE88, "IEEE Spectrum's 1988 account") + ")."),
 p("The technical difference was philosophical. Interpress and the protocols before it were declarative: a catalogue of capabilities, with parameters and input describing a page, the way HTML describes a page now. PostScript was a full programming language with variables, loops, conditionals, operators and routines, so a program could describe a page the way a programmer would, and the same program could drive any raster device regardless of its resolution or colour depth (" + L(WARNOCK, "the founders' account") + ")."),
 p("It nearly failed on arithmetic. The heart of the renderer was a process called the Reducer, which broke arbitrary shapes into non-overlapping trapezoids, and it originally used floating-point numbers for every endpoint and intersection. A test program of Warnock's, which they called the Death Star, showed that under some circumstances the Reducer could blow up. A colleague at PARC had already shown that floating-point coordinates could produce lines that braided around one another. Doug Brotz rebuilt the Reducer in exact integer arithmetic, and from that point on it was bug-free; Jerome Coonen of Apple helped make the new arithmetic fast (" + L(WARNOCK, "the founders' account") + ")."),
]))

LR["groups"].append(g("4. Jobs, twice", [
 p("The first visit that mattered was not to Adobe. In December 1979 Steve Jobs let Xerox invest in Apple before its initial public offering only on condition that he could see what was happening at PARC, and the visit turned Apple toward the graphical computer. The founders credit that turn as critical to Adobe's future, because it meant Apple would need to print what its screen could draw (" + L(WARNOCK, "the founders' account") + ")."),
 p("The second came in May 1983, when Jobs called. Bob Belville had told him the company was doing good stuff, and he came to see it. He had a problem of his own: the Macintosh, not yet released, had only a dot-matrix printer, and no serious business would accept one. He planned an Apple laser printer around Canon's new low-cost engine, and he had no printing protocol to drive it. After seeing what Adobe had, he offered $5 million for the company. They declined (" + L(WARNOCK, "the founders' account") + ")."),
 p("Their chairman, Q.T. Wiles, gave them the sentence that explained why. Warnock recalled him saying that a business plan is only useful for raising money, but when someone offers you money for something else, that is what your business will become. Instead of buying Adobe, Apple advanced $1.5 million against royalties and invested $1 million for 20 per cent of the company, and the two engineering teams built the board that became the Apple LaserWriter (" + L(WARNOCK, "the founders' account") + ")."),
]))

LR["groups"].append(g("5. The tax form", [
 p("The LaserWriter was announced at Apple's annual shareholder meeting on 23 January 1985, and for Jobs's demonstration Warnock hand-coded a PostScript file that printed an elaborate Internal Revenue Service tax form, largely indistinguishable from the printed original. It was the argument the product needed to make, made in the only way a room full of shareholders could see (" + L(WARNOCK, "the founders' account") + ")."),
 p("Printers followed. PostScript first appeared in the LaserWriter, and by 1988 twenty-three manufacturers of laser printers had adopted it, with more signing on (" + L(IEEE88, "IEEE Spectrum's account") + "). The announcement that mattered commercially was not only the printer: it was the combination of the LaserWriter, Linotype's new PostScript typesetter and Aldus's PageMaker, which together made desktop publishing a thing a business could buy."),
 fig("photos/lr67-int2.jpg", "Abstract plate: a laser printer on a desk at night with a single printed page emerging, a handwritten form beside it", "The demonstration was a tax form printed by a program."),
]))

LR["groups"].append(g("6. Type, and the two brothers in the back room", [
 p("Printing a page is not the same as printing a page well. To sell into professional publishing Adobe needed high-resolution typesetting and a library of typefaces people wanted, and the conventional wisdom at PARC had been that quality on a 300-dot-per-inch laser printer required hand-tuned bitmaps for every typeface at every point size. Adobe's answer was to describe the outline of each character mathematically and render it at any resolution, distorting the curves slightly to sit on the raster grid (" + L(WARNOCK, "the founders' account") + ")."),
 p("The library came from a hundred-year-old company. On the advice of the publishing consultant Jonathan Seybold, Adobe approached Allied Linotype, whose president Wolfgang Kummer licensed its Mergenthaler type library, including Times and Helvetica, and agreed to co-develop the first PostScript typesetter, the Linotronic 100. Adobe became the first company to obtain a full licence to that library. When the LaserWriter was announced in January 1985, a photograph was published of Kummer, Warnock and Geschke smiling at the partnership (" + L(WARNOCK, "the founders' account") + ")."),
 p("Adobe then went at the artists directly. It sold PostScript fonts through computer stores in 1985 and 1986, and in 1987 released Illustrator, the first advanced drawing program, written by Mike Schuster, built on the principle that a graphic artist needs precise control rather than expressive freedom. Warnock knew the problem from home: his wife Marva was a graphic artist, and at PARC she would hand him production problems and he would solve them on the lab's laser printers (" + L(WARNOCK, "the founders' account") + ")."),
]))

LR["groups"].append(g("7. The gamble on photographs", [
 p("In 1988 Adobe made a bet that looked absurd. Apple computers had 512 kilobytes of memory, there were two primitive digital cameras and almost no scanners, so there was almost no source of digital photographs. Two employees at Industrial Light and Magic, Tom and John Knoll, had written a photo-editing program for a 512-kilobyte Macintosh and called it Photoshop (" + L(WARNOCK, "the founders' account") + ")."),
 p("What impressed Adobe was not the feature list but the memory architecture: the program was built to adapt as machines grew more powerful, which meant the Knolls had thought into the future. Adobe licensed it, royalty-based, on terms never disclosed. Warnock told the board and the company: we are going to sell maybe 200 to 250 copies of this a year until the world changes, but if we put our faith in this, there will eventually be a large market for it. Adobe bought the rights outright from the Knoll brothers in 1995 for $34.5 million (" + L(MKT, "Marketplace's account of the purchase") + "; the founders' own memoir dates the purchase to 2005, which the record does not support)."),
]))

LR["groups"].append(g("8. A memo in August", [
 p("By 1990 people had begun sending PostScript files over networks as documents rather than as print jobs, and the founders saw two problems with it. A PostScript file might not contain the fonts and resources it needed, so the recipient's page could look different from the sender's. And a PostScript file is a program, which meant document exchange had become the exchange of executable code over networks (" + L(WARNOCK, "the founders' account") + ")."),
 p("Warnock's fix borrowed from a demonstration he had already built. In August 1990 he circulated a memo inside Adobe called The Camelot Project, proposing that every graphics operator write its parameters and its own name into an output file, along with all the font and context information. The result would contain no loops, no procedures and no computation, just resources and a linear stream of commands that reproduced the document exactly, with every page standing alone so that any page could be printed without executing the ones before it. That entity was the Portable Document Format (" + L(WARNOCK, "the founders' account") + "; " + L(CAMELOT, "the Camelot memo, published by the PDF Association") + ")."),
 p("Acrobat was announced in June 1993, and for several years the founders were surprised by how slowly it sold. It took the growth of the web to make a document that renders the same everywhere obviously necessary, and by their own account Acrobat may now be one of the most used programs in the world (" + L(WARNOCK, "the founders' account") + ")."),
]))

LR["groups"].append(g("9. Size, then subscription", [
 p("The company grew by buying adjacencies. In 2005 it completed an all-stock acquisition of Macromedia that valued the company at $3.4 billion, taking in Flash and Dreamweaver and, with them, a claim on the web that PDF alone did not give it (" + L(MACRO, "The Register's report of the completion") + ")."),
 p("The bigger break came on 6 May 2013, at its MAX conference, when Adobe said that boxed versions and perpetual licences would no longer be available for any of its software newer than Creative Suite 6, and that a Creative Cloud subscription would be the only way to keep upgrading. New subscribers paid $50 a month on an annual commitment, or $75 month to month, and a single application cost $20 a month (" + L(ARS, "Ars Technica's report of the announcement") + ")."),
 p("The decision was unpopular and it worked: it turned a business that sold upgrades every eighteen months into one that bills a base every month, which is the base the company now reports as annualised recurring revenue. What it also did was make Adobe's share price a bet on the growth of that base rather than on the size of any single release."),
]))

LR["groups"].append(g("10. The ledger, and the three per cent", [
 p("The year to 27 November 2026 closed with revenue of $26.64 billion, up 12 per cent, operating cash flow of $10.45 billion, GAAP earnings of $18.27 a share and annualised recurring revenue of $28.10 billion, up 9.5 per cent, with AI-first revenue more than tripling to over $450 million. The fourth quarter alone was $6.87 billion of revenue, up 11 per cent, with $2.42 billion of GAAP operating income and 8.2 million shares repurchased (" + L(ADOBE_PDF, "Adobe's results release") + ")."),
 p("Then the company said what it expects next. Revenue of $27.90 billion to $28.10 billion and non-GAAP earnings of $28.00 to $28.20 a share, on a 53-week year whose extra week is worth about $520 million, but ending annualised recurring revenue growing only about 3 per cent, creativity subscription revenue relatively flat, productivity high single digits and the customer-experience business low double digits (" + L(ADOBE_PDF, "Adobe's results release") + ")."),
 p("The shares fell on Thursday, in a market that fell anyway (" + L(SC_US, "Sharecast's US close") + "). The company that exists because a committee would not publish a protocol for seven years is now a subscription business whose growth has slowed to the pace of the base it already has, and the thing it sells, a page that looks the same on every machine, is the thing its co-founder described in a memo in August 1990."),
 p("The creek in Los Altos is still there. The name it gave a company is now on a document format that most of the world's offices open without thinking about who made it."),
]))

import re
LR["audio"] = {"full": "audio/lr67-full.mp3", "durations": {}, "times": {"full": "audio/lr67-full.times.json"}}

txt = []
for grp in LR["groups"]:
    for b in grp["blocks"]:
        for k in ("html", "caption"):
            if k in b:
                txt.append(re.sub(r"<[^>]+>", " ", b[k]))
words = len(" ".join(txt).split())
print("LR67 prose words:", words)

d = json.load(open("editions-src/longreads.json"))
d["67"] = LR
json.dump(d, open("editions-src/longreads.json", "w"), indent=1, ensure_ascii=False)
print("merged; groups:", len(LR["groups"]))
