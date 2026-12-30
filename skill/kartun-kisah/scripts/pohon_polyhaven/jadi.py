import sys,time; from pohon import *; from PIL import ImageDraw,ImageFilter; from scipy.spatial import cKDTree
rng=np.random.default_rng(5)
def kelompok(X,k,it=6):
    c=X[rng.choice(len(X),k,False)]
    for _ in range(it):
        _,j=cKDTree(c).query(X); n=np.bincount(j,minlength=k); m=np.stack([np.bincount(j,X[:,q],k) for q in range(3)],1); c=np.where(n[:,None]>0,m/np.maximum(n,1)[:,None],c)
    _,j=cKDTree(c).query(X); return c,j
def gumpal(p,cen,r,px=512):
    """Lukis daun asli di sekitar cen (jari-jari r) dari samping ke satu petak tekstur beralfa."""
    P,uv,I=p['P'],p['uv'],p['I']; C=p['C']; jk=np.linalg.norm(C-cen,axis=1)/r; an=np.arctan2(C[:,1]-cen[1],(C-cen)@np.array([1,0,.6])); tp=.74+.16*np.sin(an*3+cen[0]*90)+.10*np.sin(an*7+cen[2]*70); vk=np.floor((C-cen)/(r*.13)).astype(np.int64); hs=np.abs(np.sin(vk@np.array([12.98,78.2,37.7])))*43758.5%1; s=(jk<1)&(hs<.80*np.clip((tp-jk)/.42,0,1)**.7); J=I[s]; T=P[J]-cen; a=rng.uniform(0,6.28); ax=np.array([np.cos(a),0,np.sin(a)]); dz=np.array([-np.sin(a),0,np.cos(a)]); X=(T@ax/r*.5+.5)*px*2; Y=(.5-T[...,1]/r*.5)*px*2; Z=(T@dz).mean(1); G=p['G']; W=G[(uv[J].mean(1)[:,1]%1*(len(G)-1)).astype(int),(uv[J].mean(1)[:,0]%1*(len(G)-1)).astype(int)].astype(float); W*=(.70+.36*np.clip((Z/r+1)/2,0,1))[:,None]*(.82+.24*np.clip(T[...,1].mean(1)/r+.5,0,1))[:,None]
    im=Image.new('RGBA',(px*2,px*2),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in np.argsort(Z): d.polygon([(X[i,q],Y[i,q]) for q in range(3)],fill=(*np.clip(W[i],0,255).astype(int).tolist(),255))
    return im.resize((px,px),Image.LANCZOS)
def lebarkan(im):
    # warna dijalarkan ke luar tepi supaya tidak ada garis hitam
    a=im; q=im
    for r in(2,4,8,16,40): b=q.filter(ImageFilter.GaussianBlur(r)); B=np.asarray(b,float); A=B[...,3:]/255; c=np.where(A>.004,B[...,:3]/np.maximum(A,.004)*1,0); b=Image.fromarray(np.dstack([np.clip(c,0,255),np.where(A[...,0]>.004,255,0)]).astype(np.uint8),'RGBA'); b.alpha_composite(a); a=b
    k=np.asarray(a).copy(); k[...,3]=np.asarray(im)[...,3]; return Image.fromarray(k)
def pohon(nama,node,keluar,daun_=(),kecil=(),K=(460,140,34),bt=(2600,500,90),px=512,besar=1.25,buang=(),lebat=1.):
    t0=time.time(); B=[p for p in baca(nama,node) if not any(q in p['nama'] for q in buang)]; semua=np.concatenate([p['P'] for p in B]); H=np.ptp(semua[:,1]); lo=semua[:,1].min(); L=[p for p in B if any(q in p['nama'] for q in daun_)]; T=[p for p in B if not any(q in p['nama'] for q in daun_)]
    pk=max(T,key=lambda p:np.ptp(p['P'][:,1])); d=pk['P'][pk['P'][:,1]<lo+.05*H+(pk['P'][:,1].min()-lo)]; pusat=np.array([d[:,0].mean(),lo,d[:,2].mean()])
    for p in B: p['P']=(p['P']-pusat)/H
    if L:
        p=L[0]; p['C']=p['P'][p['I']].mean(1); p['G']=np.asarray(Image.open(p['im']).convert('RGB').resize((1024,1024)).filter(ImageFilter.GaussianBlur(2))); X=p['C'][rng.choice(len(p['C']),min(60000,len(p['C'])),False)]
        c0,j=kelompok(X,K[0]); rr=np.array([np.sqrt(((X[j==i]-c0[i])**2).sum(1).mean()) if (j==i).sum()>3 else 0 for i in range(K[0])]); r0=np.median(rr[rr>0])*1.9
        n=np.array([(np.linalg.norm(X-c,axis=1)<r0).sum() for c in c0]); pil=np.argsort(-n)[:60][rng.permutation(60)[:4]]; at=Image.new('RGBA',(px*2,px*2))
        for i,q in enumerate(pil): at.paste(lebarkan(gumpal(p,c0[q],r0,px)),((i%2)*px,(i//2)*px))
        ct=X.mean(0); jr=X.std(0)*1.6
    for lv in range(3):
        bag=[]
        for p in T:
            kc=any(q in p['nama'] for q in kecil); f=len(p['I']); target=bt[lv]*(.55 if kc else 1)*(1 if len(T)<2 or kc or p is pk or not L else .3)
            if lv==2 and (kc or p is not pk) and L: continue
            P,U,I=batang(p,target,{0:60,1:14}.get(lv,4) if kc else 0); g=Image.open(p['im']).convert('RGB').resize((512,)*2 if lv==0 else (256,)*2 if lv==1 else (64,)*2); gn=Image.open(p['nm']).convert('RGB').resize((512,)*2) if lv==0 else None; bag.append((p['nama'],P,normal(P,I),U,I,g,gn,False))
        if L:
            c,j=kelompok(X,K[lv]); OP,OU,OI,ON=[],[],[],[]; k=0
            for i in range(K[lv]):
                q=X[j==i]
                if len(q)<3: continue
                r=np.sqrt(((q-c[i])**2).sum(1).mean())*1.55*besar; r=np.clip(r,.35*r0,r0*(1.15 if lv==0 else 9)); a=rng.uniform(0,3.14)
                for m in range(3 if lv<2 else 2):
                    e=a+m*(1.05 if lv<2 else 1.57); ax=np.array([np.cos(e),0,np.sin(e)]); up=np.array([0,1.,0]); ti=rng.uniform(-.5,.5); up=up*np.cos(ti)+np.cross(ax,up)*np.sin(ti); s=1 if rng.random()<.5 else -1; pt=rng.integers(4); u0,v0=(pt%2)*.5+.004,(pt//2)*.5+.004; w=.492
                    Q=[c[i]+r*(x*s*ax+y*up) for x,y in((-1,1),(1,1),(1,-1),(-1,-1))]; OP+=Q; OU+=[(u0,v0),(u0+w,v0),(u0+w,v0+w),(u0,v0+w)]; OI+=[(k,k+1,k+2),(k,k+2,k+3)]; k+=4
                    for z in Q: n=.35*(c[i]-ct)/jr+.65*(z-ct)/jr; n[1]+=.25; ON.append(n/np.linalg.norm(n))
            bag.append(('daun',np.array(OP),np.array(ON),np.array(OU),np.array(OI),at.resize((px*2,)*2 if lv==0 else (512,)*2 if lv==1 else (256,)*2),None,True))
        tulis(f'jadi/{keluar}_{lv}.glb',bag,px)
    print(keluar,'tinggi asli',round(H,2),'m',round(time.time()-t0),'dtk',flush=True)
import os; os.makedirs('jadi',exist_ok=True)
J=dict(
 jacaranda=lambda:pohon('jacaranda_tree','LOD0','jacaranda',('leaves',),('branches',),K=(560,170,36),besar=1.75),
 pulau1=lambda:pohon('island_tree_01','LOD0','pulau1',('leaves',),('branches',)),
 pulau2=lambda:pohon('island_tree_02','LOD0','pulau2',('leaves',),('branches',)),
 kuiver1=lambda:pohon('quiver_tree_01','quiver','kuiver1',bt=(5000,1600,420)),
 kuiver2=lambda:pohon('quiver_tree_02','quiver','kuiver2',bt=(6000,1500,300)),
 cemara_a=lambda:pohon('fir_tree_01','_a_','cemara_a',('twig',),('bark','dead'),K=(480,130,34),besar=1.5),
 cemara_b=lambda:pohon('fir_tree_01','_b_','cemara_b',('twig',),('bark','dead'),K=(420,120,30),besar=1.5),
 pinus_a=lambda:pohon('pine_tree_01','_a_','pinus_a',('twig',),('bark','dead'),K=(460,130,34),besar=1.6),
 pinus_b=lambda:pohon('pine_tree_01','_b_','pinus_b',('twig',),('bark','dead'),K=(420,120,30),besar=1.6),
 semakkering=lambda:pohon('searsia_burchellii','large','semakkering',('leaves',),('burchellii',),K=(220,70,20)))
for n in sys.argv[1:]: J[n]()
