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
    a=a+(a-blur(a,1.4))*.45; return np.clip(a,0,1)
def simpan(n,a): Image.fromarray((a*255).astype('uint8')).save(f'{O}/{n}_polos.png')
f=lambda n:glob.glob(f'{M}/{n}_*.png')[0]
# Eps 1: negeri pecah di belakang, Kai dipotong dari latar kampung
p=Image.open(f'{M}/buka_{sys.argv[3] if len(sys.argv)>3 else 90}.webp').convert('RGB').resize((W,H),Image.LANCZOS); B=np.asarray(p,np.float32)/255
B=warna(B,1.18,1.25,(.004,.008,.02),(1.08,1.02,.92),1.15); y=B@np.array([.3,.6,.1],np.float32); kn=np.clip((np.minimum(B[...,0],B[...,1])-B[...,2]-.28)*3,0,1)*ss(.6,.8,y); G=blur((kn[...,None]*np.array([1,.72,.25],np.float32)),14)+blur((kn[...,None]*np.array([1,.5,.15],np.float32)),50); B=1-(1-B)*(1-np.clip(G*.9,0,1))
k,e=muat(f('e1_kai')),muat(f('e1_kosong')); d=np.abs(k-e).max(2); m=(d>.035).astype(np.uint8)
from scipy import ndimage as nd
m=nd.binary_closing(m,iterations=5); lab,n=nd.label(nd.binary_opening(m,iterations=3)); big=np.argmax(np.bincount(lab.ravel())[1:])+1; m=nd.binary_fill_holes(nd.binary_closing(lab==big,iterations=6))
np.save(f'{O}/_topeng.npy',m); a=blur(np.repeat(m[...,None].astype(np.float32),3,2),1.3)[...,:1]; a=np.clip((a-.45)/.5,0,1)
K=warna(k,1.05,1.9,(.004,.01,.03),(1,1,1.08),1.06); s=1.0; tepi=np.clip(a-blur(np.repeat(a,3,2),7)[...,:1],0,1)*a; K=np.clip(K+tepi*np.array([1.9,1.3,.55],np.float32),0,1)
def geser(z,dy): q=np.zeros_like(z); q[dy:]=z[:H-dy] if dy else z; return q
DY=60; A_,K_=geser(a,DY),geser(K,DY); A_=A_*(1-ss(1330,1560,Y))[...,None]; simpan('eps1',akhir(B*(1-A_)+K_*A_,(.012,.03,.06)))
simpan('eps2',akhir(warna(muat(f('e2')),1.05,1.05,(.006,0,.006),(1.05,.98,.9)),(.07,.005,.01)))
simpan('eps3',akhir(warna(muat(f('e3')),1.08,1.0,(0,.003,.014),(1.05,1,.9)),(.01,.018,.05)))
simpan('eps4',akhir(warna(muat(f('e4')),1.12,.86,(.005,.002,.016),(1.06,.98,.95),1.18),(.03,.015,.06)))
simpan('eps5',akhir(warna(muat(f('e5')),1.1,1.15,(.004,.002,.016),(1.06,1,.92)),(.02,.01,.045)))
simpan('eps6',akhir(warna(muat(f('e6')),.52,.95,(.004,.007,.013),(.96,1,1.05),1.15),(.02,.026,.035)))
