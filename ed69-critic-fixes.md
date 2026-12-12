# Ed69 critic fixes - remaining work (pass 1 committed in dfe10d2)

Pass 1 already applied to paper69-draft.md and lr69-draft.md:
1 oil week: "largest one-week decline since the week ending 6 November 2026"
2 Nscale: "two days after" (pause Wed 9 Dec), both occurrences
3 corporate actions: Mittal Life Style 10:1 reverse split, record date Tue 15 Dec; Prime Focus bonus becomes another once dated
4 census: count has begun in Ladakh and the snow-bound districts (1 Oct 2026 reference date)
5 Anthropic: dropped "six-year"
6 Premji retirement: retired as Executive Chairman 30 July 2019, stayed on the board as non-executive director and founder chairman
7 IBM/FERA: ownership rule (divest 60 per cent of equity), Premji's staffing wording kept as a quotation
8 listing arithmetic: "listed since 1946 ... since before Premji was born"
9 NYSE raise: 135m (CNBC-TV18) and approx 131m gross (Wipro FAQ), both printed

Still to do:
A. FED ADDITION, verified from the Fed's own statement:
   https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
   9 Dec 2026, FOMC raised the target range a quarter point to 4 to 4-1/4 per cent, 12-0 vote, released 2 p.m. EST.
   Add to the Markets section and to the oil explanation. Source it to the statement, not to FXStreet/Kitco/The Edge.
B. LR closing: the sentence promising the seed-capital accounts are "both printed rather than reconciled" describes something the text does not contain. Either print both figures or drop the sentence. The NYSE raise sentence now prints both, so the closing should speak about the raise, not the seed capital.
C. gen_lr69.py LINKS: chapters 8 and 9 are attached one block late. Ch8 currently points at the 2022 CNBC piece, ch9 at the 2019 endowment pieces; ch9 should carry Wipro's release, Reuters and the Q2 FY27 release.
D. gen_lr69.py closing text: Wipro's release appointing Rishad Premji is dated 6 June 2019, not 7 June.
E. Then: rerun gen69.py and gen_lr69.py, rebuild both Files (new operation ids), run scripts/preflight_file_check.py 69, republish both (generation 2), rebuild data/editions.js, push main, re-check the live site.
F. Confirm the gh-pages audio build landed and the ten mp3s serve (d69-full.mp3 measured 2047.84 s; audio wired in day-69.json, durations full 34:07.8, quick 4:17.3, lr 16:20.4).
G. Send main the corrections list, one per line.
