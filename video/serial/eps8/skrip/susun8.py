"""Episode 8 'Satu Gerobak': menyusun bidikan dari waktu VO. Keluaran: eps8.json dan sfx.json."""
import json,math,os
D=os.path.dirname(os.path.abspath(__file__)); R=D+'/../..'
TL=json.load(open(D+'/timeline_eps8.json')); J=json.load(open(D+'/jangkar8.json'))
E6=json.load(open(R+'/eps6/eps6.json'))['tokoh']
T={k:E6[k] for k in ('kai','mika','kenshin','ayah','ibu','penjaga','b1','b2','b3','b4','b5','b6','b7')}
T['kyui']=E6['kakak']
T['lotte']=dict(nama='Lotte',unsur='angin',senjata=None,mata='#5a6a4a',rambut=dict(gaya='sanggulRendah',w='#8a4a2a',t='#c07a48',dahi=8),gaya='buruhWanitaTempa',badan=dict(jenis='mantel',w='#4e5a4a',w2='#6a5a48',w3='#a89a70'),cewek=1,besar=1.02,kacamata='#3a2c20',rinci=1,gayaPenuh=1,polos=1,proporsi=dict(t=.96,kp=.92,l=.9,d=.94,lg=.86,kk=1,pg=-.08,dd=.02,ot=.4,ph=.2,bd=.9,fg=.9))
T['kroll']=dict(nama='Kroll',unsur='angin',senjata=None,mata='#8a2a20',jenisMata='tajam',rambut=dict(gaya='samping',w='#141012',t='#3a3038',dahi=16),gaya='ottoTempa',badan=dict(jenis='mantel',w='#46141c',w2='#c0a060',w3='#1a0c10'),kacamata='#c0a060',besar=1.18,rinci=1,gayaPenuh=1,polos=1,proporsi=dict(t=1.05,kp=.86,l=.96,d=.96,lg=1.0,kk=1,pg=0,dd=0,ot=.3,ph=.15))
T['jaga']=dict(nama='Pengawal',unsur='kuat',senjata=None,mata='#4a3a2a',rambut=dict(gaya='cepak',w='#2a2422',t='#5a4c44',dahi=14),gaya='buruhPetTempa',badan=dict(jenis='mantel',w='#34323a',w2='#6a6a72',w3='#24222a'),besar=1.22,jenisMata='berani',rinci=1,gayaPenuh=1,polos=1,proporsi=dict(t=1,kp=.80,l=1.15,d=1.1,lg=1.1,kk=1.05,pg=0,dd=.04,ot=.6,ph=.2))
OZ=150
KU={'hx':-8,'hy':62,'cd':.34,'kp':-.06,'pd':.35,'kl':[-34,0],'kr':[26,0],'tr':[-14,74],'th':3.5,'tl':[2,70],'jl':'lemas','jr':'genggam','alis':1,'mata':.7}
TAHAN={**KU,'hy':58,'cd':.3,'tr':[96,88],'th':1.6}
TEGAP={'hx':0,'hy':91.2,'cd':0,'kp':-.02,'kl':[-9,0],'kr':[9,0],'tl':[-8,80],'tr':[-8,80],'zl':12,'zr':12,'jl':'lemas','jr':'lemas','senyum':0}
def at(awal): return next(r for r in TL if r['teks'].startswith(awal))
def m(a): return at(a)['mulai']
def z_(a): return at(a)['selesai']
def W(x,z): return [round(x,2),round(OZ+z,2)]
def ar(a,b): return round(math.degrees(math.atan2(b[0]-a[0],b[1]-a[1])),1)
def kam(t,p,ke,fov,miring=0,gerak='lembut'): return dict(t=round(t,3),p=[p[0],p[1],OZ+p[2]],ke=[ke[0],ke[1],OZ+ke[2]],fov=fov,miring=miring,gerak=gerak)
def lp(x,y,z,w='#ffb060',k=.6): return dict(di=[x,y,OZ+z],w=w,k=k,tanah=1)
def B(j,x,z,arah=0,isi=None,**k): return dict(jenis=j,di=W(x,z),arah=arah,isi=isi or {},**k)
def terbang(j,t0,t1,dari,ke,arah=0,isi=None,busur=.3,salto=0,tinggal=1,**k):
    ab=lambda q:q if isinstance(q,str) else [q[0],q[1],OZ+q[2]]
    return dict(jenis=j,di=[0,0],arah=arah,isi=isi or {},terbang=dict(t0=round(t0,3),t1=round(t1,3),dari=ab(dari),ke=ab(ke),busur=busur,salto=salto,tinggal=tinggal),**k)
def A(nm,tk,x,z,arah,pose='tegak',**k):
    laku=pose if isinstance(pose,list) else [[0,pose]]
    d={**dict(kerja='tegak',nama=nm,di=W(x,z),arah=arah,angin=-10,lari=0,laku=laku),**k}
    if tk: d['tokoh']=tk
    return d
def mulut(sp,a,b):
    L=[]
    for r in TL:
        if r['s']==sp and r['selesai']>a and r['mulai']<b:
            t=max(0,r['mulai']-a); i=0
            while t<min(r['selesai'],b)-a: L.append([round(t,3),(.55,.15,.4,.1)[i%4]]); t+=.11; i+=1
            L.append([round(t,3),0])
    return L
def bicara(o,sp,a,b):
    "sisipkan bingkai mulut ke laku tanpa mengubah pose yang sedang dipakai"
    M=mulut(sp,a,b)
    if not M: return o
    laku=o['laku']; baru=[[q[0],q[1],q[2] if len(q)>2 else 'lembut',{**(q[3] if len(q)>3 else {})}] for q in laku]
    for t,v in M:
        pose=[q for q in laku if q[0]<=t][-1] if any(q[0]<=t for q in laku) else laku[0]
        ub={**(pose[3] if len(pose)>3 else {}),'mulut':v}
        if t>0: baru.append([round(t+.001,3),pose[1],'cepat',ub])
    o['laku']=sorted(baru,key=lambda q:q[0]); return o
def langkah(jarak,durasi,mulai=0,lama=None):
    return dict(pindah=[[0,0],[mulai,0],[mulai+(lama or durasi-mulai),jarak,'lurus']])
SHOT=[]; SFX=[]
def shot(nama,a,b,aktor,kunci,benda=(),jam='malam',sfx=(),lampu=(),kabur=.18,goyang=.05,alam=0,**k):
    "a, b = waktu absolut; semua waktu di dalam bidikan relatif terhadap a"
    d=round(b-a,3); assert d>.5,(nama,a,b)
    for o in aktor:
        sp=o.pop('_bicara',None)
        if sp: bicara(o,sp,a,b)
    SFX.extend((round(a+t,3),n,g) for t,n,g in sfx)
    SHOT.append(dict(nama=f'{len(SHOT):02d}_{nama}',dur=d,mulai=round(a,3),fps=30,wilayah='tempa',jam=jam,kupu=0,burung=0,alam=alam,partikel=k.pop('partikel',0),gerakAnime=1,sepi=1,
        aktor=aktor,benda=list(benda),kamera=dict(goyang=goyang,rendah=.08,kunci=kunci),lampu=list(lampu),kabur=kabur,terang=k.pop('terang',1.15),lihat=[round(d*u,2) for u in (.12,.5,.9)],**k))
def S(o,sp): o['_bicara']=sp; return o

# ================= bagian benda =================
def dinding(z,xs=(-14,-10,-6,6,10,14)): return [B('dindingPabrik',x,z,0,dict(l=4,lampu=i%2)) for i,x in enumerate(xs)]
def obor(*P): return [B('obor',x,z,0,dict(h=2.1)) for x,z in P]
MJ,SK,SP=-1.08,.75,.0375   # gerobak besar: sama dengan Episode 7, penarik berdiri di antara dua gagang
def gerobakKroll(nm='kr'): return [dict(jenis='gerobak',di=[0,0],ikut=nm,maju=MJ,samping=SP,s=SK,arah=180,isi={})]
def tarik(durasi,v=1.9):
    "langkah menarik gerobak; kaki yang menapak bergeser ke BELAKANG, kaki yang diangkat maju; cadensnya ikut laju supaya tidak meluncur"
    daur=min(.8,max(.36,.84/max(v,.1)))
    p={**TEGAP,'cd':.14,'tl':[6,80],'tr':[6,80],'zl':12,'zr':12,'jl':'genggam','jr':'genggam','alis':.8}
    K=(([-22,0],[18,0],89.5),([2,11],[-2,0],91.5),([18,0],[-22,0],89.5),([-2,0],[2,11],91.5))
    return [[round(i*daur/4,3),{**p,'kl':K[i%4][0],'kr':K[i%4][1],'hy':K[i%4][2]},'lurus'] for i in range(int(durasi/(daur/4))+2)]
def krollTarik(x,z,arah,jarak,durasi,**k):
    return A('kr','kroll',x,z,arah,tarik(durasi,jarak/durasi),pindah=[[0,0],[durasi,jarak,'lurus']],tarik={},**k)

# ================= 1. kejar di jalan =================
JL=dinding(-27.5)+dinding(-15.5,(-16,-12,12,16))+obor((-6,-23.6),(2,-23.6),(9,-23.6))
LJ=[lp(-6,2.4,-23,'#ffb060',.8),lp(2,2.4,-23,'#ffb060',.8),lp(0,4,-18,'#8098d0',.5)]
a,b=J['kejar'],m('Eh, itu dia')
d=b-a
shot('jalan',a,b,[krollTarik(-2.5,-21,90,1.5*d,d)],[kam(0,(4.6,2.8,-14.6),(-2.2,1.0,-21.2),48,3),kam(d*.5,(6.8,2.3,-14.8),(1.6,1.0,-21),47,2),kam(d,(10.4,1.9,-15.2),(6.2,1.0,-21),46,2)],gerobakKroll()+JL,lampu=LJ,
     sfx=[(.2,'angin_malam',.3),(.3,'gigi_putar',.4)],partikel=1)
a,b=m('Eh, itu dia'),J['henti']; d=b-a
def lari(nm,tk,x,z,jarak,d,**k):
    o=A(nm,tk,x,z,90,'tegak',**langkah(jarak,d),**k); o['lari']='sprint'; return o
shot('kejar',a,b,[S(lari('m','mika',-2.6,-20.4,4.2*d*.75,d),'mika'),lari('kai','kai',-3.8,-21.8,3.9*d*.75,d),lari('ks','kenshin',-4.7,-20.9,3.4*d*.75,d,sarung=1)],
     [kam(0,(4.2,1.45,-16.4),(-2.8,1.1,-21),48,-5),kam(d,(8.0,1.6,-16.6),(3.4,1.15,-21),48,-3)],JL,lampu=LJ,sfx=[(.15+.28*i,'tapak_geser',.35) for i in range(int(d/.28))],kabur=.25)
a,b=J['henti'],m('Terus, didiemin')-.15; d=b-a; t=m('Jangan, kaki')-a
shot('lutut',a,b,[S(A('ks','kenshin',-.2,-21,90,[[0,'tegak'],[.55,'tegak'],[.95,{**TEGAP,'hy':58,'kl':[-42,0],'kr':[34,0],'cd':.35},'masuk'],[t+.4,{**TEGAP,'hy':58,'kl':[-42,0],'kr':[34,0],'cd':.3}],[t+1.4,TEGAP,'lembut']],sarung=1,pindah=[[0,-.7],[.55,0,'lurus']],seret=[[.55,.95]]),'kenshin'),
     S(A('kai','kai',-1.25,-21.35,ar((-1.25,-21.35),(-.2,-21))),'kai')],
     [kam(0,(2.7,1.15,-18.3),(-.5,.95,-21.1),38,-4),kam(t,(1.9,1.35,-18.1),(-.7,1.15,-21.2),36,-2),kam(d,(1.5,1.4,-18.4),(-.8,1.2,-21.2),32,-2)],JL,lampu=LJ,sfx=[(.9,'kain_gesek',.5)])
a,b=m('Terus, didiemin')-.15,J['gerbang']; d=b-a
shot('rencana',a,b,[S(A('ks','kenshin',-.2,-21,ar((-.2,-21),(-1.25,-21.35)),sarung=1),'kenshin'),S(A('kai','kai',-1.25,-21.35,ar((-1.25,-21.35),(-.2,-21))),'kai'),A('m','mika',-.75,-22.4,0)],
     [kam(0,(.7,1.55,-18.6),(-.8,1.4,-21.4),34,3),kam(m('Ya nggak')-a,(-.3,1.55,-18.4),(-1.1,1.45,-21.4),30,2),kam(d,(-.4,1.6,-18.9),(-1.15,1.5,-21.4),27,2)],JL,lampu=LJ)

# ================= 2. gerbang: Lotte =================
GB=dinding(-30,(-10,-6,-2,2,6,10))+[B('mejaMakan',0,-24.4,0,dict(l=1.5,hidang=0)),B('catatan',-.25,-24.35,0,y=.70,rx=-1.5708),B('tumpuk',2.4,-26,0,dict(n=5)),B('papanKayu',-2.6,-25.6,30)]+obor((-2.2,-26.5),(2.2,-23.6))
LG=[lp(-2,2.4,-25,'#ffb060',.9),lp(2.2,2.4,-23,'#ffa050',.7),lp(0,3,-21,'#8098d0',.35)]
def lotte(pose='tegak'): return S(A('lt','lotte',0,-25.35,0,pose),'lotte')
def kaiG(): return S(A('kai','kai',.15,-23.3,180),'kai')
cuts=[J['gerbang'],m('Paling berat')-.15,m('Dari sini')-.15,m('Cuma dua')-.15,m('Sip, tutup')-.15,J['rumah1']]
for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
    d=b-a
    mk=A('m','mika',1.35,-23.5,ar((1.35,-23.5),(0,-25.35)))
    K=[[kam(0,(3.2,1.9,-21),(0,1.1,-24.6),42,3),kam(d,(2.4,1.75,-21.6),(0,1.2,-24.8),38,2)],
       [kam(0,(1.05,1.55,-22.9),(-.05,1.4,-25.35),34,-3),kam(d,(.85,1.55,-23.2),(-.05,1.45,-25.35),30,-3)],
       [kam(0,(-1.5,1.55,-25.6),(.15,1.35,-23.3),36,4),kam(d,(-1.25,1.55,-25.4),(.15,1.4,-23.3),33,4)],
       [kam(0,(-2.6,1.7,-22),(0,1.2,-24.6),40,-2),kam(d,(-2.0,1.65,-22.4),(0,1.25,-24.9),36,-2)],
       [kam(0,(-.75,1.6,-25.3),(.15,1.5,-23.3),30,5),kam(d,(-.5,1.58,-24.9),(.15,1.55,-23.3),25,6)]][i]
    shot('gerbang%d'%i,a,b,[lotte(),kaiG()]+([mk] if i not in (2,4) else []),K,GB,lampu=LG if i!=4 else [{**l,'k':round(l['k']*.5,2)} for l in LG],sfx=[(.15,'kain_gesek',.35)] if i==0 else [])

# ================= 3. rumah Kai: Kyui dan Ayah =================
RM=[B('ruangRumah',0,90,0,dict(luar='#ffd9a0')),B('mejaMakan',0,89.4,0,dict(l=1.4,hidang=0)),B('daunPintu',3.05,90.07,0)]
LR=[lp(0,2.4,89,'#ffd9a8',.25),lp(-1.6,1.9,88,'#ffe8c0',.18),lp(1.5,2.6,91.5,'#c8d8ff',.15)]
MEJA=(0,.70,89.4)
KY=(1.05,89.85); AY=(-.05,88.55); IB=(-1.7,89.6)
def kyui(pose='tegak'): return S(A('ky','kyui',*KY,ar(KY,AY),pose),'kyui')
def ayah(pose='tegak',**k): return S(A('ay','ayah',*AY,ar(AY,KY),pose,**k),'ayah')
def ibu(): return S(A('ib','ibu',*IB,ar(IB,AY)),'ibu')
def rumah(nama,a,b,aktor,kunci,buku=True,**k):
    shot(nama,a,b,aktor,kunci,RM+([B('bukuSobek',0,89.4,20,y=.70)] if buku else []),jam=k.pop('jam','pagi'),lampu=k.pop('lampu',LR),terang=.66,**k)
a,b=J['rumah1'],m('Udah, makan')-.15; d=b-a
sodor={**TEGAP,'tl':[42,80],'tr':[42,80],'jl':'genggam','jr':'genggam','cd':.12}
ky=A('ky','kyui',1.75,90.35,ar((1.75,90.35),(.62,89.62)),[[0,sodor],[1.5,sodor],[2.2,'tegak','lembut']],**langkah(1.28,d,0,1.3)); ky['lari']='jalan'
tangan=[.44,1.04,89.52]
shot('rumah_taruh',a,b,[S(ky,'kyui'),ayah()],[kam(0,(1.9,2.0,93.2),(.4,1.0,89.4),44,-2),kam(d,(1.5,1.8,92.4),(.15,1.1,89.2),38,-1)],
     RM+[terbang('bukuSobek',1.45,1.95,tangan,list(MEJA),20,busur=.08)],jam='pagi',lampu=LR,terang=.66,sfx=[(.1,'tapak_geser',.3),(1.95,'kain_gesek',.5),(1.97,'dentam',.15)])
cuts=[m('Udah, makan')-.15,m('Tuh kan')-.15,m('Udah waktunya')-.15,J['blokir']]
a,b=cuts[0],cuts[1]; shot_=rumah
rumah('rumah_makan',a,b,[ayah(),kyui()],[kam(0,(.3,1.75,90.8),(-.05,1.55,88.55),34,3),kam(b-a,(.25,1.72,90.55),(-.05,1.6,88.55),31,3)])
a,b=cuts[1],cuts[2]; rumah('rumah_kyui',a,b,[ayah(),kyui()],[kam(0,(-.85,1.8,89.35),(1.05,1.45,89.85),36,-4),kam(b-a,(-.7,1.75,89.4),(1.05,1.5,89.85),32,-4)])
a,b=cuts[2],cuts[3]; d=b-a
tz=z_('Udah waktunya')-a+.1
def ayahT(t0): return ayah([[0,'tegak'],[max(.01,t0),{**TEGAP,'kp':.26},'lembut']])
rumah('rumah_ibu',a,a+tz,[ayah(),kyui(),ibu()],[kam(0,(-.2,1.7,88.9),(-1.7,1.4,89.6),40,2),kam(tz,(-.4,1.65,89.0),(-1.7,1.45,89.6),34,2)])
rumah('rumah_diam',a+tz,b,[ayahT(.15),kyui(),ibu()],[kam(0,(.6,1.72,90.7),(-.05,1.55,88.55),33,4),kam(b-a-tz,(.5,1.68,90.45),(-.05,1.55,88.55),30,4)])

# ================= 4. jalan batu ditutup =================
BL=dinding(-50,(-10,-6,-2,2,6,10))+obor((-5,-47.6),(4,-47.6))
LB=[lp(-5,2.4,-46,'#ffb060',.8),lp(4,2.4,-46,'#ffb060',.8),lp(1,4,-40,'#8098d0',.5)]
def grobakRoti(i,nm):
    return [dict(jenis='gerobak',di=[0,0],ikut=nm,maju=MJ,samping=SP,s=SK,arah=180,isi=dict(buka=1),b=i),dict(jenis='muatRoti',di=[0,0],ikut=nm,maju=MJ,y=.56,s=.88,arah=0,isi={})]
a,b=J['blokir'],m('Woi, minggir')-.15; d=b-a
w=[];g=[]
for i,(tk,x) in enumerate((('b1',2.3),('b5',3.7),('b7',5.1))):
    z0=-39.0-i*.2
    o=A(f'w{i}',tk,x,z0,180,[q for q in tarik(2.0,2.2) if q[0]<1.35+i*.12]+[[1.5+i*.12,{**TEGAP,'jl':'genggam','jr':'genggam'},'lembut']],pindah=[[0,0],[i*.12,0],[1.35+i*.12,3.0,'lurus']],tarik={}); w.append(o); g+=grobakRoti(i+1,f'w{i}')
kr=krollTarik(-5.2,-43.5,90,1.7*d-1.3,d)
shot('blokir',a,b,w+[kr],[kam(0,(-1.6,4.6,-32.5),(2.6,.7,-41.5),52,0),kam(d,(-.8,3.2,-34),(2.6,.9,-42),50,0)],BL+g+gerobakKroll(),lampu=LB,sfx=[(.2,'gigi_putar',.4),(1.9,'dentam',.5)],partikel=1)
XK=-6.5+1.7*d   # posisi Kroll berhenti
def palangDiam():
    w=[];g=[]
    for i,(tk,x) in enumerate((('b1',2.3),('b5',3.7),('b7',5.1))):
        w.append(A(f'w{i}',tk,x,-42.0-i*.2,180,tarik={})); g+=grobakRoti(i+1,f'w{i}')
    return w,g
def grobakDiam(x,z,arah):
    "gerobak Kroll terparkir; (x,z) = posisi penarik"
    a_=math.radians(arah); s,c=math.sin(a_),math.cos(a_)
    return [B('gerobak',x+MJ*s+SP*c,z+MJ*c-SP*s,arah+180,{},s=SK)]
a,b=m('Woi, minggir')-.15,m('Lagi antre')-.15; w,g=palangDiam()
shot('minggir',a,b,w+[S(A('kr','kroll',XK,-43.5,90,[[0,{**TEGAP,'alis':-1,'jl':'genggam','jr':'genggam'}]],tarik={}),'kroll')],[kam(0,(XK+1.5,1.7,-40.4),(XK,1.4,-43.5),36,-8),kam(b-a,(XK+1.3,1.7,-40.8),(XK,1.45,-43.5),33,-8)],BL+g+grobakDiam(XK,-43.5,90),lampu=LB)
a,b=m('Lagi antre')-.15,J['jembatan']; d=b-a; w,g=palangDiam(); tp=z_('Lagi antre')-a+.15
# Kroll tetap memegang gagang: memutar gerobaknya dan menariknya pergi, mencari jalan lain (lanjut ke jembatan)
t0=tp-1.0
P=[(XK,-43.5),(XK+.55,-43.6),(XK+.85,-44.2),(XK+.75,-45.0),(XK+.2,-45.55),(XK-.7,-45.75),(XK-9,-45.75)]
pj=sum(math.dist(P[i],P[i+1]) for i in range(len(P)-1))
jauh=min(pj,1.7*(d-t0))
kr=A('kr','kroll',XK,-43.5,90,[[0,{**TEGAP,'alis':-1,'jl':'genggam','jr':'genggam'}]]+[[round(t0+t,2),p,g] for t,p,g in tarik(d-t0,1.7)],jalur=[W(*q) for q in P],tempuh=[[0,0],[t0,0],[d,jauh,'lurus']],tarik={})
shot('antre',a,b,w+[S(A('m','mika',XK+2.35,-42.6,262),'mika'),kr],[kam(0,(XK+1.0,1.9,-37.2),(XK+.8,1.15,-43.2),40,3),kam(t0,(XK+.9,2.2,-37.0),(XK+.5,1.1,-43.8),44,2),kam(d,(XK-.6,3.3,-36.8),(XK-2.2,.9,-45.4),50,0)],BL+g+gerobakKroll(),lampu=LB,sfx=[(t0+.1,'gerobak_derit',.5),(t0+1.2,'gerobak_derit',.4)])

# ================= 5. jembatan kayu =================
ZJ=60
SG=[B('sungai',0,ZJ,0,dict(l=150,w=6)),B('jembatanKayu',0,ZJ,0,dict(l=9,celah=1.0))]+[B('tumpuk',6.6,ZJ-3.4,20,dict(n=4)),B('papanKayu',-6,ZJ+2.6,60)]+obor((-5.2,ZJ-3.2),(-5.2,ZJ+3.2))+dinding(ZJ-16,(-10,-6,6,10))
PAPAN=B('papanLepas',1.0,ZJ,0,y=.09)
LS=[lp(-4.9,2.4,ZJ-1.9,'#ffb060',.9),lp(5.4,2.8,ZJ+3.6,'#ffb060',.45),lp(0,4.5,ZJ+4,'#8098d0',.6)]
YD=.16
def kabut(x,z,n=26,a_=.1): return dict(jenis='asap',di=W(x,z),y=.05,naik=.0,luas=[3.0,.12,3.0],n=n,umur=7,laju=[0,.03,.08],sebar=.05,ukur=[1.0,2.4],warna='#8fa4c0',alfa=a_)
a,b=J['jembatan'],J['patah']; d=b-a
v=2.2; x0=2.5-v*d
shot('jembatan',a,b,[A('kr','kroll',x0,ZJ,90,tarik(d,v),pindah=[[0,0],[d,v*d,'lurus']],y=YD,tarik={})],
     [kam(0,(4.6,4.8,ZJ+6.6),(-1.4,.7,ZJ),48,-3),kam(d,(4.6,4.2,ZJ+6.2),(1.9,.7,ZJ),46,-2)],gerobakKroll()+SG+[PAPAN],lampu=LS,sfx=[(.2,'gigi_putar',.4),(1.2,'zirah_derit',.25)],semburan=[kabut(0,ZJ+7),kabut(0,ZJ-7)],partikel=1)
for q in SHOT[-1]['benda']:
    if q.get('ikut'): q['y']=YD
GX=2.5+MJ
def gerobakDi(**k):
    return B('gerobak',GX,ZJ,270,k.pop('isi',{}),s=SK,y=YD-.09,rz=.11,**k)
def gerobakNyangkut():
    "roda masuk celah papan: gerobak miring"
    return [gerobakDi()]
a,b=J['patah'],m('Kalian sengaja')-.15; d=b-a
shot('patah',a,b,[A('kr','kroll',2.5,ZJ,90,[[0,{**TEGAP,'cd':.1,'jl':'genggam','jr':'genggam'}],[.5,'kaget','cepat'],[1.4,{**TEGAP,'alis':-1},'lembut']],y=YD,pindah=[[0,0],[.9,0],[1.4,.75,'lurus']],lari='jalan',hadap=[[0,0],[1.4,0],[1.85,180,'lembut']],tarik=dict(sampai=.45)),
     A('ks','kenshin',5.5,ZJ,270,'tegak',sarung=1,pindah=[[0,-.5],[.8,-.5],[1.9,0,'lurus']],lari='jalan')],
     [kam(0,(2.4,2.9,ZJ+5.6),(1.7,.6,ZJ),44,6),kam(1.0,(2.8,2.8,ZJ+5.6),(2.1,.7,ZJ),44,4),kam(d,(-.6,2.8,ZJ+5.8),(3.6,1.0,ZJ),44,-2)],
     SG+[terbang('papanLepas',.15,.7,[1.0,.09,ZJ],[1.15,.02,ZJ+.5],busur=.04,salto=.35)]+gerobakNyangkut(),lampu=LS,sfx=[(.12,'puing_1',.7),(.2,'hantam_lantai',.5),(1.2,'tapak_geser',.35)],guncang=[[.15,.35,.08]],semburan=[kabut(0,ZJ+7),kabut(0,ZJ-7)])
def krollJ(pose='tegak'): return S(A('kr','kroll',3.25,ZJ,270,pose,y=YD),'kroll')
def kaiJ(**k): return S(A('kai','kai',-2.4,ZJ,90,y=YD,**k),'kai')
def ksJ(): return A('ks','kenshin',5.5,ZJ,270,sarung=1)
def gelisah(i):
    "pengawal yang menunggu tetap hidup: ganti kuda-kuda, menimang pipa, menepuk telapak"
    ini={**TEGAP,'hy':86,'kl':[-14,0],'kr':[12,0],'jr':'genggam','alis':-1}
    P=[{**ini,'tr':[20,84]},{**ini,'tr':[62,96],'tl':[40,100],'cd':.08},{**ini,'tr':[34,112],'hx':4,'cd':.04},{**ini,'tr':[16,80],'hx':-4}]
    return [[round(j*.55+.2*(i-1),2) if j else 0,P[(j+2*i)%4],'lembut'] for j in range(14)]
def g(i,x,z,pose='tegak',**k): return A(f'g{i}','jaga',x,ZJ+z,90,gelisah(i) if pose=='tegak' else pose,alat='w_pipa',**k)
def jembat(nama,a,b,aktor,kunci,benda,**k):
    shot(nama,a,b,aktor,kunci,SG+benda,lampu=LS,semburan=[kabut(0,ZJ+7),kabut(0,ZJ-7)]+k.pop('semburan',[]),**k)
a,b=m('Kalian sengaja')-.15,m('Lagian lu')-.15
jembat('sengaja',a,b,[krollJ([[0,{**TEGAP,'alis':-1,'tr':[70,60],'jr':'kepal'}]]),kaiJ(),g(1,4.1,-.75),g(2,4.5,.75)],[kam(0,(1.0,2.55,ZJ+1.25),(3.35,1.45,ZJ),36,7),kam(b-a,(1.25,2.5,ZJ+1.15),(3.35,1.5,ZJ),32,7)],gerobakNyangkut())
a,b=m('Lagian lu')-.15,m('Habisin')-.15
jembat('terlalu',a,b,[krollJ(),kaiJ(pindah=[[0,-1.2],[1.0,0,'lurus']],lari='jalan'),g(1,4.1,-.75),g(2,4.5,.75)],[kam(0,(.2,1.6,ZJ+1.7),(-2.4,1.3,ZJ),34,-3),kam(b-a,(-.4,1.6,ZJ+1.5),(-2.4,1.4,ZJ),30,-3)],gerobakNyangkut(),sfx=[(.2,'tapak_geser',.3)])
a,b=m('Habisin')-.15,J['laga']; d=b-a
jembat('habisi',a,b,[krollJ([[0,{**TEGAP,'alis':-1,'tr':[88,85],'jr':'tunjuk' if False else 'lemas'}]]),g(1,4.0,-.6,pindah=[[0,0],[.35,0],[d,.5,'lurus']],lari='jalan'),g(2,4.4,.6,pindah=[[0,0],[.5,0],[d,.2,'lurus']],lari='jalan'),ksJ()],
       [kam(0,(5.6,2.2,ZJ+4.6),(3.3,1.0,ZJ),42,-5),kam(d,(5.3,2.0,ZJ+4.2),(3.6,1.05,ZJ),40,-5)],gerobakNyangkut(),sfx=[(.4,'zirah_langkah_a',.6),(1.0,'zirah_langkah_b',.6)])
# ---- laga: dua pengawal, lalu tali terpal ditebas ----
a,b=J['laga'],J['peti']; d=b-a
def ks(x,z,arah,laku,**k): return A('ks','kenshin',x,ZJ+z,arah,laku,alat='w_katana',**k)
def percik(x,z,y,t): return dict(jenis='percik',dari=[x,y,OZ+ZJ+z],di=W(x,ZJ+z),y=y,naik=0,luas=[.06,.06,.06],n=60,umur=.4,laju=[0,.8,0],sebar=2.4,ukur=[.006,.018],warna='#ffd890',alfa=.95,terang=2.4,mulai=round(t,3),henti=round(t+.1,3))
def busur(x,z,y,t,rz=.4,w='#bfe4ff'): return dict(jenis='busur',p=[x,y,OZ+ZJ+z],t=round(t,3),warna=w,r=1.35,rx=-1.35,ry=-1.57,rz=rz,a0=-2.2,a1=1.2,lama=.24)
AY_={**TEGAP,'hy':80,'cd':.08,'kl':[-16,0],'kr':[16,0],'tr':[128,80],'jr':'genggam','alis':-1}
PU={**TEGAP,'hy':76,'cd':.35,'kl':[-22,0],'kr':[22,0],'tr':[42,88],'jr':'genggam','alis':-1}
JT={**TEGAP,'hy':80,'cd':-.18,'kp':-.2,'tl':[60,60],'tr':[70,60]}
# Laga cepat: tiap pengawal selalu bergerak (ancang, serang, tangkis, terhuyung, bangkit), Kenshin menangkis, merunduk, lalu membalas.
GD={**TEGAP,'hy':74,'cd':.16,'kp':-.12,'kl':[-30,0],'kr':[26,0],'tl':[34,114],'tr':[20,110],'alis':-1,'jl':'genggam','jr':'genggam'}
jatuh={**TEGAP,'hy':58,'kl':[-44,0],'kr':[36,0],'cd':.35}
def serang(t): return [[t-.24,AY_,'lembut'],[t,PU,'cepat'],[t+.08,PU]]
def huyung(t): return [[t,'condongBelakang','cepat'],[t+.18,'condongBelakang']]
def laku_(*b): return [[0,GD]]+[q for x in b for q in x]
percik_=lambda t,x,z: SHOT[-1]['semburan'].append(percik(x,z,1.35,t))
# babak 1: tangkis g1, merunduk dari g2, balas g2, lalu g1
g1=g(1,4.25,-.8,laku_(serang(.36),[[.75,GD,'lembut']],serang(1.3),huyung(1.68),[[2.1,GD,'lembut']]),pindah=[[0,-.35],[.34,0,'lurus'],[.9,-.2],[1.28,.05,'lurus'],[1.68,.05],[2.0,-.45,'keluar']])
g2=g(2,4.2,.85,laku_([[.4,GD]],serang(.76),huyung(1.08),[[1.6,GD,'lembut']],serang(2.1)),pindah=[[0,-.45],[.72,0,'lurus'],[1.08,0],[1.4,-.5,'keluar'],[2.15,-.1,'lurus']])
s1=2.2
k1=ks(5.5,0,270,[[0,KU],[.2,TAHAN,'cepat'],[.36,'iaiNaik','cepat'],[.52,TAHAN,'lembut'],[.74,'merunduk','cepat'],[.9,'merunduk'],[1.08,'tebasKiri','cepat'],[1.24,TAHAN,'lembut'],[1.46,'iaiRapat','cepat'],[1.68,'iaiSilang','cepat'],[1.9,'iaiSilang'],[2.15,KU,'lembut']],
      pindah=[[0,0],[.9,0],[1.08,.3,'lurus'],[1.5,.1],[1.68,.4,'lurus']])
kr1=krollJ([[0,'kaget'],[.7,{**TEGAP,'alis':-1,'tr':[70,60],'jr':'kepal'},'lembut'],[1.3,'kaget','cepat'],[2.1,'tegak','lembut']])
jembat('laga1',a,a+s1,[k1,g1,g2,kr1],[kam(0,(2.4,3.6,ZJ+5.4),(4.8,.85,ZJ),44,-5),kam(.9,(2.9,3.1,ZJ+4.6),(4.8,.9,ZJ),42,-8),kam(s1,(2.2,3.7,ZJ+5.0),(4.6,.8,ZJ),44,-3)],gerobakNyangkut(),
       sfx=[(.36,'adu_bilah',.9),(.76,'tebas_kilat',.5),(1.08,'hantam_lantai',.5),(1.68,'adu_bilah',.8),(1.72,'hantam_lantai',.45)],guncang=[[.36,.18,.065],[1.08,.22,.075],[1.68,.24,.08]])
percik_(.36,4.9,-.2); percik_(1.08,4.8,.35); percik_(1.68,4.85,-.25)
# babak 2: dua-duanya menyerbu lagi, ditangkis, lalu dijatuhkan satu per satu
g1=g(1,4.15,-.8,laku_(serang(.3),[[.7,GD,'lembut']],serang(1.18),huyung(1.72),[[2.2,jatuh,'masuk']]),pindah=[[0,-.25],[.28,.15,'lurus'],[.7,-.15],[1.15,.2,'lurus'],[1.72,.2],[2.15,-.75,'keluar']])
g2=g(2,4.15,.8,laku_([[.2,GD]],serang(.64),huyung(.98),[[1.8,jatuh,'masuk'],[2.2,jatuh]]),pindah=[[0,-.3],[.6,.1,'lurus'],[.98,.1],[1.45,-.9,'keluar']])
k2=ks(5.5,0,270,[[0,KU],[.16,TAHAN,'cepat'],[.3,'iaiNaik','cepat'],[.46,TAHAN,'lembut'],[.64,'iaiRapat','cepat'],[.82,TAHAN,'cepat'],[.98,'tebasKanan','cepat'],[1.14,TAHAN,'lembut'],[1.36,'merunduk','cepat'],[1.52,TAHAN],[1.72,'bacok1','cepat'],[1.94,'bacok1'],[2.2,KU,'lembut']],
      pindah=[[0,0],[.82,0],[.98,.3,'lurus'],[1.5,.15],[1.72,.45,'lurus']])
jembat('laga2',a+s1,a+4.4,[k2,g1,g2,krollJ([[0,{**TEGAP,'alis':-1}],[.9,'kaget','cepat']])],[kam(0,(2.4,3.6,ZJ-5.4),(4.8,.85,ZJ),44,6),kam(1.0,(2.9,3.0,ZJ-4.6),(4.7,.9,ZJ),42,9),kam(2.2,(2.1,3.7,ZJ-5.0),(4.5,.8,ZJ),44,5)],gerobakNyangkut(),
       sfx=[(.3,'adu_bilah',.9),(.64,'adu_bilah',.6),(.98,'hantam_lantai',.5),(1.72,'tebas_kilat',.7),(1.76,'hantam_lantai',.55)],guncang=[[.3,.18,.065],[.98,.22,.075],[1.72,.28,.085]])
percik_(.3,4.85,-.2); percik_(.64,4.9,.2); percik_(.98,4.75,.3); percik_(1.72,4.8,-.3)
# Kenshin mendatangi gerobak dan menebas tali terpal
tp=2.1
k3=ks(5.5,0,270,[[0,'tegak'],[tp-.5,'tegak'],[tp-.18,{**KU,'hy':66,'cd':.2},'cepat'],[tp,'bacok3','cepat'],[tp+.6,{**KU,'hy':70},'lembut']],pindah=[[0,0],[tp-.35,2.9,'lurus']])
k3['lari']='jalan'
G0=[gerobakDi(hilang=tp+.02),gerobakDi(isi=dict(buka=1),muncul=tp+.021)]
G0+=[B('petiBuku',GX+q,ZJ,0,dict(b=i),y=YD+.46,rz=.11,muncul=tp+.021,**({'hilang':tp+.35} if i==0 else {})) for i,q in enumerate((.3,-.3))]
G0+=[terbang('terpal',tp+.02,tp+.8,[GX,YD+1.15,ZJ],[.4,.02,ZJ-2.4],270,busur=.35,salto=.5,muncul=tp+.02),
     terbang('petiBuku',tp+.35,tp+.8,[GX+.3,YD+.46,ZJ],[2.2,YD,ZJ+.8],30,dict(b=0),busur=.15,salto=.3),B('bukuTumpah',2.5,ZJ+.55,0,dict(n=14),y=YD,muncul=tp+.8)]
a3=a+4.4; 
jembat('tebas_tali',a3,b,[k3,A('kr','kroll',2.9,ZJ-1.0,45,[[0,'tegak'],[tp-.6,'kaget','cepat']],y=YD,pindah=[[0,-.5],[.6,0,'lurus']]),A('g1','jaga',4.6,ZJ-1.15,90,jatuh,alat='w_pipa'),A('g2','jaga',4.3,ZJ+1.1,90,jatuh,alat='w_pipa')],
       [kam(0,(5.0,2.4,ZJ+4.6),(3.4,.9,ZJ),42,-2),kam(tp-.2,(3.4,2.3,ZJ+4.8),(2.25,.9,ZJ),40,-5),kam(b-a3,(3.6,2.7,ZJ+4.2),(2.1,.55,ZJ),40,-3)],G0,
       sfx=[(.15+.34*i,'tapak_geser',.35) for i in range(5)]+[(tp,'tebas_kilat',.8),(tp+.4,'puing_1',.4),(tp+.85,'dentam',.5),(tp+.9,'kain_gesek',.5)])
SHOT[-1]['aktor'][0]['y']=YD; SHOT[-1]['busur']=[busur(1.9,0,1.05,tp-.03)]
TUMPAH=[gerobakDi(isi=dict(buka=1)),B('petiBuku',GX-.3,ZJ,0,dict(b=1),y=YD+.46,rz=.11),B('petiBuku',2.2,ZJ+.8,30,dict(b=0),y=YD),B('bukuTumpah',2.5,ZJ+.55,0,dict(n=14),y=YD),B('terpal',.4,ZJ-2.4,270,y=-.06)]
def ksB(): return S(A('ks','kenshin',2.9,ZJ+.1,270,[[0,{**TEGAP,'kp':.3}],[z_('Lah, bukan')-J['peti'],'tegak','lembut']],y=YD,sarung=1),'kenshin')
a,b=J['peti'],m('Ini sejarah')-.15; d=b-a
jembat('peti',a,b,[ksB(),kaiJ(pindah=[[0,-1.6],[2.0,0,'lurus']],lari='jalan')],[kam(0,(.2,2.6,ZJ+4.2),(2.2,.6,ZJ+.4),40,-4),kam(m('Lah, bukan')-a,(.5,2.2,ZJ+3.8),(2.6,1.0,ZJ+.3),38,-3),kam(d,(.9,1.9,ZJ+3.2),(2.85,1.4,ZJ+.1),34,-2)],TUMPAH,sfx=[(.3,'kain_gesek',.35)])
a,b=m('Ini sejarah')-.15,J['rumah2']
k=S(A('kai','kai',1.55,ZJ+.9,ar((1.55,.9),(2.9,.1)),[[0,{**TEGAP,'kp':.26}],[1.0,'tegak','lembut']],y=YD),'kai')
jembat('sejarah',a,b,[A('ks','kenshin',2.9,ZJ+.1,ar((2.9,.1),(1.55,.9)),y=YD,sarung=1),k],[kam(0,(3.6,1.75,ZJ+2.3),(1.6,1.45,ZJ+.8),34,3),kam(b-a,(3.2,1.7,ZJ+2.1),(1.55,1.55,ZJ+.9),28,4)],TUMPAH)

# ================= 6. rumah Kai: pengakuan =================
LR2=[lp(.4,2.3,89.6,'#ffc890',.22),lp(-1.6,1.9,88,'#ffe0b0',.15),lp(1.5,2.6,91.5,'#a8b8e0',.12)]
cuts=[J['rumah2'],m('Terus, isinya')-.15,m('Alasan')-.15,m('Itu beneran')-.15,m('Separuhnya')-.15,J['kabur']]
tunduk=[[0,{**TEGAP,'kp':.24}],[1.6,'tegak','lembut']]
for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
    d=b-a
    ac=[ayah(tunduk if i==0 else ([[0,{**TEGAP,'kp':.22}]] if i==4 else 'tegak')),kyui()]+([ibu()] if i in (0,2) else [])
    K=[[kam(0,(1.4,1.75,91.5),(-.2,1.35,88.9),38,2),kam(d,(.85,1.7,90.6),(-.05,1.6,88.55),30,3)],
       [kam(0,(-.85,1.75,89.3),(1.05,1.55,89.85),32,-4),kam(d,(-.75,1.73,89.35),(1.05,1.55,89.85),30,-4)],
       [kam(0,(-.5,1.5,91.6),(0,1.2,89.1),38,0),kam(d,(1.2,1.75,90.5),(-.05,1.6,88.55),28,3)],
       [kam(0,(-.45,1.68,89.15),(1.05,1.58,89.85),32,-5),kam(d,(-.35,1.68,89.2),(1.05,1.6,89.85),30,-5)],
       [kam(0,(.8,1.6,90.4),(-.05,1.55,88.55),28,6),kam(d,(.6,1.58,90.0),(-.05,1.6,88.55),25,7)]][i]
    rumah('akui%d'%i,a,b,ac,K,lampu=LR2)

# ================= 7. Kroll kabur, pembeli di perahu =================
ZB=ZJ+6
SB=SG+[PAPAN]+TUMPAH[:0]
def perahu(z,**k): return B('perahu',1.9,z,0,dict(l=3.6),y=-.02,**k)
def pembeli(pose='tegak',**k): return A('pb',None,1.9,ZB,90,pose,siluet='jubah',y=.1,**k)
kab=[kabut(2,ZB,30,.13),kabut(-1,ZB+4,30,.15),kabut(0,ZJ-7)]
KR2=(3.6,ZB)
a,b=J['kabur'],J['perahu']; d=b-a
kr=A('kr','kroll',3.55,ZB-2.5*d,0,'tegak',pindah=[[0,0],[d,2.5*d,'lurus']],pegang=[{'jenis':'catatan','s':.5,'geser':[0,-8,0]}]); kr['lari']='sprint'
shot('kabur',a,b,[kr],[kam(0,(.4,1.9,ZB+.6),(3.9,1.1,ZB-4),40,-6),kam(d,(.2,1.8,ZB+2.6),(3.8,1.1,ZB-.4),40,-4)],TUMPAH+SG+[PAPAN,perahu(ZB)],lampu=LS+[lp(3,2.6,ZB,'#8aa8ff',.15)],semburan=kab,sfx=[(.1+.27*i,'tapak_geser',.4) for i in range(int(d/.27))])
def krB(pose='tegak',**k): return A('kr','kroll',*KR2,270,pose,**k)
a,b=J['perahu'],m('Woi, bayaran')-.15; d=b-a
TG={**TEGAP,'tr':[82,80],'jr':'genggam'}
shot('serah',a,b,[A('kr','kroll',3.15,ZB,270,[[0,TG],[1.2,TG]],pegang=[{'jenis':'catatan','s':.7,'rot':[0,3.1416,0]}]),pembeli([[0,'tegak'],[.4,{**TEGAP,'tr':[78,82]},'lembut'],[1.3,{**TEGAP,'tr':[78,82]}],[1.9,'tegak','lembut']])],
     [kam(0,(3.5,2.0,ZB+6.4),(2.65,1.1,ZB),42,3),kam(d,(3.4,1.9,ZB+5.8),(2.65,1.15,ZB),40,4)],TUMPAH+SG+[PAPAN,perahu(ZB)],lampu=LS+[lp(3.2,2.8,ZB+1.4,'#8aa8ff',.18)],semburan=kab,sfx=[(.85,'kain_gesek',.5)])
def jbt(nama,a,b,aktor,kunci,benda=(),**k):
    shot(nama,a,b,aktor,kunci,TUMPAH+SG+[PAPAN]+list(benda),lampu=LS+[lp(3.2,2.8,ZB+1.4,'#8aa8ff',.2)],semburan=kab,**k)
a,b=m('Woi, bayaran')-.15,m('Lu udah')-.15
jbt('bayar',a,b,[S(krB([[0,{**TEGAP,'tr':[50,70],'jr':'lemas','alis':-.6}]]),'kroll'),pembeli()],[kam(0,(1.9,1.9,ZB+1.5),(3.6,1.55,ZB),38,-6),kam(b-a,(2.1,1.9,ZB+1.35),(3.6,1.6,ZB),34,-6)],[perahu(ZB)])
a,b=m('Lu udah')-.15,m('Woi, halaman')-.15
jbt('dibayar',a,b,[krB(),pembeli()],[kam(0,(5.6,1.5,ZB+2.9),(2.3,1.25,ZB),40,5),kam(b-a,(5.0,1.45,ZB+2.4),(2.1,1.35,ZB),36,6)],[perahu(ZB)],sfx=[(.1,'angin_malam',.35)])
a,b=m('Woi, halaman')-.15,m('Bukan punya')-.15
def kaiR(**k): return A('kai','kai',1.2,ZJ+1.1,0,y=YD,**k)
def mkR(**k): return A('m','mika',-.1,ZJ+1.1,8,y=YD,**k)
kk=S(kaiR(pindah=[[0,-1.0],[.7,0,'lurus']]),'kai'); kk['arah']=0; kk['lari']='sprint'; kk['di']=W(1.2,ZJ+1.1)
jbt('teriak',a,b,[kk,mkR()],[kam(0,(2.3,2.2,ZJ+5.0),(.55,1.15,ZJ+1.1),42,-7),kam(b-a,(2.1,2.1,ZJ+4.6),(.65,1.2,ZJ+1.1),40,-8)],[perahu(ZB)],sfx=[(.1,'tapak_geser',.5)])
a,b=m('Bukan punya')-.15,m('Kak, perahunya')-.15
jbt('mengarang',a,b,[pembeli(),krB()],[kam(0,(4.6,1.6,ZB-3.8),(2.4,1.25,ZB),40,-4),kam(b-a,(4.0,1.6,ZB-3.0),(2.2,1.4,ZB),36,-4)],[perahu(ZB)])
# perahu berangkat
tb=m('Kak, perahunya')-.15; akhirP=J['ketuk']; VP=.55
def berangkat(a,b):
    d=b-a; z0=ZB+VP*(a-tb); z1=ZB+VP*(b-tb)
    return (A('pb',None,1.9,z0,90,'tegak',siluet='jubah',y=.1,jalur=[W(1.9,z0),W(1.9,z1)],tempuh=[[0,0],[d,z1-z0,'lurus']],hadap=[[0,140]]),
            terbang('perahu',0,d,[1.9,-.02,z0],[1.9,-.02,z1],0,dict(l=3.6),busur=0))
a,b=tb,m('Titip salam')-.15; pb,pr=berangkat(a,b)
jbt('jalan_perahu',a,b,[S(mkR(),'mika'),kaiR(),pb],[kam(0,(-1.6,2.3,ZJ-.9),(1.2,1.1,ZB-1.5),44,3),kam(b-a,(-1.2,2.2,ZJ-.6),(1.4,1.1,ZB),40,3)],[pr],sfx=[(.2,'kain_gesek',.3)])
a,b=m('Titip salam')-.15,akhirP; pb,pr=berangkat(a,b)
jbt('salam',a,b,[pb],[kam(0,(6.2,1.9,ZB+5.4),(1.9,1.1,ZB+VP*(a-tb)),40,-3),kam((b-a)*.55,(6.0,2.1,ZB+6.4),(1.9,1.1,ZB+VP*(a-tb)+1.4),40,-3),kam(b-a,(3.2,4.2,ZB-3.2),(1.9,.6,ZB+VP*(b-tb)),42,0)],[pr])

# ================= 8. ketukan dan halaman tertancap =================
LS3=[lp(0,2.4,89.4,'#ffb880',.3),lp(-1.6,1.9,88,'#ffa870',.25),lp(3.9,2.2,90.9,'#ff9860',.3)]
R3=[B('ruangRumah',0,90,0,dict(luar='#ff9a5a')),B('mejaMakan',0,89.4,0,dict(l=1.4,hidang=0)),B('bukuSobek',0,89.4,20,y=.70),B('halamanPisau',3.62,90.7,0,y=.02)]
def pintu(buka=None): return B('daunPintu',3.05,90.07,0,**({'putar':buka,'sumbu':'y'} if buka else {}))
def sore(nama,a,b,aktor,kunci,daun,**k):
    shot(nama,a,b,aktor,kunci,R3+[daun],jam='senja',lampu=LS3,terang=.85,**k)
a,b=J['ketuk'],J['pintu']; d=b-a
ayK=A('ay','ayah',.3,89.9+.4,60,'tegak',hadap=[[0,0],[.85,0],[1.3,30,'lembut']])
sore('ketukan',a,b,[ayK,A('ky','kyui',-1.25,89.9,60,hadap=[[0,20],[1.0,20],[1.4,15,'lembut']])],[kam(0,(1.7,1.75,92.1),(.3,1.4,90.3),40,0),kam(.85,(1.65,1.75,92.1),(.35,1.4,90.3),40,0),kam(d,(.1,1.7,91.4),(3.0,1.2,90.65),40,-2)],pintu(),sfx=[(.7,'dentam',.55),(.98,'dentam',.55),(1.26,'dentam',.6)])
a,b=J['pintu'],at('Kyui, panggil')['mulai']-.15; d=b-a
jalanA=A('ay','ayah',1.0,90.6,90,[[0,'tegak'],[1.75,'tegak'],[2.4,{**TEGAP,'kp':.36},'lembut']],pindah=[[0,0],[1.1,1.35,'lurus']]); jalanA['lari']='jalan'
sore('buka_pintu',a,b,[jalanA],[kam(0,(-.9,1.75,91.9),(2.6,1.2,90.6),40,2),kam(1.8,(.4,2.0,91.5),(3.2,.9,90.65),36,3),kam(d,(1.55,2.35,91.25),(3.62,.15,90.7),30,6)],pintu([[0,0],[1.05,0],[1.7,1.75,'lembut']]),
     sfx=[(.15,'tapak_geser',.35),(.65,'tapak_geser',.35),(1.1,'zirah_derit',.35)])
a,b=at('Kyui, panggil')['mulai']-.15,z_('Kyui, panggil')+.5
def ayP(pose,**k): return A('ay','ayah',2.35,90.6,90,pose,**k)
sore('panggil',a,b,[S(ayP([[0,{**TEGAP,'kp':.1,'alis':-.8}]],hadap=[[0,0],[.25,175,'lembut']]),'ayah')],[kam(0,(.6,1.7,91.0),(2.35,1.65,90.6),32,-5),kam(b-a,(.8,1.7,90.95),(2.35,1.68,90.6),27,-6)],pintu([[0,1.75]]))
a,b=b,J['_akhir']; d=b-a
sore('halaman',a,b,[ayP('tegak',hadap=[[0,175]])],[kam(0,(2.35,2.1,91.1),(3.62,.05,90.7),34,6),kam(d*.75,(2.7,1.45,90.95),(3.62,.03,90.7),30,9),kam(d,(2.72,1.4,90.93),(3.62,.03,90.7),29,9)],pintu([[0,1.75]]),sfx=[(.3,'angin_malam',.3),(d-.9,'dentam',.8)])

# ================= efek dan suara =================
def cari(n): return next(s for s in SHOT if s['nama'].split('_',1)[1]==n)
def v(j,x,z,t,y=None,**k): return dict(jenis=j,di=W(x,z),t=round(t,3),y=y if y is not None else .1 if j=='gelombang' else 1.25,**k) # gelombang selalu di tanah
def debu(x,z,t,n=16,lama=.16,**k): return {**dict(jenis='asap',di=W(x,z),naik=.06,luas=[.22,.03,.22],n=n,umur=.75,laju=[0,.35,0],sebar=.9,ukur=[.10,.42],warna='#9a8878',alfa=.16,mulai=round(t,3),henti=round(t+lama,3)),**k}
def ekor(nm,maju=-.2,**k): return {**dict(jenis='asap',ikut=nm,maju=maju,naik=.05,luas=[.16,.02,.16],n=22,umur=.8,laju=[0,.25,0],sebar=.35,ukur=[.08,.34],warna='#9a8878',alfa=.13),**k}
def serpih(x,z,t,y=.15): return dict(jenis='percik',dari=[x,y,OZ+z],di=W(x,z),y=y,naik=0,luas=[.25,.05,.25],n=46,umur=.7,laju=[0,2.2,0],sebar=1.5,berat=6,ukur=[.010,.030],warna='#8a5a34',alfa=.95,terang=.9,mulai=round(t,3),henti=round(t+.1,3))
def efek(n,vfx=(),sembur=(),**k):
    q=cari(n); q.setdefault('vfx',[]).extend(vfx); q['semburan']=q.get('semburan',[])+list(sembur); q.update(k)
def suara(n,L):
    "ganti semua efek suara satu bidikan"
    global SFX
    q=cari(n); a=q['mulai']; z=a+q['dur']; SFX=[e for e in SFX if not a-1e-3<=e[0]<z-1e-3]+[(round(a+t,3),nm,g) for t,nm,g in L]
def langkah_lari(n,jeda,g,mulai=.08,akhir=None):
    d=cari(n)['dur'] if akhir is None else akhir; return [(round(mulai+jeda*i,3),f'tapak_lari_{i%8+1}',g) for i in range(int((d-mulai)/jeda))]
PT,EM='#6f8cff','#ffc870'
# tarung babak 1: tangkis (bunga api), balas (petir), tebas puncak (petir, gelombang kejut, garis kecepatan)
efek('laga1',[v('kena',4.95,ZJ-.25,.36,1.5,warna=EM,r=.7),v('kena',4.75,ZJ+.45,1.08,1.2,warna=PT,r=.85),v('listrik',4.75,ZJ+.45,1.08,1.2,r=.95),
  v('kena',4.75,ZJ-.45,1.68,1.2,warna=PT,r=1.1),v('listrik',4.75,ZJ-.45,1.68,1.2,r=1.35,lama=.5),v('gelombang',4.8,ZJ-.3,1.68,r=2.4,warna=PT),v('garis',4.8,ZJ-.2,1.66,1.1,warna='#cfdcff',kuat=.7)],
  [debu(5.4,ZJ,.74),debu(5.2,ZJ,1.06,20),debu(4.2,ZJ+.8,1.12),debu(5.1,ZJ,1.66,26),debu(4.2,ZJ-.8,1.74,22)])
cari('laga1')['busur']=[busur(4.95,.1,1.1,1.05,.5,PT),busur(4.9,-.1,1.15,1.64,-.35,PT)]
suara('laga1',[(.02,'hunus_cabut',.5),(.30,'bilah_ayun',.55),(.36,'pedang_pipa',1.0),(.38,'boom_3',.35),(.70,'tongkat_putar',.5),(.76,'wus_cambuk',.6),(1.03,'bilah_katana',.75),(1.08,'pukul_tajam_2',.9),(1.10,'petir_bilah',.55),(1.16,'terpental',.5),(1.42,'bilah_ayun',.5),(1.62,'dahsyat_tebas',.9),(1.68,'pedang_pipa',.7),(1.69,'gelombang_kejut',.8),(1.71,'tajam_petir',.6),(1.74,'boom_2',.55),(1.95,'seret_kaki',.4)])
# tarung babak 2: dua tangkisan beruntun, balas, lalu tebasan penutup
efek('laga2',[v('kena',4.95,ZJ-.25,.3,1.5,warna=EM,r=.7),v('kena',4.95,ZJ+.25,.64,1.3,warna=EM,r=.75),v('kena',4.75,ZJ+.45,.98,1.2,warna=PT,r=.9),v('listrik',4.75,ZJ+.45,.98,1.2,r=1.05),
  v('kena',4.7,ZJ-.45,1.72,1.2,warna=PT,r=1.25),v('listrik',4.7,ZJ-.45,1.72,1.2,r=1.6,lama=.48),v('gelombang',4.75,ZJ-.35,1.72,r=3.0,warna=PT),v('garis',4.75,ZJ-.2,1.70,1.1,warna='#cfdcff',kuat=.85)],
  [debu(5.4,ZJ,.3),debu(4.2,ZJ+.8,1.02,22),debu(5.4,ZJ,1.36),debu(5.0,ZJ,1.70,30),debu(3.9,ZJ-.8,1.85,30)])
cari('laga2')['busur']=[busur(4.95,.1,1.1,.95,.5,PT),busur(4.9,-.1,1.2,1.68,-.45,PT)]
suara('laga2',[(.24,'bilah_ayun',.55),(.30,'pedang_pipa',1.0),(.32,'boom_3',.35),(.60,'tongkat_putar',.45),(.64,'tangkis_berat',.8),(.93,'bilah_katana',.75),(.98,'pukul_tajam_1',.9),(1.0,'petir_bilah',.55),(1.06,'terpental',.5),(1.32,'wus_cambuk',.6),(1.52,'petir_bilah',.4),(1.67,'dahsyat_tebas',1.0),(1.72,'dahsyat_k_tebas',.8),(1.73,'gelombang_kejut',.9),(1.75,'dahsyat_petir_sambar',.5),(1.78,'boom_4',.6),(2.05,'pipa_getar',.45)])
# tali terpal ditebas
efek('tebas_tali',[v('kena',1.95,ZJ+.1,tp,1.05,warna=PT,r=.8),v('listrik',1.95,ZJ+.1,tp,1.05,r=1.2)],[debu(2.2,ZJ+.8,tp+.8,24),ekor('ks')])
suara('tebas_tali',[(.12+.36*i,'langkah_kayu' if i==0 else f'tapak_jalan_{i%4+1}',.4) for i in range(5)]+[(tp-.35,'hunus_kelebat',.5),(tp-.05,'bilah_katana',.9),(tp,'tali_putus',.95),(tp+.03,'petir_bilah',.5),(tp+.55,'buku_tumpah',.9)])
# kejar-kejaran dan gerobak
efek('jalan',[],[ekor('kr',-1.1,alfa=.12)]); efek('kejar',[],[ekor('m'),ekor('kai'),ekor('ks')]); efek('kabur',[],[ekor('kr')]); efek('blokir',[],[ekor('kr',-1.1,alfa=.12)])
suara('jalan',[(.1,'angin_malam',.25)]); suara('kejar',langkah_lari('kejar',.30,.5)+langkah_lari('kejar',.33,.35,.2)+langkah_lari('kejar',.36,.3,.14)+[(.05,'angin_lari',.45),(.9,'napas_lari',.3)])
d=cari('blokir')['dur']; suara('blokir',[(.7,'gerobak_derit',.5),(d-.35,'gerobak_derit',.45),(d-.12,'antre_geser',.4)])
d=cari('antre')['dur']; tp_=z_('Lagi antre')-cari('antre')['mulai']+.15; suara('antre',[(tp_-1.4,'kain_gesek',.4)]+langkah_lari('antre',.36,.4,tp_-.9))
# jembatan: papan patah
efek('patah',[],[serpih(1.0,ZJ,.15),debu(1.0,ZJ,.15,26,.2)])
suara('patah',[(.15,'papan_patah',1.0),(.17,'boom_3',.5),(.30,'pipa_getar',.3),(.45,'renyah_2',.4),(1.15,'tapak_jalan_1',.4),(1.5,'tapak_jalan_2',.4)])
suara('jembatan',[(1.2,'gerobak_derit',.35)]); suara('habisi',[(.05,'naik_tegang',.55),(.4,'besi_langkah0',.45),(.85,'besi_langkah1',.45),(1.25,'genggam_pedang',.5)])
suara('peti',[(.3,'renyah_3',.3),(.9,'kertas_balik',.4)])
# pengakuan, sosok di perahu
suara('akui0',[(.1,'detak_jantung',.35)]); suara('akui4',[(0,'dentum_dalam',.6)])
suara('kabur',langkah_lari('kabur',.27,.55)+[(.1,'napas_lari',.35)]); suara('serah',[(.85,'kertas_balik',.6)])
suara('dibayar',[(.1,'bayangan',.4),(.3,'dentum_dalam',.55)]); suara('teriak',[(.1,'tapak_lari_1',.5),(.35,'tapak_lari_3',.5),(.6,'seret_kaki',.35)]); suara('mengarang',[(0,'bisik_fitnah',.25),(0,'dentum_dalam',.55)])
# ketukan pintu dan halaman tertancap
suara('ketukan',[(.7,'ketuk_pintu',.9),(.98,'ketuk_pintu',.9),(1.26,'ketuk_pintu',1.0),(1.3,'dentum_dalam',.35)])
suara('buka_pintu',[(.15,'tapak_jalan_1',.45),(.65,'tapak_jalan_2',.45),(1.15,'pintu_buka',.75)])
d=cari('halaman')['dur']; suara('halaman',[(.3,'angin_malam',.3),(d-1.9,'naik_tegang',.45),(d-.9,'pisau_tancap',.9),(d-.9,'dentum_dalam',.9)])
# latar suara per lokasi: [mulai, selesai, nama, kuat]
def rentang(a,b): x,y=cari(a),cari(b); return x['mulai'],y['mulai']+y['dur']
LATAR=[(*rentang('jalan','rencana'),'suasana_tempa',.10),(*rentang('jalan','jalan'),'roda_gerobak',.16),(*rentang('gerbang0','gerbang4'),'suasana_tempa',.06),
  (*rentang('blokir','antre'),'suasana_ramai',.07),(*rentang('blokir','blokir'),'roda_gerobak',.16),(*rentang('antre','antre'),'roda_gerobak',.10),(*rentang('jembatan','jembatan'),'roda_gerobak',.13),
  (*rentang('jembatan','sejarah'),'riak_sungai',.09),(*rentang('kabur','salam'),'riak_sungai',.13),(*rentang('akui0','akui4'),'suasana_sepi',.05),(*rentang('ketukan','halaman'),'suasana_sepi',.08)]
json.dump(LATAR,open(D+'/latar8.json','w'))

# ================= susun =================
SHOT.sort(key=lambda s:s['mulai'])
t=0
for i,s in enumerate(SHOT):
    assert abs(s['mulai']-t)<.02,(s['nama'],s['mulai'],t)
    s['nama']=f"{i:02d}_{s['nama'].split('_',1)[1]}"; n=round((t+s['dur'])*30)-round(t*30); s['nbingkai']=n; t+=s['dur']
    for o in s['aktor']:
        o.pop('_bicara',None)
tk={}
for s in SHOT:
    for o in s['aktor']:
        if 'tokoh' in o: tk[o['tokoh']]=T[o['tokoh']]
json.dump(dict(fps=30,kaburGerak=1,mantap=.8,tokoh=tk,bidikan=SHOT),open(D+'/eps8.json','w'),ensure_ascii=False)
json.dump(sorted(SFX),open(D+'/sfx.json','w'))
print(len(SHOT),'bidikan',round(t,2),'dtk',sum(s['nbingkai'] for s in SHOT),'bingkai')
for s in SHOT: print(s['nama'],s['mulai'],s['dur'],end='; ')
