import subprocess,wave,json,os,numpy as np
from scipy.signal import butter,sosfiltfilt
from daftar_v3 import D
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah/aset/sfx_ai'; SR=44100
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
F=lambda x,f,t,n=4: sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x,axis=0)
amp=lambda x:np.sqrt(np.convolve(x.mean(1)**2,np.ones(330)/330,'same'))
K=json.load(open(M+'/katalog.json'))
for k,_,d,j,p in D:
    H=[]
    for n in range(3):
        x=F(baca(f'mp3/{k}_{n}.mp3'),55 if j=='pukul' else 230,'high'); e=amp(x)
        if e.max()<.01: continue
        i=max(0,int(np.argmax(e>e.max()*.08))-180); x=x[i:i+int(d*SR)]; hi=F(x,1800,'high'); e=amp(x)
        nilai=np.sqrt((hi**2).mean())*3+np.sqrt((x**2).mean())+.15*min(1,e.max()/(e.mean()+1e-9)/5)-.3*e.argmax()/len(e); H.append((nilai,n,x,hi))
    H.sort(key=lambda h:-h[0]); _,n,x,hi=H[0]
    x=x+(2.6 if k in ('tajam_tebas','tajam_zirah') else .7)*F(x,2600,'high',2); x=x.copy(); m=min(int(.12*SR),len(x)//3); x[-m:]*=np.linspace(1,0,m)[:,None]**1.5; x[:40]*=np.linspace(0,1,40)[:,None]
    x=np.tanh(1.8*x/np.abs(x).max()); x=x/np.abs(x).max()*.93
    nama=('dahsyat_t_'+k[6:]) if k[6:] in ('tebas','zirah','pamungkas') else k
    w=wave.open(f'{M}/{nama}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    P=np.abs(np.fft.rfft(x.mean(1)))**2; f=np.fft.rfftfreq(len(x),1/SR); pc=lambda a,b:P[(f>=a)&(f<b)].sum()/P.sum()*100
    K[nama]=dict(arti=p[-60:],kelompok='gerak_benturan',lama=round(len(x)/SR,2),puncak=round(int(amp(x).argmax())/SR,3),prompt=p)
    print(f"{nama:20s} v{n} {len(x)/SR:.2f}s <160 {pc(0,160):.0f}% >1.8k {pc(1800,3e4):.0f}%")
json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
