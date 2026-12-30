# Pilih versi yang paling pas dengan gerakannya, buang ekor gema, simpan satu bunyi utuh (tanpa tumpukan lapisan)
import subprocess,wave,json,os,numpy as np; from concurrent.futures import ThreadPoolExecutor; from scipy.signal import butter,sosfiltfilt; from daftar_v3 import D
SR=44100; os.makedirs('wav',exist_ok=True)
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
amp=lambda x,w=330:np.sqrt(np.convolve(x.mean(1)**2,np.ones(w)/w,'same'))
def satu(q):
    k,a,d,j,p=q
    if j=='latar':
        x=baca(f'mp3/{k}_0.mp3'); x*=min(.7/np.abs(x).max(),.05/np.sqrt((x**2).mean())); return k,0,x,dict(L=len(x)/SR,p=0,b=[0,0,0],n=0)
    H=[]
    for n in range(3):
        x=baca(f'mp3/{k}_{n}.mp3'); pk0=np.abs(x).max()
        if pk0<.03: continue
        x=sosfiltfilt(butter(2,45,'high',fs=SR,output='sos'),x,axis=0); e=amp(x); pk=e.max(); i=max(0,int(np.argmax(e>pk*(.12 if j=='pukul' else .05)))-int(.004*SR)); x=x[i:]; e=e[i:]; p=int(e.argmax())
        if j=='pukul': # sesudah hentakan: turun cepat, ekor gema dibuang
            u=np.maximum(0,(np.arange(len(x))-p)/SR-.10*max(1,d)); tau=.13*max(.9,d/.7); x=x*np.exp(-u/tau)[:,None] if d<=1.3 else x*np.exp(-u/(.22*d))[:,None]
        else: # gerak: hanya bagian yang benar-benar lirih yang ditekan
            g=np.clip((e/pk-.02)/.05,0,1); g=np.convolve(g,np.ones(1500)/1500,'same'); x=x*g[:,None]
        e=amp(x); L=len(e)-int(np.argmax(e[::-1]>pk*.004)); x=x[:max(L,2000)]; m=min(len(x)//4,1300); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:40]*=np.linspace(0,1,40)[:,None]
        P=np.abs(np.fft.rfft(x.mean(1)))**2; f=np.fft.rfftfreq(len(x),1/SR); t=P.sum()+1e-12; b=[P[(f>=lo)&(f<hi)].sum()/t for lo,hi in((0,160),(160,2500),(2500,2e4))]; s=len(x)/SR
        v=-abs(np.log(max(s,.05)/d))*.5+(min(pk0,.5)) + (min(.6,b[1]+b[2])*1.6)
        if j=='pukul': v-=6*max(0,p/SR-.06)
        elif j=='gerak': v-=1.0*max(0,p/SR/s-.7)
        H.append((v,n,x/np.abs(x).max()*.89,dict(L=s,p=p/SR,b=b,n=n,pk=pk0)))
    if not H: return k,-1,None,{}
    H.sort(key=lambda h:-h[0]); return k,H[0][1],H[0][2],H[0][3]
kat={}
with ThreadPoolExecutor(2) as ex: R=list(ex.map(satu,D))
for (k,a,d,j,p),(_,n,x,m) in zip(D,R):
    if x is None: print('KOSONG',k); continue
    w=wave.open(f'wav/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    kat[k]=dict(arti=a,kelompok='gerak_benturan',lama=round(m['L'],2),puncak=round(m['p'],3),prompt=p); print(f"{k:16s} v{n} minta {d} jadi {m['L']:.2f} puncak {m['p']:.2f} r/t/t "+'/'.join(f'{q*100:.0f}' for q in m['b'])+f" asli {m.get('pk',1):.2f}")
json.dump(kat,open('katalog_baru.json','w'),indent=1,ensure_ascii=False)
