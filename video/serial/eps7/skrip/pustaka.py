import json,math,random
S='/tmp/claude-0/s/171780634141/scratchpad/'; random.seed(7)
exec(open(S+'eps6/tokoh6.py').read().split("tokoh['mika']")[0])
exec(open(S+'eps6/adegan_b.py').read().split("tokoh['jagaLepas']")[1].join(["tokoh['jagaLepas']",""]) if False else '')
src=open(S+'eps6/adegan_b.py').read()
exec("tokoh['jagaLepas']"+src.split("tokoh['jagaLepas']")[1].split('\n')[0])
for n in ('JG=','TJ=','KU=','TURUN='):
    exec(next(l for l in src.splitlines() if l.startswith(n)))
OZ=150
# gedung: (x, z, w, d, h)
G=[(0,0,8,8,7),(0,13,7,7,9),(0,26,10,10,6),(-13,2,7,9,9),(13,4,8,7,5),(-14,15,8,8,6),(13,17,7,8,11),(-13,29,7,7,10),(15,30,8,8,7),(-25,8,8,8,13),(25,14,9,9,12),(-4,42,9,8,12),(12,43,8,8,9),(-20,42,9,9,8),(-12,-12,8,8,8),(12,-11,8,8,10)]
BENDA=[dict(jenis='gedungLaga',di=[x,OZ+z],y=0,arah=0,isi=dict(w=w,d=d,h=h,b=i)) for i,(x,z,w,d,h) in enumerate(G)]

N_=[0]
def orang(n,w,w2,w3,rg,rw,rt,besar,mata='#4a3020',jubah=0,ekor=0,**o):
    "pendekar figuran rancangan baru: tidak meminjam busana, rambut khas, atau senjata dari 16 petarung"
    N_[0]+=1; t=dict(nama=n,unsur='angin',senjata=None,gaya='pendekarTempa',mata=mata,besar=besar,rinci=1,jenisMata='tajam',rambut=dict(gaya=rg,w=rw,t=rt,dahi=12),
           badan=dict(jenis='mantel',w=w,w2=w2,w3=w3,v=N_[0]%4),proporsi=dict(t=.99,kp=.90,l=1.08,d=1.02,lg=1.0,kk=1,pg=0,dd=0,ot=.7,ph=.15),**o)
    tokoh[n]=t
orang('g1','#3a2a22','#b8a078','#1c140f','cepak','#2a2422','#5a4c44',1.20,ekor=4)
orang('g2','#5a5038','#c8b890','#2e281c','acak','#3a2a20','#6a503c',1.08)
orang('g3','#34402c','#a89868','#1a2016','jabrik','#1e1a18','#4a3c30',1.16,jubah=44)
orang('g4','#cfc6b0','#3a3640','#6a6252','gundul','#8a8680','#c0bcb4',1.28,tua=1,ekor=4)
orang('g5','#5a2a20','#c89048','#2a1410','samping','#4a2418','#8a4a2c',1.14)
orang('g6','#26303c','#c8c0ac','#11161e','cepak','#141014','#3a3038',1.12,ekor=2)
orang('g7','#6a3c28','#d8c8a0','#321a10','acak','#6a5030','#a88450',1.04,jubah=40)
orang('kuatGodam','#3a1612','#b03028','#140806','gundul','#8a8680','#c0bcb4',1.66,mata='#c03020',ekor=4)
orang('kuatKapak','#14302c','#3a9a80','#08181a','jabrik','#d8d0c8','#ffffff',1.40,mata='#2e8a80',jubah=50)
orang('kuatPedang','#2c1030','#d0a040','#12060e','samping','#e8e4f0','#ffffff',1.34,mata='#c0902a',jubah=56,ekor=4)
ANAK=['g1','g2','g3','g4','g5','g6','g7']; SENJ=['w_katana','w_katana',None,'w_pipa','w_katana',None,'w_katana','w_palu']
def ragam(a,i):
    a['tokoh']=ANAK[(i*3+1)%7]; q=SENJ[(i*5+2)%8]
    if q: a['alat']=q
    return a
def ar(a,b): return round(math.degrees(math.atan2(b[0]-a[0],b[1]-a[1])),1)
def W(x,z): return [round(x,2),round(OZ+z,2)]
def kai(nama,x,z,y,arah,laku,**k): return dict(kerja='tegak',nama=nama,tokoh='kenshin',di=W(x,z),y=y,arah=arah,angin=-30,lari=0,alat='w_katana',laku=laku,**k)
N=[0]
def jg(nama,x,z,y,ke,laku=None,**k): N[0]+=1; return ragam(dict(kerja='tegak',nama=nama,tokoh='jagaLepas',di=W(x,z),y=y,arah=ar((x,z),ke),angin=-10,lari=0,laku=laku or [[0,JG],[.5+random.random()*.5,{**JG,'tr':[58,96],'cd':.14},'lembut'],[1.2+random.random()*.4,JG,'lembut']],**k),N[0])
def kerumun(atas=True):
    "puluhan penjaga: di jalan antar gedung dan di atap sekitar"
    O=[]; i=0
    for x,z in [(-6,5),(-5.5,8),(-6.5,11),(6,6),(5.8,9.5),(6.6,12.5),(-7,-1),(7,0),(-6,19),(6,20),(-3,-7),(2,-8),(-1,7.6),(1.6,8.4),(-7.4,15),(7.6,16),(5,-6),(-5,-5)]:
        O.append(jg(f's{i}',x+random.uniform(-.4,.4),z+random.uniform(-.4,.4),0,(0,z*.6))); i+=1
    if atas:
        for x,z,y in [(-11,0,9),(-11.4,4,9),(12,3,5),(14.5,6,5),(-12,14,6),(12,16,11),(-2,24,6),(2.6,28,6),(-12,28,10),(14,29,7)]:
            O.append(jg(f'a{i}',x,z,y,(0,8))); i+=1
    return O
def aman(x,z,y,a,jauh):
    "jarak pental terjauh yang tidak membawa badan menembus tepi atap: berhenti di atas atap"
    dx,dz=math.sin(math.radians(a)),math.cos(math.radians(a))
    for gx,gz,w,d,h in G:
        if abs(x-gx)<w/2 and abs(z-gz)<d/2 and abs(h-y)<.1:
            m=0
            while m<jauh-.5:
                px,pz=x-dx*(m+.1),z-dz*(m+.1)
                if abs(px-gx)>w/2-.5 or abs(pz-gz)>d/2-.5: break
                m+=.1
            return .5+m,0
    return jauh,None
def lontar(n,x,z,y,dari,t,jauh=4.5,jatuh=None,**k):
    "penjaga kena tebas lalu terpental dan jatuh dari atap"
    a=ar((x,z),dari); jauh,j2=aman(x,z,y,a,jauh); jt=j2 if j2 is not None else (-(y) if jatuh is None else jatuh)
    N[0]+=1
    return ragam(dict(kerja='tegak',nama=n,tokoh='jagaLepas',di=W(x,z),y=y,arah=a,angin=-10,lari=0,laku=[[0,JG],[max(0,t-.28),{**JG,'tr':[-30,118],'cd':-.08}],[t-.04,TJ,'cepat'],[t+.08,'kaget','cepat'],[t+.5,'kaget'],[t+1.1,'jongkok','masuk']],
                pindah=[[0,0],[t-.3,0],[t-.02,.5,'cepat'],[t+.06,.5],[t+.75,.5-jauh,'keluar']],lompat=[[0,0],[t+.06,0],[t+.3,1.5,'cepat'],[t+.85,jt,'masuk']],**k),N[0])
def tebas_udara(x,z,y,t,a,r=2.2): return dict(jenis='irisan',di=W(x,z),y=0,naik=y,r=r,a=a,t=round(t,3),sampai=round(t+.22,3))
def percik(x,z,y,t,n=70,w='#c8d4ff'): return dict(jenis='percik',dari=[x,y,OZ+z],di=W(x,z),y=y,naik=0,luas=[.08,.08,.08],n=n,umur=.55,laju=[0,.8,0],sebar=3.2,ukur=[.006,.022],warna=w,alfa=.95,terang=2.6,mulai=round(t,3),henti=round(t+.12,3))
CY,UNGU,MERAH,JINGGA='#40c8ff','#8a50ff','#ff2a4a','#ff9020'
def busur(x,z,y,t,warna=UNGU,r=2.0,rx=-1.45,ry=0,rz=0,a0=-2.6,a1=1.6,lama=.28): return dict(jenis='busur',p=[x,y,OZ+z],t=round(t,3),warna=warna,r=r,rx=rx,ry=ry,rz=rz,a0=a0,a1=a1,lama=lama)
def gema(warna,jendela=None,n=3,jeda=.05,kuat=.6): return dict(warna=warna,jendela=jendela or [[0,99]],n=n,jeda=jeda,kuat=kuat)
def hentak(x,z,y,t,r=2.0,warna=UNGU,n=46): return dict(jenis='hentak',p=[x,y,OZ+z],t=round(t,3),r=r,warna=warna,n=n)
def gesek(x0,x1,z,y,t0,t1,warna='#ffd080'):
    "percikan dan debu menyusuri lintasan kaki atau bilah yang terseret"
    O=[]
    for k in range(7):
        u=k/6; t=t0+(t1-t0)*u; x=x0+(x1-x0)*u
        O+=[percik(x,z,y+.06,t,45,warna),debu(x,z,y,t,30)]
    return O
def debu(x,z,y,t,n=60): return dict(jenis='asap',di=W(x,z),y=y,naik=.05,luas=[.5,.05,.5],n=n,umur=.9,laju=[0,.5,0],sebar=1.6,ukur=[.2,.9],warna='#8a8480',alfa=.4,mulai=round(t,3),henti=round(t+.14,3))
def petir(a,b,t0,t1): return dict(dari=[a[0],a[1],OZ+a[2]],ke=[b[0],b[1],OZ+b[2]],tebal=.022,warna='#a8b4ff',kuat=2.4,cabang=4,jendela=[[t0,t1,2]])
def kam(t,p,ke,fov,mr=0,naik=1.1,gerak='lembut'):
    k=dict(t=t,p=[p[0],p[1],OZ+p[2]],fov=fov,miring=mr,gerak=gerak)
    if isinstance(ke,str): k.update(ke=ke,naik=naik)
    else: k.update(ke=[ke[0],ke[1],OZ+ke[2]])
    return k
SHOT=[]; SFX=[]
def shot(nama,dur,aktor,kunci,guncang=(),semburan=(),kilat=(),sfx=(),goyang=.12,**k):
    t0=sum(s['dur'] for s in SHOT)
    SFX.extend((round(t0+t,3),n,g) for t,n,g in sfx)
    SHOT.append(dict(nama=nama,dur=dur,fps=30,wilayah='tempa',jam='malam',kupu=0,burung=0,alam=0,partikel=0,gerakAnime=1,aktor=aktor,benda=BENDA,
        kamera=dict(goyang=goyang,rendah=.08,kunci=kunci),guncang=list(guncang),semburan=[q for q in semburan if q['jenis'] not in('busur','hentak')],busur=[q for q in semburan if q['jenis']=='busur'],hentak=[q for q in semburan if q['jenis']=='hentak'],kilat=list(kilat),sepi=[[0,OZ+15,60]],kabur=.35,terang=1.15,lihat=[round(dur*u,2) for u in (.1,.4,.65,.92)],**k))
def lw_(n,tk,x,z,y,arah,laku,**k): return dict(kerja='tegak',nama=n,tokoh=tk,di=W(x,z),y=y,arah=arah,angin=-10,lari=0,laku=laku,**k)
