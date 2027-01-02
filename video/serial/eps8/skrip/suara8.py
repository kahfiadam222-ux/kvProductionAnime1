"""Campur suara Episode 8: VO + efek + musik -> akhir.wav."""
import json,os,subprocess,numpy as np
D0=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D0+'/../../../..')
M=R+'/skill/kartun-kisah/aset/sfx_ai/'; MUS=R+'/video/serial/eps6/musik/'; SR=48000
os.chdir(D0)
B=json.load(open('eps8.json'))['bidikan']; D=sum(b['dur'] for b in B); N=int(D*SR)
at={b['nama'].split('_',1)[1]:b['mulai'] for b in B}
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def taruh(mix,x,t,g):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(mix)-i)
    if n>0: mix[i:i+n]+=x[:n]*g
def rms(x): a=x[np.abs(x)>.01]; return float(np.sqrt(np.mean(a**2))) if len(a) else 1
sfx=np.zeros(N,np.float32); C={}
for t,n,g in json.load(open('sfx.json')):
    f=M+'ai_'+n+'.wav'
    if not os.path.exists(f): f=M+n+'.wav'
    if n not in C:
        x=baca(f).copy(); x*=.9/max(1e-6,np.abs(x).max()); e=np.convolve(np.abs(x),np.ones(480)/480,'same'); C[n]=(x,float(np.argmax(e>.45*e.max()))/SR)
    x,p=C[n]; taruh(sfx,x,t-p,g*.6)
# latar per lokasi: diulang dengan sambungan halus
lat=np.zeros(N,np.float32)
for a_,z_,n,g in json.load(open('latar8.json')):
    x=baca(M+n+'.wav').copy(); x*=.3/rms(x); k=int(.5*SR); L=int((z_-a_)*SR); y=x
    while len(y)<L: w_=np.linspace(0,1,k); y=np.concatenate((y[:-k],y[-k:]*(1-w_)+x[:k]*w_,x[k:]))
    y=y[:L].copy(); f=min(int(.25*SR),L//3); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); taruh(lat,y,a_,g)
# musik per babak, disambung silang-pudar
BABAK=[(0,'e_kejar',.075),(at['gerbang0'],'b1_pabrik',.045),(at['rumah_taruh'],'h2_misteri',.045),(at['blokir'],'e_kejar',.07),(at['habisi'],'g1_duel',.09),
       (at['peti'],'h2_misteri',.04),(at['kabur'],'c1_gunther',.07),(at['bayar'],'h2_misteri',.045),(at['jalan_perahu'],'d2_hangat',.045),(at['ketukan'],'h2_misteri',.05)]
mus=np.zeros(N,np.float32); X=.6
for i,(a,nm,g) in enumerate(BABAK):
    z=BABAK[i+1][0] if i+1<len(BABAK) else D
    m=baca(MUS+nm+'.mp3'); L=int((z-a+X)*SR); m=np.tile(m,L//len(m)+1)[:L].copy(); m*=g/rms(m)
    n=int(X*SR); m[:n]*=np.linspace(0,1,n); m[-n:]*=np.linspace(1,0,n); taruh(mus,m,a-X/2,1)
vo=baca('../suara/vo_eps8.mp3'); v=np.zeros(N,np.float32); v[:min(N,len(vo))]=vo[:N]; v*=.16/rms(v)
w=int(.3*SR); c=np.concatenate(([0.],np.cumsum(np.abs(v)>.02,dtype=np.float64))); i=np.arange(N)
env=np.clip((c[np.minimum(N,i+w//2)]-c[np.maximum(0,i-w//2)])/w*1.8,0,1).astype(np.float32)
mix=v+np.tanh(sfx*(1.15-.55*env)*1.3)/1.3*1.1+lat*(1-.35*env)+mus*(1-.5*env)
mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))
mix.astype(np.float32).tofile('akhir.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','akhir.f32','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','akhir.wav'],check=True)
os.remove('akhir.f32'); print('durasi',round(D,2))
