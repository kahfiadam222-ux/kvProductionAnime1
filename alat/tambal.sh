# tambal.sh v nama "a:b a:b" (bingkai)
cd /tmp/claude-0/s/171780634141/scratchpad; v=$1; n=$2; R=$(for q in $3; do python3 -c "a,b='$q'.split(':');print(f'{int(a)/24:.5f}-{int(b)/24:.5f}')"; done | paste -sd,)
node /home/user/kartun-kisah/scripts/render.mjs $v/o/${n}_siap.json --bagian $R --out $v/tambal.mp4 --workers 2 --mutu 14 > $v/tambal.log 2>&1
python3 - "$v" "$n" "$3" <<'P'
import sys,subprocess,os
v,n,q=sys.argv[1:]; R=[tuple(map(int,x.split(':'))) for x in q.split()]; src=f'{v}/o/{n}.mp4'; out=f'/home/user/video-serial/{n}.mp4'
f=[];c=0;k=0;L=[]
for a,b in R:
    f+= [f'[0:v]trim=start_frame={c}:end_frame={a},setpts=PTS-STARTPTS[p{k}]',f'[1:v]trim=start_frame={sum(y-x for x,y in R[:k])}:end_frame={sum(y-x for x,y in R[:k+1])},setpts=PTS-STARTPTS[q{k}]']; L+=[f'[p{k}]',f'[q{k}]']; c=b; k+=1
N=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',src]))
if c<N: f.append(f'[0:v]trim=start_frame={c},setpts=PTS-STARTPTS[z]'); L.append('[z]')
fc=';'.join(f)+';'+''.join(L)+f'concat=n={len(L)}:v=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',f'{v}/tambal.mp4','-filter_complex',fc,'-map','[o]','-map','0:a','-r','24','-c:v','libx264','-preset','veryfast','-crf','22','-maxrate','6.5M','-bufsize','13M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',f'{v}/baru.mp4'],check=True); os.replace(f'{v}/baru.mp4',out); print(n,N,'ditambal')
P
