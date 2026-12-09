#!/usr/bin/env python3
"""Ed65: re-rolled segment mp3s -> audio/d65-*.mp3, concat full, durations."""
import os, subprocess, json
SRC = {
 'segment1':'/downloads/segment1-c6a57344.mp3','segment2':'/downloads/r65out-segment2-1b3e1f2a.mp3',
 'segment3':'/downloads/segment3-08592c53.mp3','segment4':'/downloads/segment4-051382f9.mp3',
 'segment5':'/downloads/r65out-segment5-14289f8f.mp3','segment6':'/downloads/segment6-4c609625.mp3',
 'segment7':'/downloads/segment7-d901f1e6.mp3','segment8':'/downloads/r65out-segment8-v2-0b0dbaf1.mp3',
 'quick':'/downloads/quick-0691a2ca.mp3','lrfull':'/downloads/lr-full-e7abd4c1.mp3'}
OUT='/downloads/morning-paper/audio'; os.makedirs(OUT,exist_ok=True); os.makedirs('/downloads/ed65units',exist_ok=True)
sh=lambda *a: subprocess.run(a,check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True,check=True).stdout.strip())
def norm(src,dst):
    sh('ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','64k',dst); return dst
D={}; segs=[]
for k in [f'segment{i}' for i in range(1,9)]:
    dst=f'{OUT}/d65-{k}.mp3'; norm(SRC[k],dst); segs.append(dst); D[k]=round(dur(dst),3)
lst='/tmp/d65full.lst'; open(lst,'w').write(''.join(f"file '{f}'\n" for f in segs))
sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'{OUT}/d65-full.mp3')
D['full']=round(dur(f'{OUT}/d65-full.mp3'),3)
norm(SRC['quick'],f'{OUT}/d65-quick.mp3'); D['quick']=round(dur(f'{OUT}/d65-quick.mp3'),3)
norm(SRC['lrfull'],f'{OUT}/lr65-full.mp3'); D['lrfull']=round(dur(f'{OUT}/lr65-full.mp3'),3)
assert abs(D['full']-sum(D[f'segment{i}'] for i in range(1,9)))<0.5
json.dump(D,open('/downloads/ed65units/durations.json','w'),indent=1); print(json.dumps(D))
