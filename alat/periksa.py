# periksa.py <video> <siap.json> : frame hitam, frame kembar, kedipan (aturan 3 kedip/detik), loudness, lembar kontak
import sys,json,subprocess,numpy as np
v,j=sys.argv[1:3]; e=json.load(open(j)); W,H=90,160
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255; L=(np.where(F<.04045,F/12.92,((F+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)); n=len(F); fps=e.get('fps',24)
print('frame',n,'durasi',round(n/fps,2),'target',e['durasi']); m=L.mean((1,2)); print('frame nyaris hitam:',[round(i/fps,2) for i in np.flatnonzero(m<.002)][:12])
d=np.abs(np.diff(F.mean(-1),axis=0)).mean((1,2)); print('frame kembar beruntun:',int((d<1e-4).sum()))
# kedip: pasangan perubahan berlawanan >= .10 pada > 25% layar, dalam 1 detik
naik=((np.diff(L,axis=0)>=.10)&(L[:-1]<.8)).mean((1,2))>.25; turun=((np.diff(L,axis=0)<=-.10)&(L[1:]<.8)).mean((1,2))>.25; ev=[(i,1) for i in np.flatnonzero(naik)]+[(i,-1) for i in np.flatnonzero(turun)]; ev.sort(); q=[]; 
for i,s in ev:
    if not q or q[-1][1]!=s: q.append((i,s))
mx=max([sum(1 for k in q if a<=k[0]<a+fps) for a in range(0,n,2)] or [0])/2; print('kedip layar luas terbanyak dalam 1 detik: %.1f (batas 3)'%mx, 'di', [round(i/fps,2) for i,_ in q][:14])
c=[s['t0'] for s in e['adegan']]; lon=[(round((i+1)/fps,2),round(float(d[i]),3)) for i in np.argsort(-d)[:60] if min(abs((i+1)/fps-t) for t in c)>.07][:8]; print('lonjakan gambar di luar potongan:',lon)
r=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; i=r.rfind('Summary'); print(' '.join(r[i:].split())[:330])
