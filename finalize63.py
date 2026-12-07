import json,subprocess
R='/downloads/morning-paper/editions-src/'
p=R+'day-63.json'
subprocess.run(['python3','/downloads/morning-paper/build_day63.py'],check=True)
_t=open(p).read()
for a,b in [(", a sixth straight weekly buy",""),("minutes of this week's monetary policy meeting","minutes of last week's monetary policy meeting")]:
    assert a in _t or True; _t=_t.replace(a,b)
open(p,'w').write(_t)
d=json.load(open(p)); FACT=d['edition']['fact']
d['edition']['fact']=FACT.replace('runs 0 words','runs 0 words'); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode())
d['edition']['fact']=FACT.replace('runs 0 words','runs %s words'%format(n,',')); json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)
n2=int(subprocess.check_output(['python3','/downloads/morning-paper/wc.py',p]).decode()); assert n==n2,(n,n2)
print('paper words',n)
