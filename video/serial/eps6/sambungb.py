import json,subprocess,numpy as np
A=[a['mulai'] for a in json.load(open('eps6.json'))['adegan']]
W,H=54,96; r=subprocess.run(['ffmpeg','-v','error','-i','film2/eps6.mp4','-vf',f'scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,H,W,3).astype(np.int16); print(F.shape)
d=np.abs(np.diff(F,axis=0)).mean((1,2,3)); cut={round(t*60) for t in A}
L=[(i+1,round(float(v),1)) for i,v in enumerate(d) if v>16 and not any(abs(i+1-c)<=2 for c in cut)]; print('lonjakan di luar potongan',[(round(i/60,2),v) for i,v in L])
lm=F.mean((1,2,3)); fl=[(round(i/60,2),round(float(lm[i]-(lm[i-3]+lm[min(i+3,len(lm)-1)])/2),1)) for i in range(3,len(lm)-3) if abs(lm[i]-(lm[i-3]+lm[i+3])/2)>14]; print('kilat',fl[:40])
same=d<.02; run=m=0; at=0
for i,s in enumerate(same):
    run=run+1 if s else 0
    if run>m: m,at=run,i
print('beku terpanjang',m,'gambar @',round(at/60,2)); print('gelap',[round(i/60,1) for i in np.flatnonzero(lm<6)[:5]])
