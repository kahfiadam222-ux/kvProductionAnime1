import math
tokoh['jagaLepas']=dict(nama='Penjaga',unsur='kuat',senjata=None,mata='#4a3a2a',rambut=dict(gaya='cepak',w='#2a2422',t='#5a4c44',dahi=14),gaya='buruhPetTempa',badan=dict(jenis='mantel',w='#34323a',w2='#6a6a72',w3='#24222a'),besar=1.3,jenisMata='berani',rinci=1,gayaPenuh=1,polos=1,proporsi=dict(t=1,kp=.80,l=1.2,d=1.15,lg=1.15,kk=1.1,pg=0,dd=.05,ot=.7,ph=.2))
def lorong(L=0,utara=1,selatan=1,ujung=1,a=-34,b=-14):
    O=[]
    for i,x in enumerate(range(a,b+1,4)):
        if utara: O.append(dict(jenis='dindingPabrik',di=[x,43.55],arah=0,isi=dict(l=4,lampu=i%2)))
        if selatan: O.append(dict(jenis='dindingPabrik',di=[x,48.45],arah=180,isi=dict(l=4,lampu=(i+1)%2)))
    if ujung: O.append(dict(jenis='dindingPabrik',di=[-36.1,46],arah=90,isi=dict(l=5.2,lampu=0)))
    return O
LL=lambda *q:[lampu(LOR,u,2.1,v,w,k) for u,v,w,k in (q or ((1.6,-2,'#ffa050',.35),(-1.6,3,'#ffa050',.30),(0,-5,'#6a8aff',.18)))]
KL=lambda v=0,al=.10:[kabut(LOR,0,v,.3,(2,.5,5),40,al=al)]
# ===== PENJAGA =====
JLB=Lok(0,53,0,1)
t=T(22)-.35; m=T(22)+1.5; AMB.append((t,'suasana_pabrik',.4))
JG={'hy':80,'cd':.08,'kl':[-14,0],'kr':[14,0],'tl':[-26,60],'tr':[30,62],'jl':'kepal','jr':'kepal','alis':1}
D(t,'penjaga_datang','pagi',[A(JLB,'penjaga',.1,-1.0,0,[[0,JG],[.9,JG],[1.15,{**JG,'tr':[92,104],'jr':'tunjuk','cd':.12},'cepat']],lari='sprint',pindah=[[0,0],[.85,1.0,'lurus'],[1.0,1.1,'cepat']])],JLB,[(0,(.9,4.3),.28,[.05,1.5,-.4],58,4),(m-t,(.8,3.9),.30,[.05,1.62,0],58,6)],[(.1,'zirah_derit',.6),(.35,'zirah_langkah_a',1.0),(.37,'mendarat_kuat',.45),(.85,'zirah_langkah_b',1.0),(.87,'mendarat_kuat',.5),(1.12,'zirah_derit',.6)],guncang=[[.35,.25,.03],[.85,.3,.04]],semburan=[debu(JLB,-.2,-.5,.35),debu(JLB,.2,.1,.85),kabut(JLB,0,-4)],awan=3,rona=LAGA)
t=m; d=T(23)-.08-t
D(t,'mika_kaget','pagi',[A(OT,'mika',.4,.6,8,[[0,'tegak'],[.18,'kaget','cepat',{'mulut':.4}],[1.1,{**SIAP,'cd':-.05,'alis':.6},'cepat']]),A(OT,'otto',-.55,.1,20,[[0,'lesu'],[.3,'kaget','cepat',{'mulut':.5}]])],OT,[(0,(.1,4.9),1.2,[-.05,1.08,.4],40,0),(d,(.15,4.5),1.2,[0,1.1,.4],40,-3)],[(.2,'naik_tegang',.5),(.25,'napas_lari',.4)],semburan=[kabut(OT,0,-2.6,al=.10)],rona=LAGA)
# ===== KEJAR =====
VK=5.2
def lariM(v0,d,**k): return A(MUL,'mika',k.pop('u',0),v0,0,[[0,{**SIAP,'mulut':.35,'alis':.5}]],lari='ngebut',pindah=lurus(VK,d),**k)
def lariP(v0,d,**k): return A(MUL,'penjaga',k.pop('u',.05),v0,0,[[0,{**JG,'cd':.2}]],lari='sprint',pindah=lurus(4.6,d),**k)
t=T(23)-.08; d=1.55
D(t,'kejar_depan','pagi',[lariM(-14,d,u=-.15),lariP(-17.6,d,u=.25)],MUL,[(0,(.35,-10.7),.62,[0,1.05,-14.2],60,5),(d*.5,(.2,-6.4),.55,[0,1.05,-10],66,-6),(d,(-.1,-2.1),.5,[0,1.05,-5.8],72,-11)],[(round(.06+i*.25,3),f'tapak_lari_{i%8+1}',.7) for i in range(6)]+[(.18+i*.42,'zirah_langkah_'+'ab'[i%2],.75) for i in range(4)]+[(.35,'angin_lari',.5),(.15,'napas_lari',.45),(1.0,'uap_desis',.5)],goyang=.4,kabur=.5,benda=lorong(b=-10),guncang=[[.3,.25,.03],[.8,.25,.03],[1.25,.25,.04]],semburan=[debu(MUL,.2,-16+i*2.2,.3+i*.45,uk=(.2,.8)) for i in range(3)]+KL(6),lampu=LL((1.6,6,'#ffa050',.4),(-1.6,1,'#ffa050',.4)),rona=LAGA)
t+=d; d=1.75
LOM={'hx':0,'hy':70,'cd':.42,'kp':.15,'kl':[-46,40],'kr':[64,52],'tl':[-50,-20],'tr':[80,104],'alis':.9,'mulut':.5,'jl':'kembang','jr':'kembang'}
D(t,'lompat_peti','pagi',[A(MUL,'mika',0,-7.2,0,[[0,{**SIAP,'mulut':.3}],[.62,{**SIAP,'hy':58,'cd':.4},'cepat'],[.76,LOM,'cepat'],[1.12,LOM],[1.28,{**SIAP,'hy':52,'cd':.45},'cepat'],[1.5,SIAP]],pindah=lurus(VK,d),lompat=[[0,0],[.72,0],[.98,1.05,'cepat'],[1.26,0,'masuk']],lari=[[0,'ngebut'],[.6,0],[1.4,'ngebut']] if False else 'ngebut')],MUL,[(0,(-1.2,-1.2),.35,[0,1.1,-5.5],64,-7),(.95,(-1.25,1.4),.32,[0,1.35,-2.2],66,-12),(d,(-1.0,5.2),.5,[0,1.0,1.4],62,-4)],[(.1,'tapak_lari_2',.7),(.35,'tapak_lari_3',.7),(.72,'lompat',.8),(.95,'peti_goyang',.7),(.9,'angin_lari',.5),(1.27,'mendarat_kuat',.6),(.2,'zirah_langkah_a',.5),(.6,'zirah_langkah_b',.55),(1.62,'zirah_langkah_a',.6),(1.5,'tapak_lari_5',.7)],goyang=.4,kabur=.5,benda=lorong(b=-18)+[{**B(MUL,'tumpuk',0,-2.3,90),'s':.85}],semburan=[debu(MUL,0,-.6,1.26,n=80)]+KL(2),lampu=LL((1.6,3,'#ffa050',.4),(-1.6,-1,'#ffa050',.35)),rona=LAGA)
t+=d; d=1.75
REM={**SIAP,'cd':-.10,'hy':74,'kl':[-30,0],'kr':[30,0],'tl':[34,112],'tr':[36,106],'jl':'buka','jr':'buka','mulut':.4,'alis':-.2}
D(t,'jalan_buntu','pagi',[A(LOR,'mika',.05,-3.15,180,[[0,SIAP],[.55,REM,'lembut'],[.95,{**REM,'cd':.04,'hy':80,'kl':[-14,0],'kr':[14,0]},'lembut'],[1.35,{**SIAP,'hy':78,'cd':.02,'mulut':.35,'mata':1.2,'alis':-.8,'senyum':-.7},'lembut']],lari='sprint',pindah=[[0,0],[.5,1.40,'lurus'],[.74,1.75,'naik']],seret=[[.5,9]],hadap=[[0,0],[.98,0],[1.30,172,'lembut']],toleh=[[0,0],[.8,-24,'lembut'],[1.0,20,'lembut'],[1.3,0]])],LOR,[(0,(.55,-.6),1.25,[0,1.08,-3.9],54,3),(d,(.35,-2.2),1.2,[0,1.12,-4.9],50,-2)],[(.08,'tapak_lari_6',.7),(.3,'tapak_lari_7',.7),(.52,'seret_kaki',.8),(.75,'hantam_bata',.35),(1.15,'jubah_kibas',.3),(1.2,'napas_lari',.55),(1.45,'zirah_langkah_a',.6)],benda=lorong(b=-22),semburan=[debu(LOR,0,-4.4,.5,.22)]+KL(-2,.05),lampu=LL(),rona=LAGA)
t+=d; d=T(24)-.12-t
D(t,'terpojok','pagi',[A(MUL,'penjaga',.0,.6,0,[[0,JG],[.9,{**JG,'tr':[66,110]},'lembut']],lari='sprint',pindah=lurus(1.5,d))],MUL,[(0,(-.15,5.4),.85,[.12,1.45,.8],62,-5),(d,(-.2,5.55),.80,[.12,1.6,1.8],62,-7)],[(.2,'zirah_derit',.6),(.45,'zirah_langkah_b',1.0),(.47,'mendarat_kuat',.5),(1.2,'zirah_langkah_a',1.0),(1.22,'mendarat_kuat',.6),(1.5,'uap_desis',.5)],guncang=[[.45,.3,.04],[1.2,.3,.05]],benda=lorong(b=-18,ujung=0),semburan=[debu(MUL,0,1.2,.45),debu(MUL,0,2.4,1.2)]+KL(3),lampu=LL((1.6,4,'#ffa050',.35),(-1.6,0,'#ffa050',.35)),rona=LAGA)
# ===== KENSHIN =====
t=T(24)-.12; d=T(25)-.1-t; AMB.append((t,'suasana_sepi',.55))
D(t,'kenshin_di_atas','pagi',[A(LOR,'kenshin',0,-6.1,0,[[0,{'hx':-2,'hy':84,'cd':.10,'kp':-.28,'kl':[-9,0],'kr':[10,0],'tr':[13,76],'alis':.1,'senyum':.35,**GAGANG}]],y=4.40,angin=-34,sarung=1)],LOR,[(0,(.75,-2.7),.55,[.02,5.15,-6.1],33,-5),(d,(.6,-2.9),.5,[.02,5.25,-6.1],29,-3)],[(0,'jubah_kibas',.5),(.2,'angin_malam',.4)],benda=lorong(b=-26),awan=3,rona=LAGA)
t+=d; d=T(26)-.1-t
D(t,'mendarat','pagi',[A(LOR,'kenshin',.1,-2.6,0,[[0,LOM],[.42,{'hx':-2,'hy':42,'cd':.50,'kl':[-40,0],'kr':[32,0],'tl':[-46,-20],'tr':[34,14],'kp':.25,'alis':.95,'jl':'kembang'},'cepat'],[1.0,{'hx':-2,'hy':42,'cd':.50,'kl':[-40,0],'kr':[32,0],'tl':[-46,-20],'tr':[34,14],'kp':.25,'alis':.95,'jl':'kembang'}],[1.7,'tegak','lembut',{**GAGANG,'alis':.7}]],lompat=[[0,3.4],[.40,0,'masuk']],seret=[[0,9]],sarung=1),A(LOR,'mika',-.85,-4.9,10,[[0,'kaget','cepat',{'mulut':.3}],[1.6,'tegak','lembut',{'alis':-.2,'mata':1.1}]])],LOR,[(0,(.7,1.2),.45,[-.05,1.35,-2.8],54,5),(.42,(.7,1.0),.40,[-.05,.95,-2.8],54,5),(d,(.45,.4),.55,[-.1,1.15,-2.8],50,0)],[(.40,'mendarat_kuat',1),(.41,'hantam_lantai',.6),(1.5,'kain_gesek',.4),(.44,'renyah_2',.5),(1.7,'jubah_kibas',.4)],guncang=[[.40,.35,.07]],benda=lorong(b=-26),semburan=[debu(LOR,.1,-2.6,.40,.12,90,2.2,(.15,.6),.3)]+KL(-3),lampu=LL(),rona=LAGA)
t+=d; d=T(27)-.1-t
D(t,'pedang_sekecil_itu','pagi',[A(MUL,'penjaga',.05,-.6,0,[[0,{**JG,'cd':-.04}],[.5,{**JG,'cd':.12,'tr':[60,92],'jr':'buka'},'cepat'],[1.6,{**JG,'cd':.02,'kp':.1},'lembut']])],MUL,[(0,(.6,2.6),.35,[.05,1.75,-.6],56,-6),(d,(.45,2.25),.38,[.05,1.95,-.6],54,-9)],[(.5,'dentam',.4),(.45,'zirah_derit',.6),(1.6,'uap_desis',.45)],benda=lorong(b=-18,ujung=0),semburan=KL(3)+[bara(MUL,0,-.4,1.3,26,(.5,.5,.4))],lampu=LL((1.6,2,'#ffa050',.4),(-1.6,2,'#ff8a40',.35)),rona=LAGA)
KU={'hx':-8,'hy':62,'cd':.34,'kp':-.06,'pd':.35,'kl':[-34,0],'kr':[26,0],'tr':[-14,74],'th':3.5,'tl':[2,70],'jl':'lemas','jr':'genggam','alis':1,'mata':.7}
sambarK=lambda t:[percik(LOR,.15+q,-2.45,h,t+j*.33,26,'#b8c4ff',.1,1.2,.35) for j,(q,h) in enumerate(((.0,1.0),(.2,.8),(-.1,1.15),(.1,.7),(.05,1.2)))]
# --- cabut pedang: bilah lurus dengan sarungnya, keluar menyusuri arah sarung, lalu turun santai ---
ES=(.778,.565,.275); GX=(-4,84.6,-18.3)
def cb(s,**o): return {'hx':0,'hy':84,'cd':.02,'kl':[-12,0],'kr':[14,0],'tl':[-8,85],'zl':21,'jl':'genggam','el':[-.8,-.1,.6,.7],'tr':[round(GX[0]+ES[0]*s,1),round(GX[1]+ES[1]*s,1)],'zr':round(GX[2]+ES[2]*s,1),'th':3.77,'miringR':-.279,'jr':'genggam','tembusL':1,'tembusR':1,'alis':.8,'mata':.8,'senyum':.25,**o}
GS=lambda t0,t1=99:dict(jenis='gagangSarung',dari=t0,sampai=t1)
PEGANG=cb(0)
TURUN={'hx':0,'hy':84,'cd':.0,'kp':-.02,'kl':[-12,0],'kr':[15,0],'tl':[-10,78],'zl':14,'jl':'lemas','tr':[24,80],'zr':17,'th':5.55,'miringR':.12,'alis':.5,'mata':.75,'senyum':.4,'jr':'genggam'}
t+=d; d=Z(27)+.05-t
D(t,'penghantar_petir','pagi',[A(LOR,'kenshin',0,-2.6,-16,[[0,'tegak','lembut',{**GAGANG,'alis':.4,'senyum':.35,'mata':.85}],[1.5,'tegak','lembut',{**GAGANG,'alis':.4,'senyum':.35,'mata':.85}],[2.2,{**PEGANG,'mata':.75},'lembut']],toleh=[[0,12],[9,10]],pegang=GS(2.0),sarung=1)],LOR,[(0,(-.12,-.85),1.42,[0,1.40,-2.6],36,0),(d,(-.10,-1.0),1.34,[.02,1.34,-2.6],35,0)],[(1.0,'kelebat_petir',.35),(2.15,'genggam_pedang',.6)],benda=lorong(b=-30),semburan=sambarK(1.0),lampu=LL((1.6,-.4,'#ffa050',.07),(-1.6,-.6,'#8a9aff',.08)),rona=LAGA)
D0=t+d; t=D0; d=2.05
D(t,'cabut_pedang','pagi',[A(LOR,'kenshin',0,-2.6,-42,[[0,cb(0,simpan=1,cabut=0)],[.35,cb(0,simpan=1,cabut=0)],[.50,cb(6,simpan=1,cabut=6),'cepat'],[.75,cb(7,simpan=1,cabut=7)],[1.36,cb(70,simpan=1,cabut=70),'lembut'],[1.38,cb(72,simpan=0,cabut=72)],[2.0,{**TURUN,'tr':[42,100],'th':5.0,'zr':6,'cabut':72},'lembut']],toleh=[[0,8],[1.0,0,'lembut'],[1.6,-16,'lembut'],[9,-16]],pegang=GS(-5,1.36))],LOR,[(0,(.50,-1.45),1.02,[.10,.92,-2.55],40,-3),(.75,(.50,-1.35),1.04,[.08,.94,-2.55],42,-3),(1.3,(.30,-.75),1.12,[-.10,1.08,-2.55],46,-2),(d,(.24,-.45),1.22,[-.10,1.18,-2.6],48,0)],[(.05,'kain_gesek',.4),(.50,'genggam_pedang',.7),(.85,'cabut_pedang',1.0),(1.38,'petir_bilah',.55)],goyang=.05,benda=lorong(b=-30),semburan=sambarK(.85)[:3],lampu=LL((1.6,-1.0,'#ffa050',.10),(-1.4,-1.0,'#8a9aff',.14)),rona=LAGA)
# ===== DUEL: menghindar santai, tahan, lenyap, satu tebasan =====
# kamera menyamping; dinding di sisi kamera dibuka. Kenshin menghadap +v, penjaga menghadap -v
SNT=lambda **o:{**TURUN,**o}
SP=dict(gr=[1.10,.74,1,.3],grB=[.09,.12,.22],grT=[.96,.99,1.07])
def lampuS(): return LL((-1.6,-1.5,'#ffa050',.28),(-1.6,2.5,'#ff8a40',.28),(1.8,.5,'#9aa8ff',.16))
t+=d; d=1.35; H1=.42   # pukulan lurus: cukup memiringkan badan ke belakang
P0={**JG,'hy':74,'hx':-6,'cd':-.02,'pd':-.6,'kl':[-34,0],'kr':[26,0],'tr':[-34,112],'tl':[50,104]}
P1={**JG,'hy':68,'hx':14,'cd':.34,'pd':.7,'kl':[-46,0],'kr':[42,0],'tr':[88,104],'tl':[-30,70]}
D(t,'hindar_condong','pagi',[A(LOR,'kenshin',-.1,-.72,0,[[0,SNT()],[H1-.10,SNT()],[H1,SNT(hx=-10,hy=78,cd=-.42,kp=.16,tr=[2,72],tl=[-34,74],senyum=.5,kl=[-26,0],kr=[18,0]),'cepat'],[H1+.32,SNT(hx=-10,hy=78,cd=-.40,kp=.16,tr=[2,72],tl=[-34,74],senyum=.55,kl=[-26,0],kr=[18,0])],[1.2,SNT(cd=.02,senyum=.5),'lembut']]),A(LOR,'penjaga',0,1.05,180,[[0,P0],[H1-.14,{**P0,'cd':-.08,'tr':[-42,116]}],[H1,P1,'cepat'],[H1+.34,{**P1,'hx':16}],[1.25,P0,'lembut']])],LOR,
  [(0,(4.3,-.35),1.05,[0,1.12,.0],59,-2),(d,(4.1,-.45),1.05,[0,1.14,-.06],58,-2)],[(.10,'zirah_derit',.7),(H1-.02,'wus_cambuk',.9),(H1+.02,'hindar_a',.9),(1.1,'kain_gesek',.4)],goyang=.05,kabur=.35,benda=lorong(utara=0,b=-14),semburan=[debu(LOR,.0,1.2,H1,.12,60,1.0)]+KL(0,.05),lampu=lampuS(),guncang=[[H1,.18,.03]],rona=SP)
t+=d; d=1.30; H2=.36   # sapuan lengan: merunduk, tinjunya menghantam bata
ND=SNT(hx=-4,hy=50,cd=.62,kp=.20,kl=[-40,0],kr=[34,0],tr=[-6,46],th=6.0,tl=[-30,50],senyum=.5)
P2={**JG,'hy':76,'hx':12,'cd':.16,'pd':.95,'kl':[-40,0],'kr':[38,0],'tr':[78,128],'zr':-10,'tl':[-40,86]}
D(t,'hindar_runduk','pagi',[A(LOR,'kenshin',-.1,-.55,0,[[0,SNT(cd=.02,senyum=.5)],[H2-.10,SNT(cd=.02,senyum=.5)],[H2,ND,'cepat'],[H2+.34,ND],[1.1,SNT(cd=.04,hy=82,senyum=.6),'lembut']],pindah=[[0,0],[.75,0],[1.15,-.35,'lembut']],seret=[[0,9]]),A(LOR,'penjaga',0,1.05,180,[[0,{**P0,'tr':[10,138],'zr':40}],[H2-.14,{**P0,'tr':[0,140],'zr':44,'pd':-1.0}],[H2,P2,'cepat'],[H2+.36,P2],[1.2,P0,'lembut']])],LOR,
  [(0,(3.7,-1.8),.62,[0,1.05,-.02],62,4),(d,(3.5,-1.6),.62,[0,1.06,-.06],61,3)],[(.08,'zirah_derit',.7),(H2-.02,'wus_cambuk',.9),(H2+.01,'hindar_b',.9),(.95,'tapak_geser',.4)],goyang=.05,kabur=.35,benda=lorong(utara=0,b=-14),semburan=[debu(LOR,-.1,-.6,H2,.10,70,1.2)]+KL(0,.05),lampu=lampuS(),guncang=[[H2,.18,.03]],rona=SP)
t+=d; d=1.50; H3=.46   # hantaman dari atas: bergeser selangkah ke samping, lantai yang retak
P3={**JG,'hy':86,'hx':0,'cd':-.14,'kl':[-26,0],'kr':[30,0],'tr':[14,176],'tl':[10,172],'zl':8,'zr':8}
P4={**JG,'hy':50,'hx':12,'cd':.92,'kp':.35,'kl':[-46,0],'kr':[42,0],'tr':[66,16],'tl':[62,16],'zl':7,'zr':7}
D(t,'hindar_samping','pagi',[A(LOR,'kenshin',.05,-.15,-90,[[0,SNT(senyum=.5)],[H3-.14,SNT(senyum=.5)],[H3,SNT(hy=74,cd=.12,kl=[-30,0],kr=[26,0],tr=[10,70],senyum=.5),'cepat'],[1.0,SNT(kp=-.06,senyum=.6,mata=.65,alis=.2),'lembut']],hadap=[[0,90],[H3-.10,90],[H3+.02,112,'cepat'],[9,112]],pindah=[[0,0],[H3-.12,0],[H3+.02,.95,'cepat'],[1.0,1.02]],seret=[[0,9]],toleh=[[0,0],[.75,0],[1.05,-14,'lembut'],[9,-14]]),A(LOR,'penjaga',.20,1.15,180,[[0,P3],[H3-.10,{**P3,'cd':-.2}],[H3+.02,P4,'cepat'],[1.45,{**P4,'hy':52}]])],LOR,
  [(0,(1.6,-3.7),1.55,[-.20,1.10,.3],58,4),(d,(1.4,-3.4),1.45,[-.36,1.06,.3],57,3)],[(.05,'zirah_derit',.7),(H3-.10,'wus_cambuk',.9),(H3-.02,'hindar_a',1.0),(H3+.02,'hantam_lantai',1.1),(H3+.06,'puing_1' if 'puing_1' in KATALOG else 'renyah_2',.6),(1.0,'kain_gesek',.35)],goyang=.05,kabur=.35,benda=lorong(ujung=0,b=-10),semburan=[debu(LOR,.2,.35,H3+.02,.16,170,1.9,(.2,.9)),percik(LOR,.2,.35,.12,H3+.02,60)]+KL(1,.06),lampu=LL((1.5,-1,'#ffa050',.25),(-1.5,3,'#ff8a40',.30),(-1.0,-3.0,'#8a9aff',.2)),guncang=[[H3+.02,.35,.08]],rona=SP)
t+=d; d=round(T(28)-.1-2.40-.98-.62-t,3); print('tahan',d)
D(t,'tahan','pagi',[A(LOR,'kenshin',.62,-2.4,0,[[0,SNT(senyum=.4)],[.45,{**KU,'tl':[2,70],'jl':'lemas','tr':[-14,74],'th':3.5,'jr':'genggam'},'lembut'],[d,{**KU,'hy':60,'tl':[2,70],'jl':'lemas','tr':[-14,74],'th':3.5,'jr':'genggam'}]],seret=[[0,9]]),A(LOR,'penjaga',-.62,1.8,180,[[0,JG],[.8,{**JG,'tr':[-30,120],'tl':[60,96],'cd':-.08,'pd':-.5},'lembut']])],LOR,[(0,(.35,-6.6),.80,[-.05,1.25,.4],50,-3),(d,(.30,-6.2),.72,[-.05,1.32,.4],48,-5)],[(.42,'tapak_geser',.5),(.7,'zirah_derit',.5),(1.1,'detak_jantung',.5)],goyang=.06,benda=lorong(ujung=0,b=-10),semburan=KL(1,.13)+[bara(LOR,0,0,1,14)],lampu=LL((1.5,-1,'#ffa050',.3),(-1.5,3,'#ff8a40',.35),(-1.0,-3.4,'#8a9aff',.25)),rona=dict(gr=[1.08,.62,1,.4],grB=[.08,.11,.22],grT=[.94,.99,1.08]))
t+=d; d=.62
TJ={**JG,'hy':66,'hx':16,'cd':.42,'pd':.7,'kl':[-44,0],'kr':[44,0],'tr':[88,92],'tl':[-40,40],'mulut':0}
D(t,'penjaga_menerjang','pagi',[A(MUL,'penjaga',.1,-1.6,0,[[0,{**JG,'tr':[-40,118],'cd':-.1,'pd':-.6}],[.16,{**JG,'tr':[-46,122],'cd':-.12,'pd':-.7}],[.34,{**TJ,'besarR':.5},'cepat'],[.62,{**TJ,'besarR':.7}]],pindah=[[0,0],[.14,.1],[.34,1.5,'cepat'],[.62,1.75]],seret=[[0,9]])],MUL,[(0,(-.35,2.6),.95,[.05,1.5,-1.0],66,6),(d,(-.42,2.45),.95,[-.05,1.5,0],74,12)],[(.05,'zirah_langkah_b',1.0),(.07,'mendarat_kuat',.6),(.30,'wus_cambuk',.9),(.2,'uap_desis',.6)],kabur=.6,benda=lorong(ujung=0,b=-18),guncang=[[.32,.28,.05]],semburan=[debu(MUL,.1,-1.2,.16,.12,90,1.6)],lampu=LL((1.5,2,'#ffa050',.4),(-1.5,2,'#ff8a40',.35)),rona=LAGA)
t+=d; d=.98; LN=.66
D(t,'lenyap','pagi',[A(LOR,'kenshin',0,-2.6,0,[[0,KU],[LN-.06,{**KU,'hy':56,'cd':.42}],[LN,'tebas','cepat']],seret=[[0,9]],hilang=LN+.045,pindah=[[0,0],[LN-.05,-.06],[LN+.05,2.2,'lurus']])],LOR,[(0,(.55,-.55),.62,[0,1.02,-2.6],44,7),(LN,(.5,-.75),.60,[0,1.02,-2.6],40,9),(d,(.5,-.7),.62,[0,1.0,-2.6],42,9)],[(.05,'genggam_pedang',.7),(LN,'kelebat_petir',1),(LN,'lesat',.8),(LN+.03,'petir_bilah',.7)],kabur=.5,goyang=.05,benda=lorong(b=-26),kilatan=[[LN,.16,.7]],guncang=[[LN,.25,.05]],semburan=sambarK(.05)[:3]+[debu(LOR,0,-2.4,LN,.14,170,1.9,(.2,.9))],kilat=[dict(dari=[LOR.w(-.1,-2.7)[0],.95,LOR.w(-.1,-2.7)[1]],ke=[LOR.w(.2,-1.0)[0],.9,LOR.w(.2,-1.0)[1]],tebal=.011,warna='#a8b4ff',kuat=2.6,cabang=3,jendela=[[LN,.13,3],[LN+.15,.08,5]],tanah=1)],lampu=LL((1.4,-1,'#ffa050',.3),(-1.2,-1.4,'#8a9aff',.45)),rona=dict(gr=[1.10,.62,1,.4],grB=[.08,.11,.24],grT=[.93,.98,1.10]))
t+=d; d=T(28)-.1-t; TB=round(d-.95,3)
KEP_=[(-.5,1.9,-.9,.0),(.55,1.8,1.0,.5),(-.35,1.3,-1.3,.7),(.4,1.2,.75,-.4),(0,2.2,.2,.3),(-.2,.9,-.5,1.0),(.3,.8,1.3,.9)]
def keping(L,t0,v=0,u=0): return [dict(jenis='kepingZirah',isi=dict(r=.30+.05*(i%3),h=.42+.08*(i%2)),b=i+2,di=L.w(u,v),arah=40*i,muncul=t0,terbang=dict(t0=t0,t1=round(t0+.62+.05*i,3),dari=[L.w(u+a,v)[0],h,L.w(u+a,v)[1]],ke=[L.w(u+b,v+c)[0],.12,L.w(u+b,v+c)[1]],busur=.35,salto=4.4+i*.4,tinggal=1)) for i,(a,h,b,c) in enumerate(KEP_)]
D(t,'satu_tebasan','pagi',[A(LOR,'kenshin',-.62,2.0,0,[[0,'tebas','lurus',{'dua':1,'mulut':0}],[1.2,'tebas','lurus',{'dua':1,'mulut':0}],[1.75,TURUN,'cepat']],muncul=.03,pindah=[[0,-1.7],[.10,0,'cepat'],[.5,.16,'cepat']],seret=[[0,9]]),A(LOR,'penjaga',.62,-.4,180,[[0,TJ],[TB,TJ],[TB+.12,'kaget','cepat']],hilang=TB+.10,seret=[[0,9]]),A(LOR,'jagaLepas',.62,-.4,180,[[0,'kaget'],[TB+.35,'kaget'],[TB+.8,'jongkok','masuk',{'alis':-.8}]],muncul=TB+.10)],LOR,[(0,(-.35,6.6),.5,[0,1.3,.8],50,-6),(.5,(-.3,6.1),.45,[0,1.3,.8],48,-5),(d,(-.2,5.7),.50,[0,1.25,.6],47,-2)],[(.05,'tebas_kilat',1.0),(TB,'hantam_pamungkas',1.0),(TB+.02,'renyah_3',.9),(TB+.04,'zirah_belah',1.0),(TB+.72,'besi_jatuh',.8),(TB+.55,'renyah_1',.5),(1.75,'kain_gesek',.3)],kabur=.4,goyang=.05,
  benda=lorong(b=-14)+keping(LOR,TB+.08,-.4,.62),henti=[[.08,3]],gambarBentur=[[TB+.02,'#dfe6ff',[.56,.42],1,2]],guncang=[[.05,.2,.04],[TB,.4,.08]],semburan=[debu(LOR,-.4,1.2,.05,.2,90,1.4)]+[percik(LOR,.62+(q-.5)*.9,-.2,2.3-q*1.7,TB,46,'#c8d4ff',.16,2.6) for q in (.1,.35,.6,.85)]+[debu(LOR,.62,-.4,TB+.06,.2,170,1.5,(.25,.9)),{**debu(LOR,.62,-.4,TB+.04,.16,120,1.0,(.25,.8)),'naik':1.4}],lampu=LL((1.5,1,'#ffa050',.3),(-1.4,3,'#8a9aff',.12),(1.2,-2.5,'#ffa050',.3)),rona=LAGA)
# ===== MESIN BERHENTI =====
t=T(28)-.1; m=T(28)+1.35
# --- putar pedang lalu sarungkan: tiga putaran cepat di tangan kanan, bilah masuk menyusuri sarung, "cekrek" ---
PT=lambda pu,**o:{**TURUN,'tr':[52,66],'th':5.55,'zr':15,'jr':'genggam','miringR':.05,'putar':pu,**o}
P3=6*math.pi
D(t,'putar_sarung','pagi',[A(LOR,'kenshin',-.72,.9,-58,[[0,PT(0,cabut=72)],[.10,PT(0,cabut=72),'lembut'],[.62,PT(P3,cabut=72),'lurus'],[.74,cb(72,cabut=72,mata=.6,putar=P3),'cepat'],[.76,cb(70,simpan=1,cabut=70,mata=.6,putar=P3)],[1.02,cb(12,simpan=1,cabut=12,mata=.55,putar=P3),'lembut'],[1.12,cb(12,simpan=1,cabut=12,mata=.55,putar=P3)],[1.18,cb(0,simpan=1,cabut=0,mata=.45,senyum=.5,putar=P3),'cepat']],toleh=[[0,-46],[9,-46]],pegang=GS(.76))],LOR,[(0,(.50,3.3),1.14,[-.98,1.08,.95],47,-3),(.74,(.42,3.0),1.10,[-.92,1.05,.95],44,-2),(m-t,(.30,2.6),1.06,[-.76,1.02,.95],37,0)],[(.10,'wus_cambuk',.8),(.30,'kelebat_petir',.45),(.46,'wus_cambuk',.7),(.80,'cabut_pedang',.35),(1.18,'sarung_masuk',1.0)],kabur=.45,goyang=.04,benda=lorong(b=-14)+keping(LOR,-9,-.4,.62),lampu=LL((1.5,1,'#ffa050',.28),(-1.4,3,'#8a9aff',.14)),rona=LAGA)
t=m; m=T(28)+2.85
D(t,'zirah_terbelah','pagi',[A(LOR,'jagaLepas',.45,-.6,-8,[[0,'jongkok','lembut',{'alis':-.9,'mata':1.2,'mulut':.4}],[.7,{**DDK,'hy':20,'kl':[30,40],'kr':[34,30],'alis':-.9,'mata':1.2,'mulut':.4,'kp':.05},'lembut']]),A(LOR,'kenshin',-.72,.9,-24,[[0,'tegak','lembut',{**GAGANG,'mata':.8}]],toleh=[[0,40],[9,40]],sarung=1)],LOR,[(0,(.2,5.6),1.0,[-.05,.95,0],44,3),(m-t,(.1,5.2),.95,[-.05,.95,0],43,0)],[(.1,'renyah_4',.4),(.9,'besi_jatuh',.45)],benda=lorong(b=-14)+[{**dict(jenis='kepingZirah',isi=dict(r=.30+.05*(i%3),h=.42+.08*(i%2)),b=i+2,di=LOR.w(.42+b,-.6+c),arah=40*i,naik=.20,rx=[1.3,-1.2,1.0][i%3],rz=.2*i)} for i,(a_,h,b,c) in enumerate(KEP_)],semburan=KL(-3,.05),lampu=LL(),rona=LAGA)
t=m; m2=T(28)+4.45
D(t,'mesin_melambat','pagi',[],PLZ,[(0,(.6,3.2),.8,[0,1.7,-1.2],54,4),(m2-t,(.4,2.9),.85,[0,1.75,-1.2],52,0)],[(.05,'kelebat_petir',.6),(.12,'gigi_putar',.6),(.55,'mesin_mati',.9),(.75,'dentam',.6),(1.4,'renyah_2',.4)],benda=[B(PLZ,'mesinUap',-1.0,-1.2,20),{**B(PLZ,'gigi',.75,-1.2,0,dict(r=1.25)),'y':1.55,'gerak':1,'putar':[[0,0],[.5,1.3,'lurus'],[1.1,2.1,'cepat'],[1.35,2.02,'lembut'],[1.6,2.05,'lembut']]},{**B(PLZ,'gigi',2.55,-1.5,0,dict(r=.75,n=12,w='#6a666c')),'y':2.45,'gerak':1,'putar':[[0,0],[.5,-2.2,'lurus'],[1.1,-3.5,'cepat'],[1.35,-3.36,'lembut']]}],kilat=[dict(dari=[PLZ.w(3,-1.6)[0],4.6,PLZ.w(3,-1.6)[1]],ke=[PLZ.w(-.8,-1.0)[0],2.2,PLZ.w(-.8,-1.0)[1]],tebal=.03,warna='#a8b4ff',kuat=2.2,cabang=4,jendela=[[.05,.12,2],[.22,.1,6]],tanah=1)],guncang=[[.7,.4,.03]],semburan=[percik(PLZ,.75,-1.0,1.6,.1,120,'#c8d4ff'),dict(jenis='asap',di=PLZ.w(-1.0,-1.2),naik=3.0,luas=[.2,.1,.2],n=60,umur=1.6,laju=[.1,1.4,0],sebar=.4,ukur=[.2,.9],warna='#d8d4d0',alfa=.4,henti=1.0),kabut(PLZ,0,-6)],awan=3,rona=LAGA)
t=m2; m=T(29)-.35; AMB.append((t,'suasana_sepi',.45))
D(t,'asap_terakhir','pagi',[],Lok(0,8,0,1),[(0,(-1.0,5),.5,[0,12,-40],56,0),(m-t,(-.6,3.4),.5,[0,14,-40],54,0)],[(.3,'angin_malam',.4)],semburan=[{**q,'henti':-.6} for q in cerobong(90,.5)],awan=0,rona=dict(gr=[1.06,.80,1,.4],grB=[.08,.09,.10],grT=[1.02,1.0,.97]),burung=1)
# ===== HANGAT =====
RONA[0]=HANGAT
SINAR=dict(terang=1.1,burung=1,awan=0)
t=m; m=T(29)+2.3; AMB.append((t,'suasana_hangat',.6))
D(t,'kota_jadi_sunyi','siang',[A(ANT,'b1',-.95,-1.2,74,lk('tegak',**HGT)),A(ANT,'b7',-.05,-1.35,-70,[[0,'tegak','lembut',HGT],[.8,'~ulur_tangan']]),A(ANT,'b6',1.35,-3.6,60,lk('tegak',**HGT)),A(ANT,'b4',2.2,-3.7,-60,[[0,'~angkat_bahu']])],ANT,[(0,(.7,4.4),1.4,[.15,1.2,-3],50,0),(m-t,(.5,3.7),1.4,[.15,1.2,-3],49,0)],[(.9,'kain_gesek',.3)],**SINAR)
t=m; m=T(30)-.12
D(t,'sudah_makan_belum_2','siang',[A(ANT,'b1',-.52,0,62,[[0,'tegak','lembut',HGT],[.35,{'hy':82,'cd':.16,'kl':[-10,0],'kr':[12,0],'tl':[-4,72],'tr':[44,92],'alis':-.2,'senyum':.7},'lembut']],pegang=dict(jenis='rotiGenggam',tangan='kanan')),A(ANT,'b5',.48,.05,-62,[[0,'lesu'],[.7,{'hy':84,'cd':-.02,'kp':.12,'kl':[-8,0],'kr':[9,0],'tl':[30,84],'tr':[34,86],'jl':'buka','jr':'buka','alis':-.4,'senyum':.6,'mata':1.15},'lembut']])],ANT,[(0,(.3,4.6),1.1,[0,1.02,0],40,0),(m-t,(.2,4.3),1.1,[0,1.03,0],40,0)],[(.45,'roti_bungkus',.5)],**SINAR)
HK=Lok(-1.5,56,.2,1)
t=m; d=T(31)-.05-t
D(t,'ayo_pulang_kenshin','siang',[A(HK,'kenshin',.55,0,-62,[[0,'tegak','lembut',{**GAGANG,'senyum':.6,'alis':.1}]],sarung=1),A(HK,'mika',-.6,.1,62,lk('tegak',alis=-.1,senyum=.2,mata=1.05))],HK,[(0,(-.05,4.1),1.4,[.0,1.24,0],41,0),(d,(0,3.8),1.4,[.02,1.25,0],41,0)],[],**SINAR)
t+=d; m=1.2
D(t,'belum_bisa','siang',[A(HK,'mika',-.6,.1,48,[[0,'tegak','lembut',{'alis':-.4,'senyum':-.1}],[.3,'geleng','lembut',{'mulut':0}],[.9,'tegap','lembut',{'alis':.5}]],toleh=[[0,14],[9,10]])],HK,[(0,(-.05,2.4),1.42,[-.54,1.34,.1],36,0),(m,(-.1,2.2),1.42,[-.54,1.35,.1],35,0)],[],**SINAR)
t+=m; d=T(32)-.12-t
D(t,'aku_tahu','siang',[A(HK,'mika',-.6,.1,40,[[0,'tegap','lembut',{'alis':.6}],[.6,{'hy':82,'cd':.12,'kl':[-14,0],'kr':[16,0],'tl':[-18,80],'tr':[42,84],'jr':'kepal','jl':'kepal','alis':1,'mata':.95},'cepat'],[2.2,{'hy':82,'cd':.04,'kl':[-14,0],'kr':[16,0],'tl':[-18,80],'tr':[24,82],'jr':'kepal','jl':'kepal','alis':1,'mata':.85},'lembut']],toleh=[[0,14],[1.9,14],[2.3,-40,'lembut'],[9,-40]],angin=-26)],HK,[(0,(.1,2.4),.65,[-.55,1.22,.1],44,4),(d,(-.05,2.05),.72,[-.56,1.28,.1],41,2)],[(.6,'kepal',.4)],**SINAR)
# ===== PETUNJUK =====
GB=Lok(-26,46,1,.12); t=T(32)-.12; m=T(32)+3.35
AK=[tarik(GB,n,f'g{i}',u,v,1.05,7,20) for i,(n,u,v) in enumerate([('b6',-.55,-2.2),('b1',1.25,-4.6),('b3',-.65,-7.6),('b6',1.2,-10.6)])]; AMB.append((t,'suasana_pabrik',.4))
MUAT=[dict(jenis='tumpuk',ikut=f'g{i}',maju=-1.35,samping=0,arah=0,di=[0,0],naik=.72,s=.55,b=i+1) for i in range(4)]
D(t,'gerobak_malam','malam',AK,GB,[(0,(1.8,3.2),1.5,[.05,.98,-1.6],52,0),(m-t,(1.6,5.6),1.45,[.0,.98,1.2],50,0)],[(.2,'gerobak_derit',.6),(1.7,'gerobak_derit',.55),(2.9,'gerobak_derit',.4)]+[(.25+i*.5,f'tapak_jalan_{i%4+1}',.35) for i in range(6)],benda=[gerobakTarik(f'g{i}',i+1) for i in range(4)]+MUAT,semburan=[kabut(GB,0,-3,al=.08)],lampu=[lampu(GB,-2,2.4,2.5,'#ffb060',.30),lampu(GB,2,2.4,-3,'#ffb060',.3)],terang=1.15,rona=DINGIN)
t=m; d=T(33)-.55-t; ME=Lok(26,12,0,1)
D(t,'tanda_tangan','malam',[],ME,[(0,(.28,.72),1.42,[.0,.72,.05],40,-6),(d,(.10,.50),1.20,[.045,.72,.075],28,-3)],[(.2,'kertas_balik',.7),(.95,'pena_gores',.7),(1.7,'hentak_judul',.8)],benda=[B(ME,'mejaMakan',0,0),{**B(ME,'catatan',0,.05,0),'y':.695,'rx':-1.5708},{**B(ME,'lentera',-.0,-.9)}],lampu=[lampu(ME,-.7,1.5,.2,'#ffb468',.07),lampu(ME,.8,1.8,-.6,'#6a8aff',.05)],terang=.9,kabur=.1,rona=dict(gr=[1.06,.95,1,.2],grB=[.03,.03,.05],grT=[1.03,1,.96]))
t+=d; d=T(34)-.1-t
GM={'hy':80,'cd':.08,'kp':.02,'kl':[-12,0],'kr':[12,0],'tl':[24,84],'tr':[28,84]}
D(t,'gunther_gemetar','malam',[gunther([[0,GM]]+[[round(.4+i*.09,3),{**GM,'cd':.14+(.02 if i%2 else -.01),'tr':[28+(3 if i%2 else -2),84]},'lurus'] for i in range(24)])],RG,[(0,(-.35,3.6),1.0,[.05,1.42,-.4],44,-4),(d,(-.2,2.9),1.05,[.05,1.48,-.4],40,-6)],[(.2,'detak_jantung',.6),(1.3,'detak_jantung',.6)],**ruang(.05))
t+=d; d=DURASI-t; AMB.append((t,'suasana_sepi',.5)); PA=Lok(1.6,54,-.1,1)
D(t,'suaranya_gemetar','senja',[A(PA,'mika',-.55,1.5,168,[[0,{'hy':84,'cd':-.05,'kp':.22,'kl':[-9,0],'kr':[10,0],'tl':[-8,74],'tr':[8,74],'alis':.6}],[1.5,{'hy':84,'cd':-.02,'kp':.18,'kl':[-9,0],'kr':[10,0],'tl':[-12,78],'tr':[14,80],'jl':'kepal','jr':'kepal','alis':1},'cepat']],angin=-28),A(PA,'kenshin',.62,1.35,-170,[[0,'tegak','lembut',{**GAGANG,'kp':.2}]],angin=-28,sarung=1)],PA,[(0,(.15,4.6),.62,[.05,2.4,-.6],58,0),(d,(.05,4.2),.7,[.05,2.55,-.6],54,0)],[(.1,'naik_tegang',.4),(1.55,'kepal',.5),(2.0,'hentak_judul',.7)],benda=[COR(PA,.05,-1.4,0)],awan=2,rona=dict(gr=[1.10,.95,1,.3],grB=[.05,.05,.09],grT=[1.06,1.0,.94]),semburan=[bara(PA,0,0,1.5,16)])

# ===== BEKAS BENTURAN: menetap di bidikan sesudahnya =====
_DR={a['drone']['nama']:a['drone'] for a in adegan}
def _cari(n): return next(v for k,v in _DR.items() if k.endswith(n))
def _titik(u,v): x,z=LOR.w(u,v); return [round(x,3),round(z,3)]
_darat=dict(jenis='retak',di=_titik(.1,-2.6),r=2.1,a=.4); _hantam=dict(jenis='retak',di=_titik(.2,.35),r=2.6,a=2.2)
_iris=dict(jenis='gores',di=_titik(.05,.7),r=3.2,a=1.15)
_urut=['mendarat','pedang_sekecil_itu','penghantar_petir','cabut_pedang','hindar_condong','hindar_runduk','hindar_samping','tahan','penjaga_menerjang','lenyap','satu_tebasan','putar_sarung','zirah_terbelah']
for _n in _urut:
    _i=_urut.index(_n); L=[dict(_darat,t=.41 if _n=='mendarat' else -1)]
    if _i>=_urut.index('hindar_samping'): L.append(dict(_hantam,t=H3+.02 if _n=='hindar_samping' else -1))
    if _n=='satu_tebasan': L+= [dict(_iris,t=.08),dict(jenis='irisan',di=_titik(.62,-.4),naik=1.65,r=1.9,a=.55,t=.06,sampai=TB+.08)]
    if _n in ('putar_sarung','zirah_terbelah'): L.append(dict(_iris,t=-1))
    _cari(_n)['bekas']=L
import copy as _cp
_Z=_cari('zirah_terbelah'); _P=_cari('putar_sarung')
_j=_cp.deepcopy(next(q for q in _Z['aktor'] if q.get('tokoh')=='jagaLepas')); _j['laku']=_j['laku'][:1]; _P['aktor'].append(_j)
_P['benda']=_cp.deepcopy(_Z['benda'])
