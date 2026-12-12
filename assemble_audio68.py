#!/usr/bin/env python3
"""Ed68: Kore mp3s from main -> audio/d68-*.mp3, concat full, durations."""
import os, subprocess, json
KEYS=[f'segment{i}' for i in range(1,9)]+['quick','lr-full']
SRC={k:f'/downloads/{k}.mp3' for k in KEYS}
for k,v in SRC.items():
    assert os.path.exists(v), v
OUT='/downloads/morning-paper/audio'; os.makedirs(OUT,exist_ok=True); os.makedirs('/downloads/ed68units',exist_ok=True)
sh=lambda *a: subprocess.run(a,check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True,check=True).stdout.strip())
def norm(src,dst):
    sh('ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','64k',dst); return dst
D={}; segs=[]
for k in [f'segment{i}' for i in range(1,9)]:
    dst=f'{OUT}/d68-{k}.mp3'; norm(SRC[k],dst); segs.append(dst); D[k]=round(dur(dst),3)
lst='/tmp/d66full.lst'; open(lst,'w').write(''.join(f"file '{f}'\n" for f in segs))
sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'{OUT}/d68-full.mp3')
D['full']=round(dur(f'{OUT}/d68-full.mp3'),3)
norm(SRC['quick'],f'{OUT}/d68-quick.mp3'); D['quick']=round(dur(f'{OUT}/d68-quick.mp3'),3)
norm(SRC['lr-full'],f'{OUT}/lr68-full.mp3'); D['lrfull']=round(dur(f'{OUT}/lr68-full.mp3'),3)
assert abs(D['full']-sum(D[f'segment{i}'] for i in range(1,9)))<0.5
json.dump(D,open('/downloads/ed68units/durations.json','w'),indent=1); print(json.dumps(D))
