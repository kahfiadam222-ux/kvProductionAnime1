import json,subprocess,numpy as np,glob,os,re
S='/tmp/claude-0/s/171780634141/scratchpad/'; M=S+'gabung/skill/kartun-kisah/aset/sfx_ai/'; SR=48000
B=json.load(open('eps7.json'))['bidikan']; D=sum(b['dur'] for b in B); N=int(D*SR)
at={b['nama'].split('_',1)[1]:b['mulai'] for b in B}
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
K={}
for f in (S+'sfxv3/katalog_baru.json',S+'sfxr/katalog_baru.json'): K.update({k:v['puncak'] for k,v in json.load(open(f)).items()})
def taruh(mix,x,t,g):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(mix)-i)
    if n>0: mix[i:i+n]+=x[:n]*g
def rms(x): a=x[np.abs(x)>.01]; return float(np.sqrt(np.mean(a**2))) if len(a) else 1
sfx=np.zeros(N,np.float32); hilang=set(); C={}
def puncak(f):
    x=baca(f).copy(); x*=.9/max(1e-6,np.abs(x).max()); e=np.convolve(np.abs(x),np.ones(480)/480,'same'); return x,float(np.argmax(e>.45*e.max()))/SR
BARU={n:puncak(f'bunyi/{n}.mp3') for n in ('tebas','hantam','beruntun','adu','roboh','lesat')}
LAPIS={'tebas_kilat':[('tebas',.9)],'wus_cambuk':[('lesat',.7)],'adu_bilah':[('adu',.85)],'zirah_belah':[('tebas',.45),('roboh',.35)],'hantam_pamungkas':[('hantam',1.0)],'hantam_lantai':[('hantam',.6),('roboh',.6)],
       'besi_jatuh':[('roboh',.8)],'mendarat_kuat':[('hantam',.7)],'beruntun':[('beruntun',1.0)],'kelebat_petir':[('lesat',.8)]}
tt=np.arange(int(.45*SR))/SR; DENTUM_=(np.sin(2*np.pi*(78*tt-55*tt*tt))*np.exp(-tt*9)*np.minimum(1,tt/.004)).astype(np.float32)   # dentuman rendah, kering
DENTUM={'hantam_pamungkas':.8,'hantam_lantai':.6,'adu_bilah':.3,'zirah_belah':.3,'mendarat_kuat':.6,'tebas_kilat':.25}
for t,n,g in json.load(open('sfx.json')):
    f=M+'ai_'+n+'.wav'
    if not os.path.exists(f): f=M+n+'.wav'
    if not os.path.exists(f):
        if n in LAPIS:
            for nm,v in LAPIS[n]: x,p=BARU[nm]; taruh(sfx,x,t-p,v*g)
        else: hilang.add(n)
        continue
    if n not in C: C[n]=baca(f)
    taruh(sfx,C[n],t-K.get(n,0),g*.8)
    for nm,v in LAPIS.get(n,()):
        x,p=BARU[nm]; taruh(sfx,x,t-p,v*g)
    if n in DENTUM: taruh(sfx,DENTUM_,t,DENTUM[n]*g)
# musik per babak, disambung dengan silang-pudar
BABAK=[(0,'h2_misteri',.06),(at['gerbang'],'b1_pabrik',.055),(at['puncak_a'],'c1_gunther',.07),(at['alarm'],'e_kejar',.085),(at['diam'],'@tarung',.17),
       (at['cegat'],'e_kejar',.07),(at['bangkit'],'@terdesak',.14),(at['lampu1'],'h2_misteri',.035),(at['siapa'],'h_harapan',.06),(at['obor'],'d2_hangat',.075),(at['kabur'],'c_gunther',.07)]
mus=np.zeros(N,np.float32); X=.6
for i,(a,nm,g) in enumerate(BABAK):
    z=BABAK[i+1][0] if i+1<len(BABAK) else D
    m=baca('bunyi/'+nm[1:]+'.mp3' if nm[0]=='@' else S+'musik/'+nm+'.mp3'); L=int((z-a+X)*SR); m=np.tile(m,L//len(m)+1)[:L].copy(); m*=g/rms(m)
    n=int(X*SR); m[:n]*=np.linspace(0,1,n); m[-n:]*=np.linspace(1,0,n); taruh(mus,m,a-X/2,1)
vo=baca(S+'eps7/vo_eps7.mp3'); v=np.zeros(N,np.float32); v[:min(N,len(vo))]=vo[:N]; v*=.16/rms(v)
w=int(.3*SR); c=np.concatenate(([0.],np.cumsum(np.abs(v)>.02,dtype=np.float64))); i=np.arange(N); env=((c[np.minimum(N,i+w//2)]-c[np.maximum(0,i-w//2)])/w).astype(np.float32); env=np.clip(env*1.8,0,1)
mix=v+np.tanh(sfx*(1.15-.55*env)*1.3)/1.3*1.1+mus*(1-.5*env)
mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix.astype(np.float32).tofile('akhir.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','akhir.f32','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','akhir.wav'],check=True)
print('durasi',round(D,2),'tidak ditemukan:',hilang)
