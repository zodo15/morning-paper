import json,subprocess,re
R='/downloads/morning-paper/editions-src/'
p=R+'day-65.json'
# build_day65.py NOT re-run: critic fixes were applied directly to the JSON.
d=json.load(open(p)); FACT=d['edition']['fact']
n=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode())
d['edition']['fact']=re.sub(r'runs [0-9,]+ words','runs %s words'%format(n,','),FACT); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n2=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode()); assert n==n2,(n,n2)
print('paper words',n)
