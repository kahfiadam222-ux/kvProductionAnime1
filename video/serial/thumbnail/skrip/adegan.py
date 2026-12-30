import json,math,copy
S='/tmp/claude-0/s/171780634141/scratchpad/'
e5=json.load(open(S+'eps5/serial_eps5.json')); e4=json.load(open(S+'eps5/eps4.json')); e6=json.load(open(S+'eps6/eps6.json')); la=json.load(open(S+'eps5/la.json'))
tokoh={**e5['tokoh'],**e6['tokoh'],'kai':la['tokoh']['kai'],'kenshin':la['tokoh']['kenshin']}
ad=lambda e,n:copy.deepcopy(next(a['drone'] for a in e['adegan'] if a.get('drone',{}).get('nama')==n))
class Lok:
    def __init__(s,cx,cz,fx,fz): l=math.hypot(fx,fz); s.C=(cx,cz); s.F=(fx/l,fz/l); s.R=(s.F[1],-s.F[0])
    def w(s,u,v): return [round(s.C[0]+u*s.R[0]+v*s.F[0],3),round(s.C[1]+u*s.R[1]+v*s.F[1],3)]
    def a(s,p): p=math.radians(p); return round(math.degrees(math.atan2(math.sin(p)*s.R[0]+math.cos(p)*s.F[0],math.sin(p)*s.R[1]+math.cos(p)*s.F[1])),1)
def A(L,n,u,v,phi,laku,**k): return dict(kerja='tegak',nama=n,tokoh=n,di=L.w(u,v),arah=L.a(phi),angin=k.pop('angin',-22),laku=[[0,p,'lembut',o] for p,o in [laku]],raut='tenang',**k)
def sil(L,n,u,v,phi,rupa,mata='#ff4a3a',t=1.2,laku='tegap',ub=None): return dict(kerja='tegak',nama=n,di=L.w(u,v),arah=L.a(phi),angin=-20,siluet=dict(rupa=rupa,kabur=.03,aura=.15,tebal=.004,rapi=1,dasar=.1,mata=mata,kMata=1.8,asap=.35,tinggi=t),laku=[[0,laku,'lembut',ub or {}]])
def kam(L,p,h,ke,fov,mr=0):
    q=L.w(*p); e=L.w(ke[0],ke[2]); k=dict(t=0,p=[q[0],0,q[1]],atas=h,fov=fov,ke=[e[0],ke[1],e[1]],keTanah=1)
    if mr:k['miring']=mr
    return dict(goyang=0,rendah=.08,kunci=[k,{**k,'t':3}])
lampu=lambda L,u,y,v,w,k: dict(di=[L.w(u,v)[0],y,L.w(u,v)[1]],w=w,k=k,kedip=0,tanah=1)
bara=lambda L,u,v,y,n,luas=(2,1.2,1.5),w='#ff9a3a',uk=(.006,.018):dict(jenis='percik',di=L.w(u,v),naik=y,luas=list(luas),n=n,umur=2.4,laju=[.3,.7,0],sebar=.4,ukur=list(uk),warna=w,alfa=.95,terang=2.4)
asap=lambda L,u,v,y,luas,n,w,al,uk=(1,2.8):dict(jenis='asap',di=L.w(u,v),naik=y,luas=list(luas),n=n,umur=5,laju=[.3,.05,0],sebar=.2,ukur=list(uk),warna=w,alfa=al)
B_=[]
def D(nama,jam,ak,k,**o): B_.append(dict(dict(nama=nama,jam=jam,kupu=0,burung=0,alam=0,partikel=0,gerakAnime=1,kabur=0,aktor=ak,kamera=k,dur=3,fps=24,lihat=[1.5]),**o))
JL=Lok(1,1,0,1); BK=Lok(-196,5,.1,1)
bersih=lambda L:[[*L.w(0,v),1.6] for v in (0,1,2,3,4)]

TG=lambda **o:('tegap',{'jl':'kepal','jr':'kepal','tl':[-10,34],'tr':[10,34],**o})
RB=dict(tanpaRumput=[[-196,5,3.2],*[[*BK.w(0,v),2.2] for v in(1,2,3,4,5)]],bersih=bersih(BK))
# 1: Kai dari belakang, di bukit tanpa lampu supaya potongannya bersih
K1=kam(BK,(0,3.3),1.2,[0,.98,0],41)
for q in (1,0): D('e1_'+('kai' if q else 'kosong'),'siang',[A(BK,'kai',0,0,180,TG(),angin=-34)] if q else [],K1,sepi=1,**RB)
# 2: langit merah, simetris
D('e2','merah',[A(JL,'kai',0,0,0,TG(alis=.9,senyum=-.5),angin=-30)]+[sil(JL,f's{i}',u,v,-u*8,r,t=t) for i,(u,v,r,t) in enumerate([(-.86,-2.7,'tudung',1.6),(.86,-2.7,'tudung',1.6)])],
  kam(JL,(0,2.55),.85,[0,1.10,0],41),sepi=1,semburan=[bara(JL,0,-1.2,1.4,120,(2.4,1.2,.8)),asap(JL,0,-7,.8,(6,1,2),50,'#5a1c14',.3)],lampu=[lampu(JL,-1.2,1.8,-1.0,'#ff5a30',.7),lampu(JL,1.2,1.8,-1.0,'#ff5a30',.7),lampu(JL,-.5,1.5,2.3,'#ffd0b0',.18)])
# 3: cahaya emas dari tanah
D('e3','malam',[A(BK,'kai',-.20,0,10,TG(alis=.4,kp=-.08,mata=1.05),angin=-26),sil(BK,'dalang',.66,-2.1,-14,'tudung','#ffcf5a',1.6)],
  kam(BK,(0,2.55),.95,[0,1.10,0],41),semburan=[bara(BK,u,v,.1,60,(.6,.1,.9),'#ffd040',(.010,.03)) for u,v in((-1.35,-.6),(1.2,-.5),(.3,-2.0))]+[asap(BK,0,-3,.2,(5,.3,2),50,'#4a5080',.2)],lampu=[lampu(BK,.35,.25,.9,'#ffb830',.15),lampu(BK,-1.1,.5,-.6,'#ffb020',.5),lampu(BK,.75,1.0,-.9,'#ffc850',.4)],**RB)
# 4: Kai dan Kenshin
D('e4','senja',[A(BK,'kai',-.40,0,14,TG(alis=.8,senyum=-.3),angin=-24),A(BK,'kenshin',.41,0,-16,('siaga',{'dua':1,'alis':.9,'senyum':-.5}),angin=-24,alat='w_katana')],
  kam(BK,(0,3.25),.78,[0,1.15,0],41),benda=[dict(jenis=j,di=BK.w(u+(du if j=='lampuMesin' else 0),v+(.9 if j=='lampuMesin' else 0)),arah=BK.a(p),**({'naik':2.05} if j=='lampuMesin' else {'gerak':1})) for u,v,p,du in((0,-5.0,0,0),(-2.7,-5.6,18,.28),(2.7,-5.6,-18,-.28)) for j in('mesinGali','lampuMesin')],
  semburan=[bara(BK,0,-1.5,.9,90,(2.6,.8,1.2))]+[asap(BK,u,-6,2.4,(.3,.2,.3),26,'#3a3438',.4,(.3,1.4)) for u in(-2.7,0,2.7)],lampu=[lampu(BK,-1.4,1.8,-1,'#ffb060',.6),lampu(BK,1.4,1.8,-1,'#9a80ff',.7)],**RB)
# 5: sosok memegang halaman
g=ad(e5,'67_sosok_akhir'); P=Lok(-196,11,.1,1); sob=copy.deepcopy(g['benda'][0]); sob.update(di=P.w(0,.42),naik=1.14,s=.80,arah=P.a(0))
D('e5','malam',[sil(P,'dalang',0,0,0,'tudung','#b8a0ff',1.25,'baca',{'tl':[36,112],'tr':[38,110]})],kam(P,(0,2.75),.8,[0,1.16,0],42),benda=[sob],semburan=g['semburan']+[bara(P,0,-.8,1,120,(2.2,1.2,.8))],batu=g['batu'],
  api=[dict(di=P.w(u,-2.6-.5*(abs(u)<1)),naik=.05,s=s,sinar=.25 if abs(u)>1 else 0,sinarR=4.5,k=1) for u,s in((-1.5,.62),(1.5,.62),(-.75,.55),(.75,.55),(-2.6,.75),(2.6,.75))],lampu=[lampu(P,-1.0,2.2,-1,'#8a7aff',.28),lampu(P,1.0,2.2,-1,'#8a7aff',.45)],tanpaRumput=g['tanpaRumput'],bersih=g['bersih'])
# 6: Mika dan antrean
KP=Lok(-2.4,32,0,-1)
D('e6','pagi',[A(KP,'mika',-.29,1.6,14,TG(alis=-.75,senyum=-.6,mata=1.05,kp=-.03),angin=-10)],kam(KP,(0,4.2),1.2,[0,1.10,1.6],41),wilayah='tempa',sepi=1,awan=3,
  benda=[dict(jenis='antrean',di=[-3.15,33.6],arah=0,isi=dict(jalur=[[0,0],[-.35,8],[1.2,26],[1.0,120]],n=110,lajur=2,lebar=.62))],semburan=[asap(KP,0,-3,1,(6,1.2,4),50,'#8a9098',.13)]+[dict(jenis='asap',di=[x,z],y=y,luas=[.8,.3,.8],n=60,umur=8,laju=[2.4,2.7,.3],sebar=.9,ukur=[1.2,8],warna='#4a484e',alfa=.3) for x,z,y in((-11.4,-37,23),(11.4,-37,23))],lampu=[lampu(KP,-1.2,1.8,.7,'#ff9a50',.34)])
json.dump(dict(tokoh=tokoh,bidikan=B_),open(S+'thumb/t.json','w'),ensure_ascii=False)
