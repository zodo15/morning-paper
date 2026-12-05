import json,subprocess,re
R='/downloads/morning-paper/editions-src/'
FACT="Edition 61. Saturday 5 December 2026. This edition runs %s words. The Reserve Bank raised its repo rate 50 basis points to 6.00%% in a five-to-one vote; the Sensex and Nifty ended a three-day fall; Nvidia said it cannot file its quarterly report on time and disclosed material weaknesses in its internal controls; a report on OpenAI's revenue knocked the S&P 500 down 1.47%%; and US payrolls fell by 6,000. The long read: Kotak Mahindra Bank - two names on a signboard, a bill-discounting start, a banking licence and the buyout of Goldman Sachs."
p=R+'day-61.json'
subprocess.run(['python3','/downloads/morning-paper/build_day61.py'],check=True)
d=json.load(open(p)); d['edition']['fact']=FACT%'0'; json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode())
d['edition']['fact']=FACT%format(n,','); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n2=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode()); assert n==n2,(n,n2)
subprocess.run(['python3','/downloads/morning-paper/build_lr61.py'],check=True)
L=json.load(open(R+'longreads.json'))
L['61']['fact']="A Slow Burn long read, Saturday 5 December 2026. Kotak Mahindra Bank rose 2.71% on Friday, the day the Reserve Bank raised rates by 50 basis points. It began in 1985 as a Rs 30 lakh bill-discounting firm with two names on the signboard, and on 1 January 2027 it hands the chief executive's role to Anup Kumar Saha."
json.dump(L,open(R+'longreads.json','w'),ensure_ascii=False,indent=2)
print('paper words',n)
