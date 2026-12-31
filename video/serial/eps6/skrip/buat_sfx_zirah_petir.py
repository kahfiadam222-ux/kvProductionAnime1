import json,os,subprocess,wave,numpy as np
from scipy.signal import butter,sosfiltfilt,resample
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah/aset/sfx_ai'; SR=44100
w=wave.open(S+'/ref4/r.wav'); R=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)/32768
F=lambda x,f,t,n=4: sosfiltfilt(butter(n,f,t,fs=SR,output='sos'),x,axis=0)
def nada_turun(a,d,k):   # potong rekaman lalu turunkan nadanya (k<1)
    x=R[int(a*SR):int((a+d)*SR)]; return resample(x,int(len(x)/k))
def muat(x,n): return np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]
def tulis(nama,x,arti):
    x=x*.93/np.abs(x).max(); x[:40]*=np.linspace(0,1,40)[:,None]; m=int(.08*SR); x[-m:]*=np.linspace(1,0,m)[:,None]**1.5
    o=wave.open(f'{M}/{nama}.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype('<i2').tobytes()); o.close()
    K=json.load(open(M+'/katalog.json')); e=np.convolve(x.mean(1)**2,np.ones(330)/330,'same')
    K[nama]=dict(arti=arti,kelompok='gerak_benturan',lama=round(len(x)/SR,2),puncak=round(int(e.argmax())/SR,3),prompt='rakitan besi.py'); json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
rng=np.random.default_rng(5); n=int(.5*SR); t=np.arange(n)/SR
for i,(k1,k2) in enumerate(((.55,.45),(.50,.50),(.62,.42),(.47,.55))):
    f=95-i*5; dentum=np.sin(2*np.pi*np.cumsum(45+(f-45)*np.exp(-t/.05))/SR)*np.exp(-t/.11)
    injak=F(rng.standard_normal((n,2)),[90,900],'band',2)*np.exp(-t/.035)[:,None]
    x=dentum[:,None]*1.0+injak*.9
    plat=muat(nada_turun(43.76,.22,k1),n); plat=F(plat,180,'high'); plat*=np.exp(-t/.14)[:,None]/(np.abs(plat).max()+1e-9)
    dentang=muat(nada_turun(76.02,.12,k2),n); dentang=F(dentang,[250,3500],'band',2); dentang*=np.exp(-t/.10)[:,None]/(np.abs(dentang).max()+1e-9)
    x=x+.75*plat+.4*dentang; x=np.tanh(1.3*x/np.abs(x).max())
    for suf,y in (('',x),('_j',F(x,1500,'low',2))): tulis(f'besi_langkah{i}{suf}',y.copy(),'langkah zirah besi berat'+(' (jauh)' if suf else ''))
# petir: muatan berderak yang menguat, lalu sambaran
def gen(f,teks,d):
    if not os.path.exists(f):
        c=subprocess.run(['curl','-s','-m','120','-o',f,'-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(dict(text=teks,duration_seconds=d,model_id='eleven_text_to_sound_v3',prompt_influence=.5))],capture_output=True,text=True).stdout
        assert c=='200',c
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
C=[gen(f'sambar{i}.mp3','One single violent lightning strike hitting close: instant sharp electric crack, searing zap, short booming thunder tail. Dry, no rain, no music.',1.4) for i in range(4)]
def nilai(x):   # pilih sambaran yang serangannya paling tajam
    e=np.sqrt(np.convolve(x.mean(1)**2,np.ones(441)/441,'same')); i=int(np.argmax(e>e.max()*.5)); return e[i:i+int(.12*SR)].mean()/(e.mean()+1e-9)
x=max(C,key=nilai); e=np.abs(x).max(1); x=x[max(0,int(np.argmax(e>e.max()*.25))-200):][:int(1.2*SR)]; x=x/np.abs(x).max()
n=len(x); jerit=muat(R[int(22.75*SR):int(23.6*SR)].copy(),n); jerit*=np.exp(-np.arange(n)/SR/.35)[:,None]/(np.abs(jerit).max()+1e-9)
y=np.tanh(1.6*(x+.65*jerit)); tulis('dahsyat_petir_sambar',y,'sambaran petir')
m=int(.75*SR); c=R[int(25.0*SR):int(25.0*SR)+m].copy(); c=F(c,900,'high'); c*=(np.linspace(.15,1,m)**1.7)[:,None]; tulis('kirim_petir_muat',c,'muatan petir berderak menguat')
