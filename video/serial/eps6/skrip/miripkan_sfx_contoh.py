import json,os,subprocess,wave,numpy as np
from scipy.signal import stft,istft
from scipy.ndimage import gaussian_filter
exec(open('buat.py').read().split('def gen')[0]); exec('E=np.geomspace(60,15000,25)\n'+'def pita'+open('buat.py').read().split('def pita')[1].split('K=json.load')[0])
N,H=1024,256; fr=np.fft.rfftfreq(N,1/SR); B=np.r_[0,np.geomspace(80,16000,36),SR/2+1]
rng=np.random.default_rng(3)
def S_(x): return stft(x,fs=SR,nperseg=N,noverlap=N-H,axis=0)[2]   # (f, ch, t)
def env(Z): P=(np.abs(Z)**2).mean(1); return gaussian_filter(np.array([P[(fr>=B[i])&(fr<B[i+1])].sum(0)+1e-12 for i in range(len(B)-1)]),(.5,1.0))
K=json.load(open(M+'/katalog.json'))
for k,(r,a,b,p) in D.items():
    ref=baca(R+r+'.wav',a,b); x=baca(f'{M}/{k}.wav'); n=len(ref); x=np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]
    x=x+rng.standard_normal(x.shape)*.01*np.abs(x).max()   # sedikit isi supaya semua pita bisa dibentuk
    for _ in range(2):
        Z=S_(x); er,ex=env(S_(ref)),env(Z); m=min(er.shape[1],ex.shape[1]); g=np.sqrt(er[:,:m]/ex[:,:m]); g/=np.percentile(g[er[:,:m]>er.max()*1e-3],50); g=np.clip(g,0,12)
        c=np.sqrt(B[:-1].clip(40)*B[1:]); G=np.array([np.interp(np.log(fr+20),np.log(c+20),g[:,j]) for j in range(m)]).T
        x=istft(Z[:,:,:m]*G[:,None,:],fs=SR,nperseg=N,noverlap=N-H,time_axis=2,freq_axis=0)[1].T[:n]
    x=x/np.abs(x).max()*.93; x[:60]*=np.linspace(0,1,60)[:len(x[:60]),None]; x[-1500:]*=np.linspace(1,0,1500)[:,None]
    w=wave.open(f'{M}/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    e=np.convolve(x.mean(1)**2,np.ones(330)/330,'same'); K[k].update(lama=round(len(x)/SR,2),puncak=round(int(e.argmax())/SR,3))
    print(f'{k:16s} mirip {np.corrcoef(rapor(pita(ref)).ravel(),rapor(pita(x)).ravel())[0,1]:.2f}')
json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
