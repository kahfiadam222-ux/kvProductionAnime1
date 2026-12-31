import numpy as np,wave
from scipy.signal import find_peaks
exec(open('buat.py').read().split('def gen')[0]); 
exec('E=np.geomspace(60,15000,25)\n'+'def pita'+open('buat.py').read().split('def pita')[1].split('K=json.load')[0])
from scipy.signal import butter,sosfiltfilt
F=lambda x,f,t,n=4: sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x,axis=0)
rng=np.random.default_rng(7)
def nois(n): return rng.standard_normal((n,2))
def lonceng(t,pusat,naik,turun): return np.where(t<pusat,np.exp(-((t-pusat)/naik)**2),np.exp(-((t-pusat)/turun)**2))
def nada(t,fr,env):
    y=sum(a*np.sin(2*np.pi*f*t+rng.random()*6)*(1+.25*np.sin(2*np.pi*(11+f%7)*t)) for f,a in fr); return (y*env)[:,None]*np.ones(2)
def puncak_nada(r,a,b,k=5):
    m=baca(R+r+'.wav',a,b).mean(1); P=np.abs(np.fft.rfft(m*np.hanning(len(m)),1<<16)); fr=np.fft.rfftfreq(1<<16,1/SR)
    pk,q=find_peaks(20*np.log10(P+1e-9),prominence=12,distance=60); pk=[i for i in pk if 700<fr[i]<13000]; pk=sorted(pk,key=lambda i:-P[i])[:k]
    return [(float(fr[i]),float(P[i]/P[pk[0]])) for i in pk]
def jadi(x): x=np.tanh(1.4*x/np.abs(x).max()); x=x/np.abs(x).max()*.93; x[:60]*=np.linspace(0,1,60)[:,None]; x[-2000:]*=np.linspace(1,0,2000)[:,None]; return x
H={}
# hunus: dengung logam menguat -> ledakan desing terang -> tik
t=np.arange(int(1.05*SR))/SR; fr=puncak_nada('r1',3.45,3.85); print('hunus',[int(f) for f,a in fr])
x=.22*nada(t,fr,lonceng(t,.5,.28,.2))+F(nois(len(t)),1800,'high')*lonceng(t,.55,.09,.14)[:,None]*.45+F(nois(len(t)),350,'low')*lonceng(t,.55,.12,.1)[:,None]*.35
x+=F(nois(len(t)),3000,'high')*(np.exp(-np.maximum(0,t-.82)/.012)*(t>.82))[:,None]*.5; H['ref_cabut']=(jadi(x),('r1',3.40,4.45))
# putar: dua desing tebal
t=np.arange(int(1.0*SR))/SR; x=0
for c,a in ((.22,1.0),(.66,.9)):
    x=x+a*(F(nois(len(t)),[60,420],'band',2)*lonceng(t,c,.12,.1)[:,None]*1.6+F(nois(len(t)),[500,2600],'band',2)*lonceng(t,c,.09,.08)[:,None]*.55+F(nois(len(t)),3500,'high',2)*lonceng(t,c,.07,.07)[:,None]*.12)
H['ref_putar']=(jadi(x),('r1',5.85,6.85))
# sarung: denging naik lalu kilau
t=np.arange(int(.95*SR))/SR; fr=puncak_nada('r1',8.65,9.2); print('sarung',[int(f) for f,a in fr])
x=.3*nada(t,fr,np.where(t<.72,np.clip(t/.72,0,1)**1.6,np.exp(-(t-.72)/.09)))+F(nois(len(t)),2200,'high')*lonceng(t,.72,.1,.05)[:,None]*.6
H['ref_sarung']=(jadi(x),('r1',8.55,9.50))
# petir: ribuan percik berkicau + dengung listrik
n=int(1.8*SR); x=nois(n)*0
for i in range(650):
    d=int(rng.uniform(.006,.035)*SR); s=rng.integers(0,n-d); u=np.arange(d)/SR; f0=rng.uniform(1800,8500); c=np.sin(2*np.pi*(f0*u+rng.uniform(-9e4,9e4)*u*u))*np.exp(-u/(d/SR/3))
    x[s:s+d]+=c[:,None]*rng.uniform(.1,1,2)
derak=F(nois(n),1200,'high')*np.repeat(rng.random(n//441+1)**3,441)[:n,None]
t=np.arange(n)/SR; x=.55*x/np.abs(x).max()+.6*derak/np.abs(derak).max()+.18*F(nois(n),[90,900],'band',2)/3; x*=(np.clip(t/.08,0,1)*np.clip((1.8-t)/.5,0,1))[:,None]
H['ref_petir']=(jadi(x),('r2',33.8,35.6))
for k,(x,(r,a,b)) in H.items():
    print(k,'mirip %.2f'%np.corrcoef(rapor(pita(baca(R+r+'.wav',a,b))).ravel(),rapor(pita(x)).ravel())[0,1])
    w=wave.open(f'{M}/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    K=json.load(open(M+'/katalog.json')); e=np.convolve(x.mean(1)**2,np.ones(330)/330,'same'); K[k].update(lama=round(len(x)/SR,2),puncak=round(int(e.argmax())/SR,3),prompt='dirakit (rakit.py) meniru contoh'); json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
