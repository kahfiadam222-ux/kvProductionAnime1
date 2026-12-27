import wave,numpy as np,glob,random
S='kk/aset/sfx/'; SR=48000; random.seed(5)
def rd(n):
    w=wave.open(n); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; a=a.reshape(-1,w.getnchannels()); 
    if a.shape[1]==1: a=np.repeat(a,2,1)
    r=w.getframerate()
    if r!=SR: x=np.arange(0,len(a),r/SR); a=np.stack([np.interp(x,np.arange(len(a)),a[:,c]) for c in (0,1)],1)
    return a
def f(n): L=sorted(glob.glob(S+n+'_*.wav')); return rd(random.choice(L))
o=np.zeros((SR*32+SR//2,2),np.float32)
def put(n,t,g,pj=1.1):
    a=f(n)[:int(pj*SR)].copy(); a/=max(.05,np.abs(a).max()); k=min(len(a),int(.18*SR)); a[-k:]*=np.linspace(1,0,k)[:,None]; i=int(t*SR); a=a[:max(0,len(o)-i)]; o[i:i+len(a)]+=a*g
T=['guntur','hisap','hantam_berat','kibas','kibas','api','hampa','kilatan','api','hisap','tanah_retak','desing','kilatan','hampa','kibas','bilah']
K=['desing_berat','desing','hantam','desing','desing','desing_berat','kilatan','desing','desing_berat','desing','hantam_berat','desing','desing','desing_berat','kibas','denting']
for i in range(16):
    b=i*2
    if i: put('kibas',b-.16,.42,.5)
    if i==0: put('gesekan',.55,.5,.6); put('kilatan',.70,.6); put('guntur',.74,.75,1.25)
    else: put(K[i],b+.96,.62,.8); put(T[i],b+1.02,.6,.95)
p=np.abs(o).max(); o=np.tanh(o*1.15)/np.tanh(1.15*max(1,p))*.84 if p>1 else o*.84/p
n=int(.35*SR); o=o[:32*SR]; o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('uj/pamer.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); print('puncak',np.abs(o).max(),'rms',20*np.log10(np.sqrt((o**2).mean())))
