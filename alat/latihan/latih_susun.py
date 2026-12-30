import re
K=open('campur_susun.py').read(); exec(K[:K.index("def cepat(k)")])
import sys,json,math,random
GR['S']=dict(gr=[1.16,.96,1,0],grB=[.12,.13,.20],grT=[1.02,1,.97])
def bs(nama,*Q): A[-1]['sfx']=[dict(t=round(max(0,t-PU.get(n,0)),3),n='ai_'+n,g=k) for t,n,k in Q]
PU={k:v['puncak'] for k,v in json.load(open('../sfxv3/katalog_baru.json')).items()}
R1=lambda *q:[[round(a,4),round(b,4),n] for a,b,n in q]
# 1 JALAN
tenang={'hx':0,'hy':84,'cd':.03,'kl':[-4,0],'kr':[5,0],'tl':[-6,16],'tr':[4,20],'alis':.2,'senyum':.4,'jl':'lemas','jr':'lemas'}
V1=1.25
bid('L1_jalan',f(64),mode='S',jam='siang',kabur=.2,aktor=[tokoh('kai',0,0,lari='sprint',laku=[[0,tenang],[f(30),tenang],[f(36),{**tenang,'pd':.25,'mata':1.1}],[f(64),{**tenang,'pd':.25}]],toleh=[[0,0],[f(30),0],[f(36),22],[f(64),18]],pindah=lurus(V1,f(64)))],
 kamera=kam((0,1.6,3.3,.75,.05,0,.86,38,-2),(f(64),4.6,2.7,.8,3.1,0,.90,38,1))); bs('',*[(round(.12+i*.55/V1,3),'tapak_jalan_%d'%(i%4+1),.32) for i in range(6)])
# 2 BICARA: badan ikut tekanan kalimat, tahan di antaranya
pk={'hx':0,'hy':84,'cd':.06,'kp':-.16,'pd':.12,'mr':.05,'kl':[-6,0],'kr':[7,0],'tl':[8,60],'tr':[-6,20],'alis':.55,'mata':.85,'jl':'lemas','jr':'lemas'}
nt={**pk,'cd':-.02,'kp':.06,'pd':-.10,'mr':-.03,'mata':1.12,'alis':.75,'tr':[22,96],'jr':'buka'}
sg={**pk,'cd':.12,'kp':-.02,'pd':.22,'mr':-.04,'mata':.9,'alis':1,'tr':[34,72],'jr':'kepal'}
ak={**pk,'cd':.04,'kp':.03,'pd':-.04,'mr':.02,'mata':1.0,'alis':.9,'tr':[10,40]}
bid('L2_bicara',f(98),mode='S',jam='senja',kabur=.1,dof=dict(sasar='kai',tinggi=1.25,rentang=.8,kuat=14),aktor=[tokoh('kai',0,0,lari=0,laku=[[0,pk],[f(5),nt,'cepat'],[f(20),nt],[f(24),sg,'cepat'],[f(46),{**sg,'cd':.14}],[f(52),{**nt,'pd':.05},'cepat'],[f(74),nt],[f(80),ak,'lembut'],[f(98),ak]],toleh=[[0,-14],[f(5),0],[f(46),0],[f(52),16],[f(74),14],[f(80),0]],bicara=dict(v='01221000000122122110000012211121111121101100000000',t0=.1,fps=12,alis=None))],
 kamera=kam((0,1.45,.75,1.18,0,0,1.17,34,0),(f(98),1.35,.68,1.18,0,0,1.18,33,0)))
# 3 LARI ngebut: samping miring, lalu depan rendah
V3=6.0
bid('L3_lari',f(34),mode='N',jam='senja',aktor=[tokoh('kai',0,0,lari='ngebut',laku=[[0,siap]],pindah=lurus(V3,f(34)))],
 kamera=kam((0,1.2,3.8,.42,.36,0,.78,50,9),(f(34),9.7,3.7,.45,8.9,0,.80,50,9)),semburan=[debu(i*.9,0,round(.03+i*.9/V3,3),round(.12+i*.9/V3,3),22,alfa=.3) for i in range(9)]); bs('',*[(round(.05+i*1.3/V3,3),'tapak_lari_%d'%(i%8+1),.7) for i in range(7)])
V4=5.0; D4=72; S4=-2.6
random.seed(9)
def rb(i):
    s=S4+1.2+i*.62; t=(s-S4)/V4+.10; l=random.choice([-1,1])*random.uniform(.5,2.6); h=random.uniform(2.6,4.5)
    return dict(jenis='puing',isi=dict(l=round(random.uniform(.7,1.4),2),t=round(random.uniform(.25,.6),2),d=round(random.uniform(.5,1.0),2)),b=i+3,s=random.uniform(.5,1.0),di=P(s-.7,l),arah=random.randint(0,360),muncul=round(t-.32,3),putar=[[0,2.4],[round(t,3),0,'masuk'],[9,0]],sumbu='x',naik=[[0,h],[round(max(.02,t-.32),3),h],[round(t,3),.12,'masuk'],[round(t+.1,3),.34,'cepat'],[round(t+.22,3),.05,'masuk'],[9,.05]])
tl4=lambda n:S4+V4*n/24
bid('L3_depan',f(D4),mode='N',jam='senja',aktor=[tokoh('kai',S4,0,lari='ngebut',laku=[[0,{**siap,'mulut':.1}],[f(8),{**siap,'mulut':.8,'alis':1}]],pindah=lurus(V4,f(D4)))],lensa=[[0,.0],[f(14),.35],[f(D4),2.3]],benda=[rb(i) for i in range(3,22)],
 kamera=kam((0,tl4(0)+1.4,.08,1.05,tl4(0),0,1.12,52,0),(f(12),tl4(12)+1.42,.2,.95,tl4(12),0,1.08,56,3),(f(30),tl4(30)+2.1,.45,.62,tl4(30),0,1.0,72,-7),(f(50),tl4(50)+3.0,.35,.5,tl4(50),0,1.0,88,-16),(f(D4),tl4(D4)+3.7,.1,.45,tl4(D4),0,1.05,98,-26)),
 guncang=[[f(16),.3,.03],[f(30),.3,.05],[f(44),.3,.06],[f(58),.4,.07]],semburan=[debu(tl4(n)-1.3,random.uniform(-1.4,1.4),f(n+2),f(n+7),46,laju=(0,1.6,0),sebar=1.5,ukur=(.25,.9),alfa=.5) for n in range(4,D4,5)]+[kerikil(tl4(n)-1.0,0,f(n+3),50) for n in range(8,D4,9)])
bs('',*[(round(.10+i*1.3/V4,3),'tapak_lari_%d'%(i%8+1),.75) for i in range(11)],(f(16),'renyah_1',.6),(f(30),'renyah_2',.8),(f(44),'boom_3',.6),(f(58),'renyah_4',.8),(f(62),'dahsyat_2',.55))
# 4 PUKUL: ancang ditahan, kepalan membesar ke lensa, bayangan terlempar
W1=f(22)
anc={**siap,'hx':-12,'hy':66,'cd':-.05,'pd':-.75,'kl':[-34,0],'kr':[34,0],'tr':[-60,70],'tl':[58,96],'alis':1}
tj={**siap,'hx':14,'hy':62,'cd':.42,'pd':.75,'kl':[-52,0],'kr':[40,0],'tr':[88,90],'tl':[-50,20],'alis':1,'mulut':.9}
bid('L4_ancang',f(24),mode='N',jam='malam',aktor=[tokoh('kai',0,0,lari=0,seret=[[0,9]],laku=[[0,siap],[f(5),anc,'cepat'],[f(18),{**anc,'hy':63,'hx':-14}],[W1,tj,'cepat'],[f(24),tj]]),bay(1.9,[[0,'ancang'],[f(8),'angkat','cepat'],[f(24),'angkat']],[[0,0]])],
 kamera=kam((0,.8,3.0,.5,.25,0,.95,50,-4),(f(20),.5,2.6,.5,.1,0,.95,50,-7)),irama=R1((f(6),f(18),4),(f(20),9,1))); bs('',(f(4),'tapak_geser',.6),(f(12),'kepal',.5),(W1,'wus_cambuk',.8))
bid('L4_lensa',f(30),mode='N',jam='malam',aktor=[tokoh('kai',0,0,lari=0,seret=[[0,9]],laku=[[0,{**anc,'tr':[40,80]}],[f(3),{**tj,'besarR':.75},'cepat'],[f(30),{**tj,'besarR':.95}]],pindah=[[0,-.3],[f(3),.15,'cepat'],[f(30),.24]])],
 kamera=kam((0,1.24,-.04,.99,0,-.16,1.02,88,5),(f(30),1.27,-.02,.99,0,-.15,1.02,90,9)),henti=[[f(4),4]],gambarBentur=[[f(5),'#ffb070',[.5,.5],2,2]],guncang=[[f(4),.35,.03]],irama=R1((0,f(8),1),(f(14),9,3))); bs('',(f(4),'pukul_silang',1.3),(f(4),'dentam',.7))
bid('L4_lempar',f(26),mode='N',jam='malam',aktor=[tokoh('kai',0,0,lari=0,seret=[[0,9]],laku=[[0,tj],[f(26),{**tj,'hy':64}]]),bay(1.2,[[0,'kaget'],[f(26),'kaget']],[[0,0],[f(4),-2.2,'lurus'],[f(26),-5.2,'cepat']],lompat=[[0,.2],[f(5),.6],[f(16),0,'masuk']])],
 kamera=kam((0,-1.8,1.6,.7,.8,.1,1.0,58,-6),(f(26),-2.3,1.75,.7,1.0,.1,.95,58,-9)),guncang=[[0,.3,.05]],semburan=[debu(2.4+i*.6,0,round(.12+i*.07,3),round(.26+i*.07,3),40,alfa=.4) for i in range(6)]); bs('',(.02,'gelombang_kejut',.6),(f(14),'terpental',.8))
# 5 PEDANG: tahan, lenyap jadi garis, muncul di belakang, lalu terbelah
LN=f(28)
hd={'mata':.62,'alis':1}
bid('L5_tahan',f(32),mode='M',jam='malam',aktor=[tokoh('kenshin',0,0,lari=0,seret=[[0,9]],hilang=f(30),laku=[[0,'ancang'],[f(4),'jongkok','cepat',hd],[LN,'jongkok','lurus',hd],[f(29),'tebas','cepat']],pindah=[[0,0],[LN,-.05],[f(30),3.6,'lurus']])],
 kamera=kam((0,-1.2,3.1,.32,.0,0,.86,46,5),(f(32),-1.0,2.9,.32,.1,0,.88,46,7)),irama=R1((f(5),f(27),6),(f(27),9,1)),semburan=[debu(0,0,f(29),f(34),160,sebar=1.6,alfa=.6),kerikil(0,0,f(29),90)]); bs('',(f(4),'tapak_geser',.6),(f(12),'genggam_pedang',.8),(f(29),'lesat',1))
TB=f(24); tgk={'tl':[18,92],'zl':12,'jl':'kepal'}
bid('L5_muncul',f(56),mode='M',jam='malam',aktor=[tokoh('kenshin',2.6,.25,lari=0,seret=[[0,9]],muncul=f(1),laku=[[0,'tebas'],[f(30),'tebas'],[f(38),'tegak','cepat',tgk],[f(56),'tegak','lurus',tgk]],pindah=[[0,-1.6],[f(3),0,'cepat'],[f(12),.2,'cepat']]),bay(1.0,[[0,'angkat'],[TB,'angkat'],[f(27),'kaget','cepat'],[f(36),'lesu','cepat'],[f(56),'lesu']],[[0,0]])],
 kamera=kam((0,4.0,3.9,.32,2.0,0,1.0,60,-5),(f(16),4.0,3.6,.32,2.25,0,.96,57,-5),(f(56),3.9,3.2,.4,2.35,0,.98,50,-2)),henti=[[f(3),3]],gambarBentur=[[f(4),'#dfe6ff',[.5,.5],1,2]],guncang=[[f(3),.25,.05],[TB,.3,.06]],irama=R1((0,f(5),1),(f(8),TB,6),(f(42),9,4)),
 semburan=[debu(1.4,.25,f(1),f(6),90,sebar=1.2,alfa=.45),dict(jenis='asap',di=P(1.0),naik=1.0,luas=[.3,.5,.3],n=260,umur=1.1,laju=[0,.7,0],sebar=1.5,ukur=[.14,.5],warna='#15131c',alfa=.6,mulai=TB,henti=f(36)),bunga(1.0,.1,1.1,TB,120,'#e4eaff')]); bs('',(f(3),'tebas_kilat',1.1),(TB,'asap_pecah',1),(f(38),'jubah_kibas',.3))
# 6 AKROBAT: tombak bayangan menyapu, Kai salto di atasnya lalu menunduk, satu bidikan
gl=lambda r,**o:{'hx':0,'hy':72,'cd':.55,'kp':-.2,'kl':[62,-52],'kr':[72,-44],'tl':[40,96],'tr':[46,100],'r':r,'alis':1,'jl':'kepal','jr':'kepal',**o}
bid('L6_akrobat',f(76),mode='N',jam='siang',aktor=[tokoh('kai',0,0,lari=0,seret=[[0,9]],laku=[[0,siap],[f(8),tarik,'cepat'],[f(12),tarik],[f(15),gl(-.6),'cepat'],[f(19),gl(-2.6),'lurus'],[f(23),gl(-4.6),'lurus'],[f(26),{**mdr,'r':-6.283},'cepat'],[f(33),{**mdr,'r':-6.283}],[f(34),mdr],[f(40),{**runduk,'hy':38,'cd':.8},'cepat'],[f(50),{**runduk,'hy':38,'cd':.8}],[f(54),putar,'cepat'],[f(59),tdg,'cepat'],[f(76),{**tdg,'cd':-.42}]],
   pindah=[[0,0],[f(12),0],[f(26),1.0,'lurus'],[f(50),1.0],[f(59),1.7,'cepat'],[f(76),1.8]],lompat=[[0,0],[f(12),0],[f(19),1.05,'cepat'],[f(26),0,'masuk'],[f(52),0],[f(58),.35,'cepat'],[f(76),.1,'masuk']]),
  bay(2.75,[[0,'ancang'],[f(10),'angkat','cepat'],[f(16),'tebas','cepat'],[f(30),'tebas'],[f(36),'angkat','cepat'],[f(42),'tebas','cepat'],[f(59),'tebas'],[f(61),'kaget','cepat'],[f(76),'kaget']],[[0,0],[f(59),0],[f(76),-2.4,'cepat']],lompat=[[0,0],[f(59),0],[f(66),.5,'cepat'],[f(76),.2]])],
 benda=[dict(jenis='tombak',ikut='incar1',maju=.55,samping=0,y=.62,rx=1.5708,putar=[[0,-1.6],[f(11),-1.9],[f(19),1.5,'cepat'],[f(36),1.9],[f(45),-1.5,'cepat'],[f(76),-1.6]],sumbu='z',naik=[[0,0],[f(30),0],[f(37),.38],[f(76),.38]])],
 henti=[[f(59),4]],guncang=[[f(59),.4,.08]],irama=R1((f(14),f(27),2),(f(57),f(62),1)),semburan=[debu(0,0,f(12),f(16),60),debu(1.0,0,f(26),f(31),70,alfa=.4),bunga(2.5,.1,1.3,f(59),120)],
 kamera=kam((0,1.3,4.6,.55,1.25,0,.95,63,0),(f(19),1.35,4.5,.45,1.3,0,1.15,63,-4),(f(40),1.6,4.4,.4,1.6,0,.95,60,3),(f(59),1.9,4.2,.45,1.75,0,1.05,60,6),(f(76),1.9,4.2,.45,1.8,0,1.05,60,5))); bs('',(f(12),'lompat',.8),(f(17),'wus_cambuk',.9),(f(26),'mendarat_kuat',.8),(f(42),'wus_lembut',.9),(f(56),'jubah_kibas',.6),(f(59),'tendang',1.2),(f(59),'dentam',.5))
# 7 PUING: jatuh, menginjak puing, melompat; kamera ikut berputar
H=26; import random; random.seed(4)
def pg(s,l,h,u,t0=0,**o): return dict(jenis='puing',isi=dict(l=round(random.uniform(.8,1.3),2),t=round(random.uniform(.3,.6),2),d=round(random.uniform(.6,1.1),2)),b=random.randint(1,99),s=u,di=P(s,l),y=H+h,arah=random.randint(0,360),rx=random.uniform(-.5,.5),rz=random.uniform(-.5,.5),putar=round(random.uniform(-.7,.7),2),sumbu=random.choice('xyz'),naik=[[0,0],[5,o.pop('v',random.uniform(2.5,6)),'lurus']],**o)
B7=[pg(random.uniform(-5,9),random.uniform(-7.5,-2.4),random.uniform(-9,5),random.uniform(.3,1.2)) for _ in range(38)]+[pg(q,l,h,.5) for q,l,h in((-2.6,3.6,-2),(9.4,2.6,-2.6),(8.6,3.8,1.2))]
pj=dict(rx=0,rz=0,putar=0,naik=0)
B7+=[{**pg(1.35,0,0,1.7),**pj,'isi':dict(l=1.3,t=.28,d=.9,datar=1),'arah':ang,'naik':[[0,-2.3],[f(26),0,'lurus'],[f(31),0],[f(76),-3.6,'masuk']]},{**pg(5.3,0,0,2.0),**pj,'isi':dict(l=1.3,t=.28,d=.9,datar=1),'arah':ang+12,'naik':[[0,-2.6],[f(52),0,'lurus'],[f(84),0]]}]
jt={'hx':0,'hy':80,'cd':.25,'kp':.2,'kl':[-30,38],'kr':[26,44],'tl':[-70,-96],'tr':[104,128],'alis':.9,'mulut':.8,'r':-1.15,'jl':'kembang','jr':'kembang'}
lj={'hx':0,'hy':84,'cd':.18,'kp':.1,'kl':[-46,20],'kr':[58,40],'tl':[-58,-30],'tr':[96,120],'alis':1,'mulut':.7,'jl':'kembang','jr':'kembang'}
bid('L7_puing',f(84),mode='M',jam='senja',aktor=[tokoh('kai',0,0,y=H,lari=0,seret=[[0,9]],angin=-34,laku=[[0,jt],[f(10),{**jt,'r':-1.5}],[f(20),{**jt,'r':-.5,'tl':[-50,-20]}],[f(26),{**mdr,'r':0},'cepat'],[f(31),{**mdr,'hy':38}],[f(34),lj,'cepat'],[f(44),{**lj,'kl':[-20,50],'kr':[40,70]}],[f(52),mdr,'cepat'],[f(64),{**mdr,'hy':40}],[f(72),siap,'lembut'],[f(84),siap]],
   pindah=[[0,0],[f(26),1.35,'lurus'],[f(31),1.35],[f(52),5.3,'lurus'],[f(84),5.3]],lompat=[[0,5.2],[f(26),0,'masuk'],[f(31),0],[f(41),1.15,'cepat'],[f(52),0,'masuk'],[f(84),0]])],benda=B7,guncang=[[f(26),.25,.05],[f(52),.3,.06]],
 semburan=[{**debu(1.35,0,f(26),f(30),60,alfa=.45),'y':H},{**debu(5.3,0,f(52),f(57),80,alfa=.45),'y':H}],irama=R1((f(24),f(28),1),(f(50),f(54),1),(f(58),9,4)),
 kamera=kam((0,-1.5,8.0,H+7.2,.2,0,H+4.6,56,-28),(f(20),.2,6.4,H+2.6,.9,0,H+2.0,56,-14),(f(31),1.2,4.6,H+.9,1.6,0,H+.9,54,-4),(f(44),3.6,5.0,H+.5,3.4,0,H+1.6,56,9),(f(56),5.6,4.2,H+.6,5.2,0,H+.9,52,3),(f(84),5.9,3.5,H+.8,5.3,0,H+.95,48,0))); bs('',(0,'angin_malam',.5),(f(26),'mendarat_kuat',1),(f(26),'renyah_4',.5),(f(32),'lompat',.8),(f(52),'mendarat_kuat',1),(f(52),'renyah_1',.6),(f(70),'jubah_kibas',.4))
exec(K[K.index("def rapi(L):"):K.index("T=sum(")])
T=sum(x['drone']['dur'] for x in A)
for x in A:
    s=x['drone']; s['alam']=dict(x=P(4)[0],z=P(4)[1],r=13); s['tanpaRumput']=s['bersih']=[[*P(q),1.5] for q in range(-3,14)]+[[*P(q,3.2*g),1.0] for q in range(-1,13) for g in(1,-1)]
json.dump(dict(nama='latihan_anime',gaya='sinema',fps=60,**{k:src[k] for k in src if k not in('nama','gaya','fps','durasi','tokoh','naskah','adegan','musikDb','mantap','gelegar','musik')}|dict(musik=dict(bpm=112,fase=[[0,.12],[6.5,.2],[6.9,.9],[12,.9],[12.3,.3],[15.5,.9],[19,.9],[T-1,.3]]),musikDb=-26,mantap=1,gelegar=.5,naskah=[]),durasi=round(T,3),tokoh=TK,adegan=A),open(out+'.json','w'))
LH={}
if len(sys.argv)>6: exec(sys.argv[6])
B=[]
for x in A:
    s=dict(x['drone']); s['fps']=60; s['lihat']=[round(n/24+.0004,4) for n in LH.get(s['nama'],[round(s['dur']*24*q) for q in(.05,.3,.55,.85)])]; B.append(s)
json.dump(dict(tokoh=TK,bidikan=B),open(out+'_lihat.json','w')); print(round(T,2),[(x['drone']['nama'],round(x['mulai'],2)) for x in A])
