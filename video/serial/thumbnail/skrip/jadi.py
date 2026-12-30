"""Rakit thumbnail: warna, cahaya, judul. python3 jadi.py folder_masuk folder_keluar"""
import sys,os,glob,json,base64,numpy as np
from PIL import Image,ImageFilter
M,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); W,H=1080,1920
def muat(f): return np.asarray(Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS),np.float32)/255
blur=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
Y,X=np.mgrid[0:H,0:W].astype(np.float32); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def warna(a,sat=1,gain=1,bay=(0,0,0),tr=(1,1,1),kon=1.12):
    c=a**2.2*gain; l=(c@np.array([.2126,.7152,.0722],np.float32))[...,None]; c=l+(c-l)*sat
    k=ss(.12,.8,l); c=c*(1+(np.array(tr,np.float32)-1)*k)+np.array(bay,np.float32)*np.maximum(0,1-l)**5; c=np.clip(c,0,1.4)**(1/2.2)
    return np.clip(.42+(c-.42)*kon,0,1)
def akhir(a,gelap,v=.45):
    g=blur(np.clip(a-.72,0,1)*2.2,26); a=1-(1-a)*(1-g*.35)                      # pendar lembut
    d=ss(1000,1560,Y)[...,None]*.86; a=a*(1-d)+np.array(gelap,np.float32)*d       # dasar gelap untuk judul
    r=np.hypot((X-W/2)/(W*.78),(Y-H*.42)/(H*.66)); a=a*(1-v*ss(.55,1.15,r))[...,None]
    a=a+(a-blur(a,1.1))*.18; return np.clip(a,0,1)
def simpan(n,a): Image.fromarray((a*255).astype('uint8')).save(f'{O}/{n}_polos.png')
def tangan(a):
    """ibu jari dan pangkal telapak sosok menutup tepi kiri-kanan halaman; letaknya dicari dari kertas yang menyala"""
    from PIL import ImageDraw
    k=(a[...,0]>.42)&(a[...,1]>.36)&(Y>700)&(Y<1150)&(np.abs(X-W/2)<230); import scipy.ndimage as nd
    lab,_=nd.label(nd.binary_opening(k,iterations=4)); q=np.argmax(np.bincount(lab.ravel())[1:])+1; yy,xx=np.nonzero(lab==q); x0,x1,y0,y1=np.percentile(xx,1),np.percentile(xx,99),yy.min(),yy.max(); print('kertas',x0,x1,y0,y1)
    S=2; M_=Image.new('L',(W*S,H*S)); N=Image.new('L',(W*S,H*S)); KT=nd.gaussian_filter(nd.binary_fill_holes(nd.binary_closing(lab==q,iterations=6)).astype(np.float32),1.0)[...,None]; a=a*(1-KT)+np.clip(a*np.array([1.34,1.10,.72],np.float32),0,1)*KT; a=a*(1-.5*((1-ss(150,330,X))*(1-ss(900,1150,Y)))[...,None]); d,e=ImageDraw.Draw(M_),ImageDraw.Draw(N); yc=y0+(y1-y0)*.66
    for s,x in((1,x0),(-1,x1)):
        P=lambda u,v:((x+s*u)*S,(yc+v)*S)
        def ruas(D_,p,q,r0,r1):
            for t in np.linspace(0,1,40): u,v,rr=p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,r0+(r1-r0)*t; c=P(u,v); D_.ellipse([c[0]-rr*S,c[1]-rr*S,c[0]+rr*S,c[1]+rr*S],fill=255)
        ruas(d,(-34,44),(-4,16),30,21); ruas(d,(-4,16),(34,-10),20,14)                  # pangkal lalu ibu jari di muka kertas
        for i in range(4): ruas(d,(-40,-34+i*23),(-4,-46+i*23),13,11)                      # empat jari di balik tepi, ujungnya sedikit terlihat
        ruas(d,(-34,44),(-92,150),30,46)                                                    # pergelangan masuk ke lengan jubah
        ruas(e,(-4,6),(32,-19),4,2)
    m=np.asarray(M_.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)),np.float32)[...,None]/255; n=np.asarray(N.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(4)),np.float32)[...,None]/255
    bay=np.asarray(M_.resize((W,H)).filter(ImageFilter.GaussianBlur(12)),np.float32)[...,None]/255; a=a*(1-.35*bay)
    dalam=np.array([.035,.03,.075],np.float32)+n*np.array([.30,.24,.50],np.float32); return a*(1-m)+dalam*m
f=lambda n:glob.glob(f'{M}/{n}_*.png')[0]
# Eps 1: negeri pecah di belakang, Kai dipotong dari latar kampung
p=Image.open(f'{M}/buka_{sys.argv[3] if len(sys.argv)>3 else 90}.webp').convert('RGB').resize((W,H),Image.LANCZOS); B=np.asarray(p,np.float32)/255
B=warna(B,1.18,1.25,(.004,.008,.02),(1.08,1.02,.92),1.15); y=B@np.array([.3,.6,.1],np.float32); kn=np.clip((np.minimum(B[...,0],B[...,1])-B[...,2]-.28)*3,0,1)*ss(.6,.8,y); G=blur((kn[...,None]*np.array([1,.72,.25],np.float32)),14)+blur((kn[...,None]*np.array([1,.5,.15],np.float32)),50); B=1-(1-B)*(1-np.clip(G*.9,0,1))
k,e=muat(f('e1_kai')),muat(f('e1_kosong')); d=np.abs(k-e).max(2); m=(d>.035).astype(np.uint8)
from scipy import ndimage as nd
m=nd.binary_closing(m,iterations=5); lab,n=nd.label(nd.binary_opening(m,iterations=3)); big=np.argmax(np.bincount(lab.ravel())[1:])+1; m=nd.binary_fill_holes(nd.binary_closing(lab==big,iterations=6))
np.save(f'{O}/_topeng.npy',m); a=blur(np.repeat(m[...,None].astype(np.float32),3,2),1.3)[...,:1]; a=np.clip((a-.45)/.5,0,1)
K=warna(k,.95,.62,(.002,.008,.03),(1.12,.98,.86),1.12); s=1.0; tepi=np.clip(a-blur(np.repeat(a,3,2),9)[...,:1],0,1)*a; K=np.clip(K+tepi*np.array([1.9,1.3,.55],np.float32),0,1)
def geser(z,dy): q=np.zeros_like(z); q[dy:]=z[:H-dy] if dy else z; return q
DY=0; A_,K_=geser(a,DY),geser(K,DY); A_=A_*(1-ss(1330,1560,Y))[...,None]; simpan('eps1',akhir(B*(1-A_)+K_*A_,(.012,.03,.06)))
simpan('eps2',akhir(warna(muat(f('e2')),1.05,1.05,(.006,0,.006),(1.05,.98,.9)),(.07,.005,.01)))
simpan('eps3',akhir(warna(muat(f('e3')),1.08,1.0,(0,.003,.014),(1.05,1,.9)),(.01,.018,.05)))
naikkan=lambda a,n:np.concatenate([a[n:],a[-n:][::-1]])
simpan('eps4',akhir(warna(naikkan(muat(f('e4')),95),1.12,.86,(.005,.002,.016),(1.06,.98,.95),1.18),(.03,.015,.06)))
simpan('eps5',akhir(warna(tangan(muat(f('e5'))),1.1,1.15,(.004,.002,.016),(1.06,1,.92)),(.02,.01,.045)))
simpan('eps6',akhir(warna(muat(f('e6')),.52,.95,(.004,.007,.013),(.96,1,1.05),1.15),(.02,.026,.035)))
