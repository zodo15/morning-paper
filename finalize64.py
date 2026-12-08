import json,subprocess
R='/downloads/morning-paper/editions-src/'
p=R+'day-64.json'
subprocess.run(['python3','/downloads/morning-paper/build_day64.py'],check=True)
d=json.load(open(p)); FACT=d['edition']['fact']
n=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode())
d['edition']['fact']=FACT.replace('runs 0 words','runs %s words'%format(n,',')); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n2=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode()); assert n==n2,(n,n2)
print('paper words',n)
