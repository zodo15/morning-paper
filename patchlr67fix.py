import io
p='build_lr67.py'; s=io.open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1, (s.count(old), old[:60])
    s=s.replace(old,new)

rep('CHM = "https://www.computerhistory.org/collections/catalog/102738759/"',
    'CHM = "https://www.computerhistory.org/collections/catalog/102738759/"\nMKT = "https://www.marketplace.org/story/2019/02/11/star-wars-graphic-design-origin-photoshop"')

# 1. the Linotronic 100
rep('the first PostScript typesetter, the Linotype 100', 'the first PostScript typesetter, the Linotronic 100')

# 2. chapter 7 dates and the hardware claim
rep('In 1989 Adobe made a bet that looked absurd. Apple computers had 512 kilobytes of memory, the largest hard drive on the market was 20 megabytes, there were two primitive digital cameras and almost no scanners, so there was almost no source of digital photographs.',
    'In 1988 Adobe made a bet that looked absurd. Apple computers had 512 kilobytes of memory, there were two primitive digital cameras and almost no scanners, so there was almost no source of digital photographs.')
rep("Adobe bought Photoshop outright from the Knoll brothers in 2005 (the founders' account).",
    "Adobe bought the rights outright from the Knoll brothers in 1995 for $34.5 million (" + L(MKT, "Marketplace's account of the purchase") + "; the founders' own memoir dates the purchase to 2005, which the record does not support).")

# 3. chapter 10 title
rep('g("10. The ledger, and the third of a per cent"', 'g("10. The ledger, and the three per cent"')

io.open(p,'w',encoding='utf-8').write(s)
print('build_lr67.py patched')
