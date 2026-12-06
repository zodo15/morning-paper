import json,subprocess,re
R='/downloads/morning-paper/editions-src/'
FACT="Edition 62. Sunday 6 December 2026. This edition runs %s words. Parliament passed the delimitation and women's-quota package, with Manipur's assembly sitting Monday morning to ratify it, among the first of the fourteen states required; the transcript of Jensen Huang's closed-door testimony records 138 'I do not recall' answers; an Indian tanker was struck by an unidentified projectile off Fujairah with all 33 crew safe; and OpenAI and Anthropic said their unreleased models found weaknesses in some of the cryptography that protects the internet. The long read: HDFC - the company that went home."
p=R+'day-62.json'
subprocess.run(['python3','/downloads/morning-paper/build_day62.py'],check=True)
d=json.load(open(p)); d['edition']['fact']=FACT%'0'; json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode())
d['edition']['fact']=FACT%format(n,','); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n2=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode()); assert n==n2,(n,n2)
subprocess.run(['python3','/downloads/morning-paper/build_lr62.py'],check=True)
L=json.load(open(R+'longreads.json'))
L['62']['fact']="A Slow Burn long read, Sunday 6 December 2026. HDFC was founded in 1977 by a sixty-six-year-old retired chairman with no government money, lent on income rather than capital, seeded a bank, an insurer, a rating agency and a credit bureau, and on 1 July 2023 dissolved itself into its own bank in a $40 billion merger - the largest in India's corporate history."
json.dump(L,open(R+'longreads.json','w'),ensure_ascii=False,indent=2)
print('paper words',n)
