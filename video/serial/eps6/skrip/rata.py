# samakan keras tiap baris (volume saja, tanpa olahan lain)
import json,subprocess,numpy as np
SR=44100; x=np.fromfile('vo6.raw','<i2').astype(np.float32)/32768; T=json.load(open('timeline_eps6.json')); g=np.ones(len(x),np.float32); S={}
for q in T: y=x[int(q['mulai']*SR):int(q['selesai']*SR)]; S.setdefault(q['s'],[]).append((y**2).mean())
G={s:10**((-21-10*np.log10(np.mean(v)))/20) for s,v in S.items()}; print({k:round(20*np.log10(v),1) for k,v in G.items()})
b=[0]+[int((T[i]['selesai']+T[i+1]['mulai'])/2*SR) for i in range(len(T)-1)]+[len(x)]
for i,q in enumerate(T): g[b[i]:b[i+1]]=G[q['s']]
k=np.hanning(1765); g=np.convolve(np.pad(g,882,'edge'),k/k.sum(),'valid')[:len(x)]; y=x*g
y.astype('<f4').tofile('r.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','r.f32','-af','volume=4.5dB,alimiter=limit=0.84:level=0:attack=2:release=60','-b:a','192k','vo_eps6.mp3']); print('puncak',abs(y).max(),(abs(y)>.84).mean())
