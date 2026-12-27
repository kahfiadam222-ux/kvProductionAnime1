import sys, numpy as np
from PIL import Image, ImageFilter
d, out = sys.argv[1], sys.argv[2]; pilih = [int(q) for q in sys.argv[3].split(',')]; kol = int(sys.argv[4]) if len(sys.argv) > 4 else 3
def baca(p): return np.asarray(Image.open(p)).astype(np.float32)/255
rng=np.random.default_rng(3); G=[]
def bgmake(H,W):
    y=np.linspace(0,1,H)[:,None,None]; c=np.array([.03,.037,.05])*(1-y)+np.array([.085,.088,.095])*y; c=np.broadcast_to(c,(H,W,3)).copy()
    n=Image.fromarray((rng.random((H//24,W//24))*255).astype(np.uint8)).resize((W,H),3); c*= .75+.5*(np.asarray(n)/255.)[...,None]
    f=int(H*.93); c[f:]*=1.5; return c
def smp(im,x,y):
    H,W=im.shape[:2]; return im[np.clip(y,0,H-1).astype(int),np.clip(x,0,W-1).astype(int)]
for i in pilih:
    a=baca(f'{d}/a_{i:03d}.ppm'); b=baca(f'{d}/b_{i:03d}.ppm'); c=baca(f'{d}/c_{i:03d}.ppm'); e=baca(f'{d}/d_{i:03d}.ppm'); H,W=a.shape[:2]
    E=-np.log(np.maximum(1-a[...,0],.002))/1.1; al=a[...,1:2]; m=a[...,2:3]; fire=np.stack([E*1.0,E*.27+E**2*.10,E*.03+E**3*.035],-1)*2.0
    # sinar api yang menerangi uap dan air
    fl=np.asarray(Image.fromarray((np.clip(E/3,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W*.10))).astype(np.float32)/255*3; fl=fl[...,None]*np.array([2.6,1.05,.32])
    bg=bgmake(H,W); bg=bg*(1+fl*1.2)
    Y,X=np.mgrid[0:H,0:W]; nx=c[...,0]*2-1; ny=c[...,1]*2-1; cov=c[...,2:3]; tb=-np.log(np.maximum(1-e[...,0],.004))/5.5; nz=np.sqrt(np.maximum(1-nx**2-ny**2,0.02)); 
    asap=np.array([.05,.045,.042])*(1-m)+np.array([.9,.92,.94])*m; lit=b[...,0:1]*np.array([.20,.26,.36])+b[...,1:2]*(fl*.55+.03)+b[...,2:3]*np.array([.34,.42,.55])+fl*.22+.03
    gas=bg*(1-al)+asap*lit*al+fire
    r=.35*W*.1; ref=smp(gas,X+nx*r*(.3+tb[...]*3),Y-ny*r*(.3+tb*3)); ab=np.exp(-tb[...,None]*np.array([5.5,2.0,1.5])); F=(.02+.98*(1-nz)**5)[...,None]
    ry=2*nz*ny; sky=np.array([.10,.13,.18])*(.35+1.2*np.clip(ry,0,1)[...,None])+np.array([1.5,1.75,2.1])*(np.clip(nx*.45+ny*.75+nz*.42,0,1)**60)[...,None]*2.2+fl*np.clip(-nx*.8+.2,0,1)[...,None]*1.4
    air=ref*ab*(1-F)+sky*(F+.012)+np.array([.012,.03,.036])*(1-ab); bu=np.clip((e[...,1:2]-.18)*1.1,0,.8); putih=np.array([.72,.78,.84])*(.34+.5*np.clip(ny*.6+.5,0,1)[...,None])+fl*.5; air=air*(1-bu)+putih*bu
    s=np.clip(e[...,2:3]*.8,0,1); o=gas*(1-cov)+air*cov; o=o*(1-s)+(putih*1.05+ref*.15)*s
    o=o+np.asarray(Image.fromarray((np.clip(fire/6,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W*.02))).astype(np.float32)/255*6*.16
    o=1-np.exp(-o*1.35); G.append((np.clip(o,0,1)**(1/2.2)*255).astype(np.uint8))
R=[np.concatenate(G[i:i+kol],1) for i in range(0,len(G),kol)]; w=max(r.shape[1] for r in R); R=[np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in R]; Image.fromarray(np.concatenate(R,0)).save(out,quality=92)
