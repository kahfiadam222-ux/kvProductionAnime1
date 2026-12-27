import sys,time; sys.path.insert(0,'/home/user/kartun-kisah/scripts'); import numpy as np, bunyi, suara
from PIL import Image
def spek(x, h=150, w=None):
    n=2048; H=len(x)//(w or 300); F=np.array([np.abs(np.fft.rfft(x[i*H:i*H+n]*np.hanning(n),n)) if len(x[i*H:i*H+n])==n else np.zeros(n//2+1) for i in range(w or 300)]).T; f=np.geomspace(30,16000,h); k=np.clip((f/bunyi.SR*n).astype(int),0,n//2); return np.clip((20*np.log10(F[k]+1e-4)+30)/70,0,1)[::-1]
nm=['api','air','desis','guntur','beku','lava','dentam','bilah','tarik','lentur','akar','ledak']; T=[]
for q in nm:
    t=time.time(); x=bunyi.SFX[q](); d=len(x)/bunyi.SR; rms=20*np.log10(np.sqrt(np.mean(x**2))+1e-9); F=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/bunyi.SR); c=np.sum(F*fr)/np.sum(F); print(f"{q:8s} {d:4.2f}s puncak {np.max(np.abs(x)):.2f} rms {rms:5.1f} dB pusat {c:6.0f} Hz nan {np.isnan(x).any()} ({time.time()-t:.2f}s)"); T.append(spek(x,150,230))
o=np.concatenate([np.concatenate([np.pad(a,((4,4),(4,4)),constant_values=.5) for a in T[i:i+6]],1) for i in (0,6)],0)
t=time.time(); m=bunyi.musik_sinema(24,hentak=[6.0,10.4,15],fase=[[0,.3],[3,.3],[3.4,.9],[18,.9],[18.5,.45],[24,.6]]); print('musik',m.shape,time.time()-t,'s'); b=spek(m.mean(1),180,o.shape[1]); Image.fromarray((np.concatenate([o,b],0)*255).astype(np.uint8)).save('bunyi.png'); suara.tulis('musik.wav',m)
