import json,sys,math
src=json.load(open('serial_eps5.json')); TK={k:src['tokoh'][k] for k in('kai','kenshin') if k in src['tokoh']}
ang,ox,oz=[float(x) for x in (sys.argv[2:5] or (8.5,-196,2))]; a=math.radians(ang); out=sys.argv[1]
def P(s,l=0): return [round(ox+s*math.sin(a)+l*math.cos(a),3),round(oz+s*math.cos(a)-l*math.sin(a),3)]
def L(s,l,y): x,z=P(s,l); return [x,y,z]
F=1/24; f=lambda n:round(n/24+.0004,4)
def kam(*k,**o):
    K=[]
    for t,s,l,h,s2,l2,h2,fov,m in k: x,z=P(s,l); K.append(dict(t=t,p=[x,0,z],atas=h,fov=fov,naik=1,ke=L(s2,l2,h2),keTanah=1,miring=m))
    return dict(goyang=.3,rendah=.08,kunci=K,**o)
SIL=dict(rupa='pemburu',kabur=.045,aura=.17,tebal=.004,rapi=1,dasar=.1,mata='#ff4a3a',kMata=1.6,asap=.35)
def tokoh(n,s,l=0,**o): return dict(kerja='tegak',nama=n,tokoh=n,di=P(s,l),arah=ang,angin=o.pop('angin',-18),**({'alat':'w_katana'} if n=='kenshin' else {}),**o)
def debu(s,l,t0,t1,n=50,laju=(0,.5,0),sebar=.7,ukur=(.12,.42),alfa=.34,luas=(.35,.05,.35),**o): return dict(jenis='asap',di=P(s,l),naik=.05,luas=list(luas),n=n,umur=.8,laju=list(laju),sebar=sebar,ukur=list(ukur),warna='#cbb592',alfa=alfa,mulai=t0,henti=t1,**o)
def kerikil(s,l,t0,n=40): return dict(jenis='percik',di=P(s,l),naik=.05,luas=[.3,.05,.3],n=n,umur=.6,laju=[0,1.3,0],sebar=1.6,ukur=[.012,.035],warna='#8a7450',alfa=.95,terang=1,mulai=t0,henti=t0+.12,berat=4)
lurus=lambda v,d,s=0:[[0,s],[d+.6,s+v*(d+.6),'lurus']]
MAJU=lambda k:[round(k*math.sin(a),2),.25,round(k*math.cos(a),2)]
A=[]
JAM=sys.argv[5] if len(sys.argv)>5 else 'malam'
NT=[0]
def tapak(v,d,fase=0,g=.8,mulai=0,s0=0):
    # bunyi tapak tepat saat telapak menyentuh tanah (fase 0 dan 0,5), dibulatkan ke gambar yang tampil
    H=[]; k=math.ceil((fase+s0/2.6)*2-1e-6)
    while True:
        t=mulai+((k/2-fase)*2.6-s0)/v; t=math.ceil(t*12-1e-6)/12
        if t>=d-.02: return H
        if t>=0: H.append((round(t,4),f'ai_tapak_lari_{NT[0]%4+1}',round(g*(1 if NT[0]%2 else .88),2))); NT[0]+=1
        k+=1
def bid(nama,dur,sfx=(),**o):
    t=sum(x['drone']['dur'] for x in A); o.setdefault('gerakAnime',1)
    A.append(dict(mulai=round(t,4),potong=1,sfx=[dict(t=q[0],n=q[1],g=q[2]) for q in sfx],gr=GR[o.pop('mode')],drone=dict(nama=nama,jam=o.pop('jam',JAM),kupu=0,burung=0,kabur=o.pop('kabur',.45),dur=round(dur,4),t0=round(t,4),**o)))
V=3.9; W=5.2
GR=dict(M=dict(gr=[1.10,.74,1,0],grB=[.13,.15,.26],grT=[.94,.98,1.08]),N=dict(gr=[1.24,1.04,1,0],grB=[.16,.15,.24],grT=[1.02,1,.98]))

siap={'hx':-4,'hy':74,'cd':.16,'mr':-.08,'pd':.28,'kl':[-28,0],'kr':[24,0],'tl':[4,96],'tr':[38,112],'kp':.04,'alis':.8,'jl':'kepal','jr':'kepal'}
runduk={**siap,'hx':-10,'hy':46,'cd':.52,'kl':[-40,0],'kr':[34,0],'pd':-.35,'tl':[30,110],'tr':[-22,70],'kp':-.12,'alis':1}
jab={**siap,'hx':8,'hy':64,'cd':.26,'kl':[-42,0],'kr':[36,0],'pd':.5,'tr':[84,91],'tl':[-24,96],'alis':1,'mulut':.4}
cros={**siap,'hx':12,'hy':66,'cd':.34,'kl':[-46,0],'kr':[34,0],'pd':-.5,'tl':[86,93],'tr':[-30,92],'alis':1,'mulut':.5}
tahan={**siap,'hx':-8,'hy':62,'cd':.02,'kl':[-24,0],'kr':[38,0],'pd':.1,'tl':[46,136],'tr':[52,142],'alis':1}
uper0={**siap,'hx':-6,'hy':48,'cd':.40,'kl':[-30,0],'kr':[34,0],'pd':-.5,'tr':[-26,40],'tl':[40,112],'alis':1}
uper={**siap,'hx':8,'hy':90,'cd':-.16,'kl':[-24,0],'kr':[14,0],'pd':.55,'tr':[112,158],'tl':[-34,70],'kp':.2,'alis':1,'mulut':.8}
tarik={'hx':-13,'hy':50,'cd':.55,'mr':.08,'pd':-.35,'kl':[-36,0],'kr':[28,0],'tl':[-40,20],'tr':[-34,30],'kp':.25,'alis':1,'jl':'kepal','jr':'kepal'}
putar={'hx':0,'hy':84,'cd':.10,'kl':[34,-46],'kr':[52,-30],'naikR':.3,'tl':[26,118],'tr':[20,112],'pd':-.7,'alis':1,'jl':'kepal','jr':'kepal'}
tdg={'hx':-4,'hy':88,'cd':-.50,'kl':[-14,-58],'kr':[80,86],'naikR':1.1,'tl':[-38,-10],'tr':[-52,-24],'pd':.4,'mr':.1,'kp':.3,'alis':1,'mulut':.9,'jl':'kepal','jr':'kepal'}
mdr={'hx':-2,'hy':42,'cd':.50,'kl':[-40,0],'kr':[32,0],'tl':[-46,-20],'tr':[34,14],'zr':20,'kp':.25,'mr':.10,'pd':.3,'alis':.95,'jr':'tumpu','jl':'kembang'}
napas={'hx':2,'hy':85,'cd':.05,'mr':-.06,'pd':.2,'kl':[-16,0],'kr':[14,0],'tl':[-14,30],'tr':[10,26],'alis':.5,'jl':'lemas','jr':'kepal'}
KS=dict(alis=1)
def ku(n): return tokoh('kenshin',n,laku=[[0,'ancang']],lari=0)
def bay(s,laku,pindah,l=0,**o): return dict(kerja='tegak',nama='incar1',di=P(s,l),arah=ang+180,angin=-20,siluet=SIL,lari=o.pop('lari',0),seret=[[0,9]],laku=laku,pindah=pindah,**o)
def bunga(s,l,h,t,n=80,w='#ffe0b0'): return dict(jenis='percik',di=P(s,l),naik=h,luas=[.06,.06,.06],n=n,umur=.26,laju=[0,.2,0],sebar=3.6,ukur=[.0025,.009],warna=w,alfa=.95,terang=2.4,mulai=t,henti=round(t+.12,3),berat=3)
def asap(s,h,t0,t1,n=120,**o): return {**dict(jenis='asap',di=P(s,0),naik=h,luas=[.3,.5,.3],n=n,umur=1.1,laju=[0,.7,0],sebar=.9,ukur=[.14,.5],warna='#15131c',alfa=.6,mulai=t0,henti=t1),**o}
f0=f
def cepat(k):
    global f
    f=(lambda n:f0(2*round(n*k/2))) if k else f0
# 1 MAPPA: ruang dan ancaman, kamera rendah mendorong pelan
bid('M1_ruang',f(44),mode='M',kabur=.3,aktor=[tokoh('kai',0,.15,laku=[[0,napas],[f(24),{**napas,'hy':84}],[f(29),siap,'cepat'],[f(44),{**siap,'hy':73}]]),bay(4.3,[[0,'tegak'],[f(20),'tegak'],[f(26),'ancang','cepat']],[[0,0]])],
 kamera=kam((0,-2.9,1.0,.42,2.6,-.42,.98,46,-3),(f(44),-2.4,.9,.45,2.6,-.42,1.0,44,-5)))
# 2 MAPPA: mata Kai mendahului kepala
bid('M2_mata',f(24),mode='M',dof=dict(sasar='kai',tinggi=1.3,rentang=.8,kuat=16),kabur=.2,aktor=[tokoh('kai',0,0,laku=[[0,{**siap,'mata':.9}],[f(9),{**siap,'mata':.9}],[f(11),{**siap,'mata':.66,'alis':1},'cepat'],[f(24),{**siap,'mata':.66,'alis':1,'hy':73}]])],
 kamera=kam((0,1.75,.55,1.30,0,0,1.30,28,4),(f(9),1.70,.52,1.30,0,0,1.31,27,4),(f(14),1.42,.44,1.31,0,0,1.33,24,7),(f(24),1.40,.43,1.31,0,0,1.33,24,7)))
cepat(.76)
# 3 NARUTO: pertukaran jarak dekat berantai
B1=dict(kel=f(9),jab=f(15),cros=f(21),tah=f(29),up=f(38))
bid('N1_rantai',f(52),mode='N',aktor=[tokoh('kai',0,0,seret=[[0,9]],laku=[[0,siap],[f(5),siap],[f(8),runduk,'cepat'],[f(12),{**runduk,'hy':45}],[f(15),jab,'cepat'],[f(18),jab],[f(21),cros,'cepat'],[f(25),cros],[f(28),tahan,'cepat'],[f(31),{**tahan,'hx':-12}],[f(35),uper0,'cepat'],[f(38),uper,'cepat'],[f(52),{**uper,'hy':89}]],pindah=[[0,0],[f(12),0],[f(15),.22,'cepat'],[f(18),.22],[f(21),.48,'cepat'],[f(27),.48],[f(30),.30,'cepat'],[f(36),.40],[f(38),.62,'cepat']]),
  bay(3.4,[[0,'ancang'],[f(4),'angkat','cepat'],[f(7),'angkat'],[f(9),'tebas','cepat'],[f(13),'tebas'],[f(16),'rem','cepat'],[f(22),'kaget','cepat'],[f(25),'angkat','cepat'],[f(27),'angkat'],[f(29),'tebas','cepat'],[f(35),'tebas'],[f(39),'kaget','cepat'],[f(52),'kaget']],[[0,0],[f(3),0],[f(9),2.30,'cepat'],[f(15),2.30],[f(17),2.10,'cepat'],[f(21),2.05],[f(24),1.80,'cepat'],[f(29),2.0,'cepat'],[f(38),1.9],[f(50),1.3,'cepat']],lompat=[[0,0],[f(38),0],[f(44),.5,'cepat'],[f(52),.42]])],
 henti=[[B1['jab'],2],[B1['cros'],3],[B1['tah'],3],[B1['up'],4]],guncang=[[B1['jab'],.12,.03],[B1['cros'],.15,.045],[B1['tah'],.14,.04],[B1['up'],.35,.08]],
 semburan=[bunga(.98,.1,1.02,B1['jab'],40),bunga(1.25,.1,1.12,B1['cros'],60),bunga(1.0,.1,1.15,B1['tah'],50,'#c8d4ff'),bunga(1.3,.1,1.5,B1['up'],90),debu(.1,0,f(7),f(10),30),debu(.4,0,f(37),f(41),60,alfa=.4),kerikil(.5,0,f(38))],
 kamera=kam((0,.9,4.3,.55,.45,0,1.0,46,-3),(f(12),.7,3.8,.5,.5,0,.92,46,2),(f(24),.95,3.5,.5,.85,0,.98,43,-4),(f(36),.75,3.4,.42,.8,0,.98,44,3),(f(41),.9,3.3,.35,1.0,0,1.2,47,8),(f(52),.95,3.3,.33,1.05,0,1.25,47,8)))
# 4 NARUTO: jongkok, lenyap ke atas, tendangan putar
KT=f(18)
bid('N2_tendang',f(36),mode='N',aktor=[tokoh('kai',0,0,seret=[[0,9]],laku=[[0,tarik],[f(7),{**tarik,'hy':46}],[f(9),putar,'cepat'],[f(16),putar],[KT,tdg,'cepat'],[f(36),{**tdg,'cd':-.42}]],hadap=[[0,0],[f(8),0],[f(15),-250,'lurus'],[KT,-360,'cepat']],lompat=[[0,0],[f(7),0],[f(12),.80,'cepat'],[KT,.72],[f(36),.42,'masuk']],pindah=[[0,0],[f(7),0],[KT,1.25,'lurus'],[f(36),1.42,'cepat']]),
  bay(2.35,[[0,'kaget'],[f(8),'rem','cepat'],[KT,'rem'],[f(20),'kaget','cepat'],[f(36),'kaget']],[[0,0],[KT,0],[f(36),-1.3,'cepat']],lompat=[[0,0],[KT,.12],[f(27),.55,'cepat'],[f(36),.45]])],
 henti=[[KT,5]],gambarBentur=[[KT,'#ffb070',[.56,.44],2,1]],guncang=[[KT,.45,.10]],
 semburan=[debu(0,0,f(7),f(11),80,sebar=1.1,alfa=.42),kerikil(0,0,f(7),50),bunga(2.2,.1,1.75,KT,130)],
 kamera=kam((0,.7,4.2,.5,.35,0,.9,46,2),(f(7),.7,4.0,.42,.4,0,.95,46,2),(f(13),1.0,4.1,.4,1.0,0,1.45,49,-5),(f(18),1.45,3.9,.42,1.45,0,1.55,49,6),(f(26),1.6,3.85,.43,1.6,0,1.52,48,6),(f(36),1.75,3.8,.45,1.75,0,1.5,47,5)))
# 5 NARUTO: bayangan terseret, Kenshin menyusul dari belakang
D=f(6)
bid('N3_susul',f(28),mode='N',aktor=[bay(3.2,[[0,'kaget'],[D,'rem','cepat'],[f(28),'rem']],[[0,0],[D,-1.0,'lurus'],[f(20),-3.0,'cepat']],lompat=[[0,.7],[D,0,'masuk']]),tokoh('kenshin',1.5,.75,laku=[[0,'tegak']],pindah=lurus(5.2,f(28)),lari='pedang')],
 henti=[],guncang=[[D,.2,.05]],semburan=[debu(4.2,0,D,f(9),70,sebar=1.0,alfa=.45),kerikil(4.2,0,D,60)]+[debu(4.5+i*.45,0,round(D+.08+i*.08,3),round(D+.18+i*.08,3),26,alfa=.32) for i in range(5)],
 kamera=kam((0,2.6,4.7,.45,2.8,0,1.0,53,5),(f(12),3.0,4.5,.42,3.9,0,.95,53,0),(f(28),4.6,4.4,.42,5.6,0,.95,51,-4)))
cepat(0)
# 6 MAPPA: Kenshin, diam sebelum tebasan
bid('M3_kenshin',f(26),mode='M',dof=dict(sasar='kenshin',tinggi=1.2,rentang=.9,kuat=14),kabur=.2,aktor=[tokoh('kenshin',0,0,laku=[[0,'ancang','lurus',{'mata':.9,'alis':.6}],[f(10),'ancang','lurus',{'mata':.9,'alis':.6}],[f(12),'ancang','cepat',{'mata':.62,'alis':1}],[f(26),'ancang','lurus',{'mata':.62,'alis':1}]],lari=0)],
 kamera=kam((0,2.0,.75,.95,0,0,1.18,34,-5),(f(26),1.75,.62,1.02,0,0,1.22,31,-8)))
cepat(.8)
# 7 MAPPA: bilah beradu cakar, kamera mengitari
X1=f(13); X2=f(37)
bid('M4_adu',f(50),mode='M',aktor=[tokoh('kenshin',-.75,0,seret=[[0,9]],lari=0,laku=[[0,'ancang'],[f(4),'angkat','cepat'],[f(11),'angkat'],[X1,'tebas','cepat'],[f(27),'tebas'],[f(30),'angkat','cepat'],[f(35),'angkat'],[X2,'tebas','cepat'],[f(50),'tebas']],pindah=[[0,0],[f(10),0],[X1,.32,'cepat'],[f(27),.42],[f(31),.30,'cepat'],[X2,.62,'cepat'],[f(50),.68]]),
  bay(1.05,[[0,'ancang'],[f(5),'angkat','cepat'],[f(11),'angkat'],[X1,'tebas','cepat'],[f(27),'tebas'],[f(33),'angkat','cepat'],[X2,'angkat'],[f(39),'rem','cepat'],[f(50),'rem']],[[0,0],[f(10),0],[X1,.32,'cepat'],[f(27),.22],[X2,.10],[f(50),-.75,'cepat']])],
 henti=[[X1,5],[X2,5]],guncang=[[X1,.4,.08],[X2,.42,.09]],semburan=[bunga(.0,.2,.80,X1,150),bunga(.05,.2,.78,f(20),50,'#ffc890'),bunga(.05,.2,.78,f(25),50,'#ffc890'),bunga(.3,.2,.80,X2,160),debu(-.5,0,X1,f(17),50),debu(.4,0,X2,f(41),60)],
 kamera=kam((0,-1.9,2.9,.55,.1,0,1.05,46,-6),(X1,-.7,3.2,.5,.12,0,1.08,44,4),(f(30),1.0,3.1,.55,.12,0,1.08,43,-3),(X2,1.5,3.0,.5,.25,0,1.08,44,6),(f(50),2.0,2.95,.5,.5,0,1.05,44,8)))
# 8 MAPPA: satu tebasan, sunyi, lalu bayangan pecah jadi asap
G1=f(16); PC=f(38)
bid('M5_pamungkas',f(62),mode='M',kabur=.55,aktor=[tokoh('kenshin',-1.35,.35,seret=[[0,9]],lari=0,laku=[[0,'ancang','lurus',{'alis':1}],[f(4),'jongkok','cepat',{'alis':1}],[f(14),'jongkok','lurus',{'alis':1,'hy':36}],[G1,'tebas','cepat'],[f(44),'tebas'],[f(50),'tegak','cepat'],[f(62),'tegak']],pindah=[[0,0],[f(4),-.12,'cepat'],[f(14),-.16],[G1,2.55,'lurus'],[f(24),2.7,'cepat']]),
  bay(.15,[[0,'ancang'],[f(12),'angkat','cepat'],[G1,'angkat'],[f(18),'kaget','cepat'],[PC,'kaget'],[f(44),'lesu','cepat'],[f(62),'lesu']],[[0,0]])],
 henti=[[G1,5]],gambarBentur=[[round(G1+1/24,4),'#dfe6ff',[.5,.46],1,2]],guncang=[[G1,.4,.09],[PC,.25,.05]],
 semburan=[debu(-1.35,.35,f(14),f(18),70,sebar=1.0,alfa=.42),debu(1.2,.35,G1,f(21),50),bunga(.15,.1,1.15,G1,140,'#e4eaff'),asap(.15,1.1,PC,f(48),260,sebar=1.5),asap(.15,.6,PC,f(56),200)],
 kamera=kam((0,-.3,5.0,.42,-.45,0,1.0,52,-2),(f(12),-.35,4.9,.4,-.5,0,.98,51,-3),(G1,.35,4.9,.42,.72,0,1.02,52,2),(f(26),.4,4.75,.44,.72,0,1.02,51,2),(f(62),.45,4.4,.5,.68,0,1.05,50,1)))
cepat(0)
# 9 MAPPA: sesudahnya, Kai menarik napas
bid('M6_sesudah',f(42),mode='M',dof=dict(sasar='kai',tinggi=1.2,rentang=1.0,kuat=13),kabur=.2,aktor=[tokoh('kai',0,0,laku=[[0,{**siap,'mulut':.5,'kp':-.06}],[f(14),{**siap,'hy':71,'mulut':.4,'kp':-.10}],[f(22),{**napas,'mulut':.12,'alis':.35},'lembut'],[f(42),{**napas,'hy':84,'alis':.3}]]),tokoh('kenshin',-1.2,-2.1,laku=[[0,'tegak']],lari=0)],
 semburan=[asap(1.6,.4,0,f(42),40,alfa=.22,sebar=.5,luas=[1.2,.3,1.2])],
 kamera=kam((0,1.9,1.35,1.12,.08,-.10,1.12,38,3),(f(42),1.65,1.2,1.15,.06,-.08,1.16,36,0)))
MUS=[[0,.15],[2.6,.35],[2.9,1],[7.6,1],[8.0,.25],[9.0,.9],[11.0,.2],[12.5,.3]]
def rapi(L):
    # dua kunci di gambar yang sama: yang menahan pose dimajukan satu pose (2 gambar), supaya hentakannya tetap satu lompatan
    O=[]
    for q in L:
        q=list(q)
        if O and q[0]<=O[-1][0]+1e-6:
            O[-1][0]=round(O[-1][0]-2/24,4)
            if len(O)>1 and O[-1][0]<=O[-2][0]+1e-6: O.pop(-2)
        O.append(q)
    return O
for x in A:
    for w in x['drone']['aktor']:
        for k in ('laku','pindah','lompat','hadap'):
            if isinstance(w.get(k),list): w[k]=rapi(w[k])
T=sum(x['drone']['dur'] for x in A)
# SFX: satu bunyi per gerakan, di detik kejadiannya; bunyi yang puncaknya di belakang dimajukan sebesar puncaknya (tabel PU)
PU={k:v['puncak'] for k,v in json.load(open('/tmp/claude-0/s/171780634141/scratchpad/sfxv3/katalog_baru.json')).items()}
def bunyi(nama,*Q):
    for x in A:
        if x['drone']['nama']==nama: x['sfx']=[dict(t=round(max(0,t-PU[n]),3),n='ai_'+n,g=k) for t,n,k in Q]
f=f0
bunyi('M1_ruang',(0,'angin_malam',.3),(f(24)+.23,'bayang_geram',.7),(f(28),'tapak_geser',.55),(f(29)+.3,'kepal',.4))
bunyi('M2_mata',(f(11),'jubah_kibas',.3))
cepat(.76)
bunyi('N1_rantai',(f(7),'kelebat_bayang',.7),(f(8)+.03,'wus_lembut',.6),(f(9),'cakar_sabet',.75),(f(15)-.05,'tapak_geser',.35),(f(15),'pukul_jab',1.15),(f(21),'pukul_silang',1.3),(f(28),'cakar_sabet',.5),(f(29),'tangkis_lengan',1.25),(f(37),'wus_cambuk',.5),(f(38),'uppercut',1.35),(f(38)+.4,'bayang_erang',.3))
bunyi('N2_tendang',(f(7),'lompat',.75),(f(11),'jubah_kibas',.6),(f(16),'wus_cambuk',.7),(f(18),'tendang',1.1),(f(18),'dentam',.5))
bunyi('N3_susul',(f(6),'terpental',.9),*[(round(.02+i*4/24,3),'tapak_lari_%d'%(i%4+1),.6+.06*i) for i in range(5)],(f(20),'lesat',.45))
cepat(0)
bunyi('M3_kenshin',(f(12),'genggam_pedang',.85))
cepat(.8)
bunyi('M4_adu',(X1-.04,'bilah_ayun',.45),(X1,'bilah_cakar',1),(f(22)+.1,'gesek_bilah',.55),(X2-.05,'cakar_sabet',.45),(X2,'bilah_cakar',.9),(X2+.01,'dentam',.4),(X2+.25,'seret_kaki',.45))
bunyi('M5_pamungkas',(f(4),'tapak_geser',.6),(G1,'lesat',.7),(G1+.02,'tebas_kilat',1.05),(G1+.02,'hantam_pamungkas',.45),(f(24),'seret_kaki',.4),(PC,'asap_pecah',.95),(PC-.1,'bayang_erang',.4),(f(50),'jubah_kibas',.3))
cepat(0)
bunyi('M6_sesudah',(f(6),'napas',.7),(f(24)+.5,'napas',.35))
# TIMING CHART. 4 = 6 gambar/dtk (diam), 3 = 8, 2 = 12 (aksi, bawaan), 1 = 24: hanya saat kena, mengelak, dan kamera mengibas.
g=lambda k,a,b,n:[round(a,4),round(b,4),n]
cepat(.76); N=f; cepat(.8); K=f; cepat(0); f1=1/24
IRAMA=dict(M1_ruang=[g(0,0,f(24),4),g(0,f(24),f(30),2),g(0,f(30),9,4)],M2_mata=[g(0,0,f(9),4),g(0,f(9),f(13),2),g(0,f(13),9,4)],
 N1_rantai=[g(0,N(5),N(9),1)]+[g(0,B1[k]-2*f1,B1[k]+2*f1,1) for k in('jab','cros','tah','up')]+[g(0,N(44),9,3)],
 N2_tendang=[g(0,0,N(6),3),g(0,KT-3*f1,KT+3*f1,1),g(0,KT+10*f1,9,3)],
 M3_kenshin=[g(0,0,f(10),4),g(0,f(10),f(14),2),g(0,f(14),9,6)],
 M4_adu=[g(0,X1-2*f1,X1+2*f1,1),g(0,X1+7*f1,X1+11*f1,3),g(0,X2-2*f1,X2+2*f1,1),g(0,X2+9*f1,9,3)],
 M5_pamungkas=[g(0,K(6),K(13),4),g(0,G1-2*f1,G1+2*f1,1),g(0,K(26),K(36),4),g(0,K(52),9,4)],M6_sesudah=[g(0,0,f(14),3),g(0,f(14),9,4)])
for x in A:
    if x['drone']['nama'] in IRAMA:
        L=[]
        for q in sorted(IRAMA[x['drone']['nama']]):
            if L and q[0]<L[-1][1]: q[0]=L[-1][1]
            if q[1]>q[0]+.01: L.append(q)
        x['drone']['irama']=L
for x in A:
    s=x['drone']; s['alam']=dict(x=P(4)[0],z=P(4)[1],r=13); s['tanpaRumput']=s['bersih']=[[*P(q),1.5] for q in range(-3,14)]+[[*P(q,3.2*g),1.0] for q in range(-1,13) for g in(1,-1)]
json.dump(dict(nama='laga_campur',gaya='sinema',fps=60,**{k:src[k] for k in src if k not in('nama','gaya','fps','durasi','tokoh','naskah','adegan')}|dict(musik=dict(bpm=126,fase=MUS),musikDb=-24,mantap=1,gelegar=.5,naskah=[]),durasi=round(T,3),tokoh=TK,adegan=A),open(out+'.json','w'))
LH={}
if len(sys.argv)>6: exec(sys.argv[6])
B=[]
for x in A:
    s=dict(x['drone']); s['lihat']=[round(n/24+.0004,4) for n in LH.get(s['nama'].split('_')[0],[round(s['dur']*24*q) for q in(.05,.3,.55,.85)])]; B.append(s)
json.dump(dict(tokoh=TK,bidikan=B),open(out+'_lihat.json','w')); print(T,len(A))
