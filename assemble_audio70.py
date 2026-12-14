#!/usr/bin/env python3
"""Ed70: Kore mp3s from main -> audio/d70-*.mp3, concat full, durations."""
import os, subprocess, json
KEYS=[f'segment{i}' for i in range(1,9)]+['quick','lr-full']
SRC={k:f'/downloads/{k}.mp3' for k in KEYS}
import time
for k,v in SRC.items():
    assert os.path.exists(v), v
    age = time.time() - os.path.getmtime(v)
    assert age < 6*3600, ('stale input, likely yesterday\'s file: %s %.0f hours old' % (v, age/3600))
OUT='/downloads/morning-paper/audio'; os.makedirs(OUT,exist_ok=True); os.makedirs('/downloads/ed70units',exist_ok=True)
sh=lambda *a: subprocess.run(a,check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True,check=True).stdout.strip())
def norm(src,dst):
    sh('ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','64k',dst); return dst
D={}; segs=[]
for k in [f'segment{i}' for i in range(1,9)]:
    dst=f'{OUT}/d70-{k}.mp3'; norm(SRC[k],dst); segs.append(dst); D[k]=round(dur(dst),3)
args=['ffmpeg','-v','error','-y']
for f in segs: args += ['-i', f]
args += ['-filter_complex', ''.join('[%d:a]'%i for i in range(len(segs))) + 'concat=n=%d:v=0:a=1[out]'%len(segs), '-map', '[out]', '-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','64k', f'{OUT}/d70-full.mp3']
sh(*args)
D['full']=round(dur(f'{OUT}/d70-full.mp3'),3)
norm(SRC['quick'],f'{OUT}/d70-quick.mp3'); D['quick']=round(dur(f'{OUT}/d70-quick.mp3'),3)
norm(SRC['lr-full'],f'{OUT}/lr70-full.mp3'); D['lrfull']=round(dur(f'{OUT}/lr70-full.mp3'),3)
assert abs(D['full']-sum(D[f'segment{i}'] for i in range(1,9)))<0.5
json.dump(D,open('/downloads/ed70units/durations.json','w'),indent=1); print(json.dumps(D))
