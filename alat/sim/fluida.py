# Simulasi fluida 3D sederhana (adveksi MacCormack, proyeksi FFT, gaya apung, penguat pusaran) -> lembar bingkai.
import os,sys,time
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from PIL import Image
jenis,seed,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; F=np.float32; rng=np.random.default_rng(seed)
NX,NY,NZ=(56,112,40) if jenis=='api' else (72,72,56); S=(NX,NY,NZ)
I,J,K=np.meshgrid(np.arange(NX,dtype=F),np.arange(NY,dtype=F),np.arange(NZ,dtype=F),indexing='ij')
kx,ky,kz=np.meshgrid(2*np.sin(np.pi*np.fft.fftfreq(NX)),2*np.sin(np.pi*np.fft.fftfreq(NY)),2*np.sin(np.pi*np.fft.rfftfreq(NZ)),indexing='ij'); K2=(kx**2+ky**2+kz**2).astype(F); K2[0,0,0]=1
fx,fy,fz=[np.sin(2*np.pi*q).astype(F) for q in np.meshgrid(np.fft.fftfreq(NX),np.fft.fftfreq(NY),np.fft.rfftfreq(NZ),indexing='ij')]; Fk=fx**2+fy**2+fz**2; Fk[Fk<1e-6]=1
def halus(k,s=1.0):
    n=np.fft.rfftn(rng.standard_normal(S)); q=np.sqrt(np.fft.fftfreq(NX)[:,None,None]**2+np.fft.fftfreq(NY)[None,:,None]**2+np.fft.rfftfreq(NZ)[None,None,:]**2); r=np.fft.irfftn(n*np.exp(-(q/k)**2),s=S); return (r/r.std()*s).astype(F)
def ambil(a,x,y,z):
    x0=np.floor(x);y0=np.floor(y);z0=np.floor(z);u=x-x0;v=y-y0;w=z-z0; xi=x0.astype(np.int32)%NX;yi=y0.astype(np.int32)%NY;zi=z0.astype(np.int32)%NZ;x1=(xi+1)%NX;y1=(yi+1)%NY;z1=(zi+1)%NZ
    f=a.ravel(); q=lambda p,r,s:f[(p*NY+r)*NZ+s]
    A=q(xi,yi,zi)*(1-w)+q(xi,yi,z1)*w;B=q(xi,y1,zi)*(1-w)+q(xi,y1,z1)*w;C=q(x1,yi,zi)*(1-w)+q(x1,yi,z1)*w;D=q(x1,y1,zi)*(1-w)+q(x1,y1,z1)*w
    return ((A*(1-v)+B*v)*(1-u)+(C*(1-v)+D*v)*u)
def maju(a,vx,vy,vz,dt,mc):
    b=ambil(a,I-dt*vx,J-dt*vy,K-dt*vz)
    if not mc: return b
    c=ambil(b,I+dt*vx,J+dt*vy,K+dt*vz); d=b+.5*(a-c); lo=np.minimum(b,a.min()); m=.45*np.abs(b)+.03; return np.clip(d,b-m,b+m)
def grad(a): return [.5*(np.roll(a,-1,i)-np.roll(a,1,i)) for i in range(3)]
def proy(v):
    H=[np.fft.rfftn(q) for q in v]; d=(H[0]*fx+H[1]*fy+H[2]*fz)/Fk; return [np.fft.irfftn(h-d*f,s=S).astype(F) for h,f in zip(H,(fx,fy,fz))]
v=[np.zeros(S,F) for _ in range(3)]; T=np.zeros(S,F); D=np.zeros(S,F); cx,cz=NX/2,NZ/2
if jenis=='api':
    nb,lewat,sub,dt=44,26,2,1.0
else:
    r=np.sqrt((I-cx)**2+(J-NY*.36)**2+((K-cz)*1.05)**2); n=halus(.055,1.); b=np.clip((11.5+3.4*n-r)/2.6,0,1); D=b*(.8+.25*np.clip(halus(.12),-1,1)); T=b*1.0; v=proy([halus(.05,.55)*b,halus(.05,.5)*b+.2*b,halus(.05,.55)*b]); nb,lewat,sub,dt=48,3,1,1.0
R=[];t0=time.time()
for f in range(nb+lewat):
    for _ in range(sub):
        if jenis=='api':
            t=(f*sub+_); w=1+.35*np.sin(t*.31+seed)+.25*np.sin(t*.83); gx=cx+2.2*np.sin(t*.17+seed); r=np.sqrt((I-gx)**2+(K-cz)**2); n=halus(.10,1.) if t%2==0 else n; s=np.clip((7.5+2.2*n-r)/2,0,1)*np.clip((6-np.abs(J-7))/2,0,1); T=np.maximum(T,s*(.85+.15*w)); D=np.maximum(D,s*.9); v[1]+=s*.35; v[0]+=s*halus(.08,.10)
        g=(np.roll(v[2],-1,1)-np.roll(v[2],1,1)-np.roll(v[1],-1,2)+np.roll(v[1],1,2))*.5,(np.roll(v[0],-1,2)-np.roll(v[0],1,2)-np.roll(v[2],-1,0)+np.roll(v[2],1,0))*.5,(np.roll(v[1],-1,0)-np.roll(v[1],1,0)-np.roll(v[0],-1,1)+np.roll(v[0],1,1))*.5
        m=np.sqrt(g[0]**2+g[1]**2+g[2]**2)+1e-5; N=grad(m); l=np.sqrt(N[0]**2+N[1]**2+N[2]**2)+1e-4; N=[q/l for q in N]; e=.32 if jenis=='api' else .22
        v[0]+=dt*e*(N[1]*g[2]-N[2]*g[1]); v[1]+=dt*(e*(N[2]*g[0]-N[0]*g[2])+(.30*T if jenis=='api' else .055*T-.004*D)); v[2]+=dt*e*(N[0]*g[1]-N[1]*g[0])
        redam=np.clip((NY-6-J)/8,0,1)*np.clip((J+1)/3,0,1); v=[q*redam*.995 for q in v]; v=proy(v); u=v; v=[maju(q,*u,dt,False) for q in u]; T=maju(T,*u,dt,True); D=maju(D,*u,dt,True)
        if jenis=='api': T=np.clip(T-.020-.030*(1-np.clip(T,0,1))**2,0,1.3)*np.clip((NY-4-J)/14,0,1); D=np.clip(D*.972-.002,0,1.3)
        else: T*=.962; D=np.clip(D*.990-.0012,0,1.5)
    if f<lewat: continue
    if jenis=='api':
        e=np.clip(T-.10,0,2)**1.5; em=(e.sum(2))*.13; so=1-np.exp(-(np.clip(D-.05,0,2)*(T<.35)).sum(2)*.10); pj=np.clip(T,0,1).max(2); R.append((1-np.exp(-em*1.15),pj,so))
    else:
        k=.34; dn=np.clip(D-.02,0,2); od=lambda a,ax:(np.flip(np.cumsum(np.flip(a,ax),ax),ax)-a); atas=od(dn,1); 
        # cahaya miring kiri-atas-depan: geser lapis per lapis
        q=dn.copy(); L=np.zeros(S,F)
        for j in range(NY-2,-1,-1): L[:,j]=.90*np.roll(np.roll(L[:,j+1]+dn[:,j+1],1,0) ,-0,1); 
        sh=.72*np.exp(-L*.30)+.28*np.exp(-atas*.08); dep=np.exp(-od(dn,2)*k); a=1-np.exp(-dn*k); al=1-np.exp(-dn.sum(2)*k); li=(sh*a*dep).sum(2)/np.maximum(al,1e-3); R.append((li,al,al*0))
    if f%12==0: print(jenis,seed,f,round(time.time()-t0,1),flush=True)
A=[np.stack([r[i] for r in R]) for i in range(3)]
if jenis=='api':
    n=32; c=nb-n
    for i in range(c):
        w=(i+.5)/c
        for q in A: q[i]=q[i]*w+q[n+i]*(1-w)
    A=[q[:n] for q in A]; kol,TW,TH=8,96,192
else: n,kol,TW,TH=48,8,128,128
o=Image.new('RGB',(kol*TW,(n//kol)*TH))
for i in range(n):
    im=np.stack([np.clip(q[i],0,1) for q in A],-1); im=np.flip(im.transpose(1,0,2),0); ed=np.minimum(1,np.minimum(np.arange(im.shape[1]),np.arange(im.shape[1])[::-1])/5)[None,:,None]; ey=np.minimum(1,np.minimum(np.arange(im.shape[0]),np.arange(im.shape[0])[::-1])/(5 if jenis!='api' else 3))[:,None,None]
    im=im*ed*ey if jenis=='api' else np.stack([im[...,0],im[...,1]*(ed*ey)[...,0],im[...,2]],-1); o.paste(Image.fromarray((im*255).astype(np.uint8)).resize((TW,TH),Image.LANCZOS),((i%kol)*TW,(i//kol)*TH))
o.save(out); print('jadi',out,o.size,round(time.time()-t0,1))
