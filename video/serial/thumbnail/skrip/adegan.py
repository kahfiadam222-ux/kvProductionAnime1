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
# 1: Kai dari belakang (dipotong dari latarnya)
K1=kam(JL,(.0,3.3),1.15,[0,.8,0],40)
for q in (1,0): D('e1_'+('kai' if q else 'kosong'),'senja',[A(JL,'kai',0,0,196,('tegap',{'kp':.02}),angin=-34)] if q else [],K1,sepi=1)
# 2: langit merah
D('e2','merah',[A(JL,'kai',.05,0,-10,('tegap',{'alis':.9,'senyum':-.5,'jl':'kepal','jr':'kepal','tl':[-14,40],'tr':[14,40]}),angin=-34)]+[sil(JL,f's{i}',u,v,-u*6,r,t=t) for i,(u,v,r,t) in enumerate([(-1.0,-2.3,'tudung',1.55),(1.15,-2.6,'jubah',1.55),(-2.0,-4.6,'duri',1.9),(2.2,-5.0,'jangkung',1.9)])],
  kam(JL,(-.2,2.45),.72,[.03,1.10,0],41,-3),sepi=1,semburan=[bara(JL,0,-.8,1.2,130),asap(JL,0,-7,.8,(6,1,2),50,'#5a1c14',.3)],lampu=[lampu(JL,-1.3,1.9,-1.0,'#ff5a30',.8),lampu(JL,1.3,1.6,-1.0,'#ff5a30',.7),lampu(JL,-.7,1.4,2.2,'#ffd0b0',.22)])
# 3: kristal emas di bawah bukit
K3=[bara(BK,u,v,.1,70,(1.5,.1,1.2),'#ffd040',(.014,.045)) for u,v in((-.9,.7),(.9,.6),(0,-1.6))]
D('e3','malam',[A(BK,'kai',-.05,0,8,('tegak',{'kp':-.18,'tr':[34,96],'jr':'buka','tl':[-6,70],'alis':.35,'mata':1.05}),angin=-26),sil(BK,'dalang',.85,-1.9,-10,'tudung','#ffcf5a',1.5)],
  kam(BK,(-.2,2.4),.95,[.1,1.13,0],42,2),semburan=K3+[asap(BK,0,-3,.2,(5,.3,2),50,'#4a5080',.2)],lampu=[lampu(BK,.6,.3,.7,'#ffb830',.26),lampu(BK,-1.0,.4,-.5,'#ffb020',.35),lampu(BK,1.0,1.7,-1.2,'#ffc850',.3)],tanpaRumput=[[-196,5,2.2],*bersih(BK)],bersih=bersih(BK))
# 4: Kai + Kenshin, mesin gali
m=ad(e4,'34_t31_kai')
D('e4','senja',[A(BK,'kai',-.44,.1,20,('tegap',{'alis':.7,'senyum':-.3}),angin=-24),A(BK,'kenshin',.44,-.1,-22,('siaga',{'dua':1,'alis':.9,'senyum':-.5}),angin=-24,alat='w_katana')],
  kam(BK,(-.05,3.15),.7,[-.05,1.12,0],42,-2),benda=[dict(jenis=j,di=BK.w(u+(du if j=='lampuMesin' else 0),v+(.9 if j=='lampuMesin' else 0)),arah=BK.a(p),**({'naik':2.05} if j=='lampuMesin' else {'gerak':1})) for u,v,p,du in((.05,-5.0,0,0),(-2.6,-6.0,18,.28),(2.7,-6.0,-18,-.28)) for j in('mesinGali','lampuMesin')],semburan=m['semburan'][:4]+[bara(BK,0,-1.5,.8,90,(3,.8,1.5))],batu=m['batu'],lampu=[lampu(BK,-1.4,1.8,-1,'#ffb060',.7),lampu(BK,1.4,1.8,-1,'#9a80ff',.8)],tanpaRumput=[[-196,5,2.2],*bersih(BK)],bersih=bersih(BK))
# 5: sosok memegang halaman
g=ad(e5,'67_sosok_akhir'); P=Lok(-196,11,.1,1); sob=copy.deepcopy(g['benda'][0]); sob.update(di=P.w(.04,.42),naik=1.17,s=.80,arah=P.a(-8))
D('e5','malam',[sil(P,'dalang',0,0,4,'tudung','#b8a0ff',1.25,'baca',{'tl':[36,112],'tr':[38,110]})],kam(P,(-.1,2.75),.62,[0,1.22,0],42,3),benda=[sob],semburan=g['semburan']+[bara(P,0,-.8,1,140)],batu=g['batu'],
  api=[dict(di=P.w(u,v),naik=.05,s=s,sinar=.25 if i<2 else 0,sinarR=4.5,k=1) for i,(u,v,s) in enumerate([(-1.5,-2.6,.6),(1.6,-2.8,.65),(-.8,-3.4,.6),(.9,-3.3,.6),(-2.8,-3.4,.8),(2.9,-3.6,.8)])],lampu=[lampu(P,-.9,1.2,.9,'#ff8a40',.10),lampu(P,-1.2,2.2,-1,'#8a7aff',.7)],tanpaRumput=g['tanpaRumput'],bersih=g['bersih'])
# 6: Mika dan antrean
KP=Lok(-2.4,32,0,-1)
D('e6','pagi',[A(KP,'mika',-.22,1.6,12,('tegak',{'alis':-.75,'senyum':-.6,'mata':1.05,'kp':-.03}),angin=-14)],kam(KP,(.0,4.05),1.22,[.04,1.12,1.6],41,2),wilayah='tempa',sepi=1,awan=3,
  benda=[dict(jenis='antrean',di=[-3.0,33.6],arah=0,isi=dict(jalur=[[0,0],[-.6,8],[1.6,26],[1.2,120]],n=110,lajur=2,lebar=.7))],semburan=[asap(KP,0,-3,1,(6,1.2,4),50,'#8a9098',.13),bara(KP,0,.6,1.1,40)]+[dict(jenis='asap',di=[x,z],y=y,luas=[.8,.3,.8],n=60,umur=8,laju=[2.4,2.7,.3],sebar=.9,ukur=[1.2,8],warna='#4a484e',alfa=.3) for x,z,y in((-11.4,-37,23),(11.4,-37,23))],lampu=[lampu(KP,-1.2,1.8,.7,'#ff9a50',.32)])
json.dump(dict(tokoh=tokoh,bidikan=B_),open(S+'thumb/t.json','w'),ensure_ascii=False)
