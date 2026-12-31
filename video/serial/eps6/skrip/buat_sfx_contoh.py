import json,os,subprocess,concurrent.futures as cf,numpy as np,wave
from scipy.signal import butter,sosfiltfilt
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah/aset/sfx_ai'; SR=44100; R=S+'/ref3/'
A=' Dry, close, clean sound effect, no music, no voices, no reverb.'
# nama: (contoh, mulai, selesai, prompt)
D={'ref_genggam':('r1',2.90,3.30,'A thumb pushes a katana guard out of its sheath: one sharp metallic snap click with a low punchy thump.'),
'ref_cabut':('r1',3.40,4.45,'Katana unsheathing: a ringing resonant steel tone swells and bursts into a huge bright SHIIING, ending with a tiny tick.'),
'ref_ayun':('r1',4.45,4.90,'One deep heavy sword whoosh, airy with a strong low body.'),
'ref_putar':('r1',5.85,6.85,'A sword spinning through the air: two full deep whooshes one after another, airy with low body.'),
'ref_sarung':('r1',8.55,9.50,'A singing steel blade rings with rising harmonic tones and ends in one brilliant sharp shing flash.'),
'ref_dengung':('r1',0.40,2.55,'Low ominous rumbling swell that rises steadily in power, ending with a bright airy rush.'),
'ref_petir':('r2',33.8,35.6,'Intense anime lightning technique: thousands of chirping electric sparks, dense shrieking crackle, powerful high voltage.'),
'ref_kelebat':('r2',22.7,23.9,'Lightning strike dash: a piercing electric screech with falling tones and a burst of crackling sparks.'),
'dahsyat_r_tebas':('r2',41.3,42.3,'Violent anime sword clash slash: sharp steel cut, hard impact and a burst of rushing debris.')}
def baca(f,a=None,b=None):
    arg=['ffmpeg','-v','error']+(['-ss',str(a),'-t',str(b-a)] if a is not None else [])+['-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(arg,capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def gen(k,n):
    a,b,c,p=D[k]; f=f'mp3/{k}_{n}.mp3'
    if os.path.exists(f): return
    body=json.dumps(dict(text=p+A,duration_seconds=max(.5,round(c-b+.1,2)),model_id='eleven_text_to_sound_v3',prompt_influence=.45))
    code=subprocess.run(['curl','-s','-m','120','-o',f,'-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','content-type: application/json','-d',body],capture_output=True,text=True).stdout
    if code!='200': print(k,n,code,open(f,errors='ignore').read()[:200]); os.remove(f)
with cf.ThreadPoolExecutor(3) as ex: list(ex.map(lambda q:gen(*q),[(k,n) for k in D for n in range(5)]))
E=np.geomspace(60,15000,25)
def pita(x,hop=512,N=2048):
    m=x.mean(1); m=np.pad(m,(0,max(0,N-len(m)))); fr=np.fft.rfftfreq(N,1/SR)
    P=np.array([np.abs(np.fft.rfft(m[i:i+N]*np.hanning(N)))**2 for i in range(0,len(m)-N+1,hop)])
    return np.array([P[:,(fr>=E[j])&(fr<E[j+1])].sum(1)+1e-12 for j in range(24)]).T
def rapor(P):
    L=np.clip(10*np.log10(P/P.max()),-55,0); i=np.linspace(0,len(L)-1,48)
    return np.array([np.interp(i,np.arange(len(L)),L[:,j]) for j in range(24)]).T
K=json.load(open(M+'/katalog.json')); F=lambda x,f,t: sosfiltfilt(butter(4,f,t,fs=SR,output='sos'),x,axis=0)
for k,(r,b,c,p) in D.items():
    ref=baca(R+r+'.wav',b,c); A0=rapor(pita(ref)); H=[]
    for n in range(5):
        if not os.path.exists(f'mp3/{k}_{n}.mp3'): continue
        x=F(baca(f'mp3/{k}_{n}.mp3'),35,'high'); e=np.sqrt(np.convolve(x.mean(1)**2,np.ones(330)/330,'same'))
        i=max(0,int(np.argmax(e>e.max()*.04))-200); x=x[i:i+int((c-b)*SR)]
        H.append((np.corrcoef(A0.ravel(),rapor(pita(x)).ravel())[0,1],n,x))
    s,n,x=max(H,key=lambda h:h[0])
    # samakan warna suara ke contoh (maksimal 9 dB per pita)
    pr,px=pita(ref).mean(0),pita(x).mean(0); g=10*np.log10((pr/pr.sum())/(px/px.sum())); g=np.clip(np.convolve(np.pad(g,1,'edge'),[.25,.5,.25],'valid'),-9,9)
    X=np.fft.rfft(x,axis=0); fr=np.fft.rfftfreq(len(x),1/SR); G=10**(np.interp(np.log(fr+1),np.log(np.sqrt(E[:-1]*E[1:])),g)/20); x=np.fft.irfft(X*G[:,None],len(x),axis=0)
    m=min(int(.1*SR),len(x)//3); x[-m:]*=np.linspace(1,0,m)[:,None]**1.5; x[:60]*=np.linspace(0,1,60)[:,None]
    x=np.tanh(1.5*x/np.abs(x).max()); x=x/np.abs(x).max()*.93
    w=wave.open(f'{M}/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    e=np.convolve(x.mean(1)**2,np.ones(330)/330,'same')
    K[k]=dict(arti=p[:60],kelompok='gerak_benturan',lama=round(len(x)/SR,2),puncak=round(int(e.argmax())/SR,3),prompt=p+A)
    print(f'{k:16s} take{n} mirip {s:.2f} -> {np.corrcoef(A0.ravel(),rapor(pita(x)).ravel())[0,1]:.2f}  ({len(H)} take)')
json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
