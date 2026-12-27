#!/usr/bin/env python3
"""sambung.py: render ulang adegan tertentu, lalu tempel ke potongan mentah render penuh sebelumnya.
python3 sambung.py rencana | render | tempel"""
import json,subprocess,sys,glob
S='/tmp/claude-0/s/171780634141/scratchpad/'; SIAP=S+'akhir/enam_belas_pendekar_siap.json'; LAMA=glob.glob('/tmp/kk-7RA8bD')[0]
e=json.load(open(SIAP)); A=e['adegan']; N=round(e['durasi']*24)
GANTI=[(7,9),(11,12),(17,18),(28,28)]
def fr(t): return round(t*24)
R=[(max(0,fr(A[a]['t0'])-1), min(N,(fr(A[b+1]['t0']) if b+1<len(A) else N)+1)) for a,b in GANTI]
if sys.argv[1]=='rencana': print(R,sum(b-a for a,b in R),'dari',N)
if sys.argv[1]=='render':
    q=','.join(f'{a/24:.5f}-{b/24:.5f}' for a,b in R)
    subprocess.run(['node','/home/user/kartun-kisah/scripts/render.mjs',SIAP,'--bagian',q,'--out',S+'bag_a.mp4','--clean',S+'bag_b.mp4','--mutu','8'],check=True)
if sys.argv[1]=='tempel':
    P=[]
    for pre,dst,au in (('a','baru.mp4',1),('b','baru_tanpa_subtitle.mp4',1)):
        open(S+f'l_{pre}.txt','w').write('\n'.join(f"file '{LAMA}/{pre}{k}.mp4'" for k in range(3)))
        f=[];seg=[];pos=0;off=0
        for a,b in R:
            if a>pos: seg.append((0,pos,a))
            seg.append((1,off,off+b-a)); off+=b-a; pos=b
        if pos<N: seg.append((0,pos,N))
        n0=sum(1 for s in seg if s[0]==0); n1=len(seg)-n0
        g=f"[0:v]split={n0}"+''.join(f'[o{i}]' for i in range(n0))+f";[1:v]split={n1}"+''.join(f'[n{i}]' for i in range(n1)); c=[0,0]; L=''
        for i,(k,x,y) in enumerate(seg): g+=f";[{'on'[k]}{c[k]}]trim=start_frame={x}:end_frame={y},setpts=N/24/TB[s{i}]"; c[k]+=1; L+=f'[s{i}]'
        g+=f";{L}concat=n={len(seg)}:v=1:a=0,fps=24[v]"
        P.append(subprocess.Popen(['nice','-n','5','ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',S+f'l_{pre}.txt','-i',S+f'bag_{pre}.mp4','-i',S+'akhir/enam_belas_pendekar_audio.wav','-filter_complex',g,'-map','[v]','-map','2:a','-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','28M','-aq-mode','3','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(N/24),'-movflags','+faststart',S+dst]))
    sys.exit(max(p.wait() for p in P))
