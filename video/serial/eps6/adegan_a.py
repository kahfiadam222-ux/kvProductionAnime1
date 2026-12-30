LIHAT=dict(lompat_peti=[.36,.46,.55,.66,.76],lenyap=[.62,.67,.70,.76],satu_tebasan=[.05,.6,.97])
def antre(z0=35,n=44,lajur=1,p=None,**k): return dict(jenis='antrean',di=[-2.4,z0],arah=0,isi=dict(jalur=p or [[0,0],[.5,20],[-.2,60],[.4,120]],n=n,lajur=lajur,**k))
PAPAN=dict(jenis='papanTabib',di=[-4.6,29.6],arah=0)
ASAP_JALAN=lambda al=.12: [kabut(ANT,0,-6,1.0,(9,1.2,6),50,al=al),kabut(ANT,0,14,1.0,(9,1.2,8),50,al=al)]
def baris(L,*q,**lk_):   # orang di depan antrean: (tokoh, z) menghadap rumah tabib
    O=[]
    for n,z in q: O.append(dict(kerja='tegak',nama=n,tokoh=n,di=[-2.4+(.12 if len(O)%2 else -.1),z],arah=180,angin=-12,lari=0,laku=lk_.get(n) or [[0,'lesu','lembut',{'kp':-.22,'mata':.6}]]))
    return O
# ===== KOTA =====
D(0,'kota_dari_atas','pagi',[],Lok(0,0,0,1),[(0,(26,118),40,[2,14,-30],54),(3.1,(18,92),31,[1,13,-32],52)],[(.0,'suasana_tempa',.6)],semburan=cerobong(150,.34)+[kabut(Lok(0,0,0,1),0,20,6,(50,3,40),70,al=.10,uk=(6,16))],awan=2)
t=2.75; d=5.35-t
D(t,'mika_memperbaiki','pagi',[A(PLZ,'mika',0,0,-36,[[0,BENGKEL],[.45,{**BENGKEL,'tr':[40,84],'cd':.28}],[.8,BENGKEL,'cepat'],[1.2,{**BENGKEL,'tr':[40,84],'cd':.28}],[1.55,{**BENGKEL,'kp':.04,'tr':[30,70],'tl':[20,70]},'lembut']],pegang=dict(jenis='kunciPas',tangan='kanan'),toleh=[[0,0],[1.5,0],[1.85,30,'cepat'],[4,30]])],PLZ,
  [(0,(.75,2.5),.95,[-.25,1.2,-.1],44,-4),(d,(.55,2.1),1.15,[-.15,1.28,-.1],41,-1)],[(.5,'tempa_besi',.45),(1.22,'tempa_besi',.4)],benda=[B(PLZ,'mesinUap',-1.75,-.55,35),{**B(PLZ,'gigi',2.4,-3.4,8),'y':1.4,'gerak':1,'putar':.8}],semburan=[percik(PLZ,-.62,.32,1.02,.48),percik(PLZ,-.62,.32,1.02,1.2,140),kabut(PLZ,0,-5)],lampu=[lampu(PLZ,-1.2,1.0,.8,'#ff8a3a',.35)])
t=5.35; d=T(1)-.08-t
D(t,'mika_di_tempa','pagi',[A(PLZ,'mika',.1,-2.2,8,[[0,JLN]],lari='sprint',pindah=lurus(1.25,d),toleh=[[0,18],[1.2,-14,'lembut'],[4,-14]])],PLZ,[(0,(-.5,1.7),.45,[.15,1.35,-2],56,3),(d,(-.2,4.2),.42,[.35,1.42,0],56,0)],[(.2+i*.46,f'tapak_jalan_{i%4+1}',.3) for i in range(6)],semburan=cerobong()+[kabut(PLZ,0,-6)],awan=2)
# ===== LAPAR =====
t=T(1)-.08; d=2.25; KR=Lok(-6,12,.25,1)
kj=lambda n,u,v,f:A(KR,n,u,v,62,[[round(i*.95+f+q,3),{**BENGKEL,'tr':[(18,150),(46,82)][j],'cd':(.05,.36)[j],'alis':-.1,'senyum':-.4},'cepat' if j else 'lembut'] for i in range(-1,3) for j,q in enumerate((.0,.42)) if i*.95+f+q>=0] or lk('tegak'),alat='w_palu')
D(t,'kerja_siang_malam','merah',[kj('b1',-1.05,.2,.1),kj('b6',.35,-.9,.45),kj('b4',1.5,-2.1,.75)],KR,[(0,(.9,4.9),.8,[.3,1.05,-.8],56,-4),(d,(.6,4.6),.9,[.3,1.05,-.8],54,-2)],[(.52,'tempa_besi',.5),(.87,'tempa_besi',.4),(1.17,'tempa_besi',.4),(1.5,'tempa_besi',.5)],benda=[B(KR,'landasan',-.42,.5,60),B(KR,'landasan',.98,-.6,60),B(KR,'landasan',2.1,-1.8,60),B(KR,'mesinUap',-2.4,-3.4,20)],semburan=[percik(KR,-.42,.5,.95,.52),percik(KR,.98,-.6,.95,.87),percik(KR,-.42,.5,.95,1.47),bara(KR,0,-1),kabut(KR,0,-4)],lampu=[lampu(KR,-.6,1.2,.6,'#ff8a3a',.4),lampu(KR,1.4,1.5,-1.4,'#ff8a3a',.35)],rona=DINGIN)
t+=d; d=T(2)-.1-t
DDK={'hx':-4,'hy':44,'cd':.24,'kp':-.30,'kl':[-24,0],'kr':[26,0],'tl':[18,50],'tr':[14,58],'alis':-.7,'senyum':-.9,'mata':.5}
D(t,'hampir_semua_lapar','pagi',[A(ROT,'b3',-1.0,0,14,[[0,DDK]]),A(ROT,'b2',0,.05,-4,[[0,DDK],[.9,{**DDK,'tl':[12,60],'tr':[10,60],'cd':.34},'lembut']]),A(ROT,'b5',.95,-.02,-16,[[0,{**DDK,'kp':-.12,'mata':.8}]])],ROT,[(0,(-.7,4.9),1.0,[-.05,.9,0],44,0),(d,(.1,4.5),1.0,[0,.9,0],43,0)],[],benda=[B(ROT,'bangku',-.0,-.05,0,dict(l=3.0)),B(ROT,'tumpuk',2.6,-1.6),B(ROT,'guci',-2.5,-1.0)],semburan=[kabut(ROT,0,-3)])
# ===== ROTI =====
RB=[B(ROT,'bangku',0,-.05,0,dict(l=2.2)),B(ROT,'tumpuk',2.9,-1.8),B(ROT,'mesinUap',-2.9,-2.4,25)]
def duduk(m=None,o=None,**k): return [A(ROT,'mika',-.52,0,22,m or [[0,{**DDK,'cd':.10,'kp':-.02,'mata':1,'alis':-.2,'senyum':.1}]],toleh=k.get('tm',[[0,26],[9,26]])),A(ROT,'otto',.52,0,-14,o or [[0,ROTI]],pegang=dict(jenis='rotiGenggam',tangan='kanan'),toleh=k.get('to',[[0,-6],[9,-6]]))]
RS=[kabut(ROT,0,-3)]; RL=[lampu(ROT,-1.8,1.4,-1.2,'#ff8a3a',.25)]
t=T(2)-.1; d=T(3)-.08-t
D(t,'mika_bertanya','pagi',duduk(m=[[0,{**DDK,'cd':.10,'kp':-.02,'mata':1,'alis':-.2,'senyum':.1}],[.5,{**DDK,'cd':.16,'kp':0,'tr':[34,84],'mata':1.1,'alis':-.3,'senyum':.2,'jr':'buka'},'lembut']]),ROT,[(0,(.2,4.3),1.12,[0,.98,0],40,0),(d,(.1,4.0),1.12,[0,.99,0],40,0)],benda=RB,semburan=RS,lampu=RL)
t+=d; m=1.35
D(t,'otto_menyimpan_roti','pagi',duduk(o=[[0,ROTI],[.7,{**ROTI,'tr':[20,92],'cd':.10,'kp':-.22},'lembut']],tm=[[0,20],[9,20]]),ROT,[(0,(.6,2.25),1.12,[.40,1.04,0],37,0),(m,(.58,2.1),1.12,[.40,1.05,0],36,0)],benda=RB,semburan=RS,lampu=RL)
t+=m; d=T(4)-.1-t
D(t,'aku_sudah_biasa','pagi',[A(ROT,'otto',.52,0,-14,[[0,{**ROTI,'tr':[20,88],'senyum':.5,'mata':.75,'alis':-.35}]],pegang=dict(jenis='rotiGenggam',tangan='kanan'),toleh=[[0,-20],[9,-22]])],ROT,[(0,(.30,1.75),1.14,[.48,1.12,0],32,0),(d,(.34,1.55),1.14,[.48,1.13,0],30,0)],benda=RB,semburan=RS,lampu=RL)
t=T(4)-.1; m=1.75
KASIR=Lok(-28,-3.1,.12,1)
D(t,'roti_cuma_segini','pagi',[A(ROT,'otto',.52,0,-14,[[0,{**ROTI,'tr':[30,66],'tl':[26,64]}],[.5,{**ROTI,'tr':[26,72],'tl':[30,70],'kp':-.3},'lembut']],pegang=dict(jenis='rotiGenggam',tangan='kanan'))],ROT,[(0,(.30,1.45),1.02,[.38,.86,.2],33,-3),(m,(.32,1.25),1.0,[.38,.88,.2],31,-3)],benda=RB,semburan=RS,lampu=RL)
t+=m; d=T(5)-.1-t
D(t,'harga_roti_naik','pagi',[A(KASIR,'b7',-.55,0,168,[[0,'lesu'],[.4,'~tadah']]),A(KASIR,'b5',.25,.15,176,lk('tengadah',mata=1.0,mulut=.1))],KASIR,[(0,(.95,2.9),.62,[-.1,1.25,-.6],50,3),(d,(.8,2.7),.62,[-.1,1.3,-.6],49,2)],semburan=[kabut(KASIR,0,-1.5,al=.08)],lampu=[lampu(KASIR,0,2,-1.6,'#ffb060',.3)])
# ===== ANTREAN =====
t=T(5)-.1; m=2.3
D(t,'antrean_panjang','pagi',[A(ANT,'mika',3.4,24,176,[[0,JLN],[1.3,JLN],[1.65,{**JLN,'cd':-.02,'mata':1.1},'lembut']],lari='sprint',pindah=[[0,0],[1.45,1.7,'lurus'],[1.8,1.85,'cepat']],toleh=[[0,8],[1.1,-22,'lembut'],[4,-22]])],ANT,[(0,(3.3,27.6),1.55,[2.0,1.3,12],52,0),(m,(3.4,26.8),1.5,[1.7,1.25,10],51,0)],[(.2+i*.46,f'tapak_jalan_{i%4+1}',.28) for i in range(3)],benda=[antre(30,30),PAPAN],semburan=ASAP_JALAN(.16)+cerobong(40,.35),awan=2)
t+=m; d=T(6)-.06-t
D(t,'mika_heran','pagi',[A(KEP,'mika',-1.0,1.4,18,lk('tegak',mata=1.12,alis=-.35,senyum=-.2),toleh=[[0,30],[.7,4,'lembut'],[5,0]])]+baris(KEP,('b1',33.4),('b2',34.6),('b6',35.9)),KEP,[(0,(-.75,3.5),1.42,[-.86,1.34,1.4],36,0),(d,(-.8,3.15),1.42,[-.88,1.36,1.4],34,0)],benda=[antre(37.2,30)],semburan=ASAP_JALAN(.10),dof=dict(sasar='mika',tinggi=1.3,rentang=1.2,kuat=9))
TBB=lambda laku=None,**k: A(KEP,'tabib',1.15,2.2,-52,laku,**k)
MKB=lambda laku=None,**k: A(KEP,'mika',-.35,2.3,52,laku,**k)
DEP=lambda: baris(KEP,('b1',33.6),('b2',34.8),('b6',36.0))
KBK=[antre(37.2,34),PAPAN]
t=T(6)-.06; d=T(7)-.08-t
D(t,'antre_obat_ya','pagi',[TBB(lk('dengar',alis=-.4)),MKB([[0,'tegak','lembut',{'tr':[14,78]}],[.35,{'hy':84,'cd':.10,'kl':[-10,0],'kr':[12,0],'tl':[-4,72],'tr':[38,96],'jr':'buka','alis':-.3,'senyum':.2},'lembut']])],KEP,[(0,(.3,7.5),1.3,[.4,1.08,2.2],40,0),(d,(.35,7.2),1.3,[.4,1.09,2.2],40,0)],benda=KBK,semburan=ASAP_JALAN(.10))
t+=d; d=T(8)-.1-t
D(t,'minta_disuntik_mati','pagi',[TBB([[0,'tegak','lembut',{**SED,'mata':.7}],[1.1,'lesu','lembut',{'mata':.55,'kp':-.16,**SED}]],toleh=[[0,8],[1.0,-6,'lembut'],[5,-6]])],KEP,[(0,(.15,3.75),1.42,[1.1,1.38,2.2],35,0),(d,(.3,3.45),1.42,[1.12,1.4,2.2],32,0)],[(1.15,'detak_jantung',.4)],benda=KBK,semburan=ASAP_JALAN(.08),dof=dict(sasar='tabib',tinggi=1.35,rentang=1.0,kuat=11))
t=T(8)-.1; m=2.35
ZK=lambda x,z:(-(x+2.4),32-z)
def depan(z0,z1,dx=1.7,dz=3.6,h=1.40,f=(42,41),dur=1): return [(0,ZK(-2.4+dx,z0-dz),h,[0,1.24,32-z0],f[0],0),(dur,ZK(-2.4+dx,z1-dz),h,[0,1.24,32-z1],f[1],0)]
D(t,'wajah_mereka','pagi',baris(KEP,('b3',35.0),('b4',37.2),('b1',39.4),('b7',41.6),b4=lk('lesu',kp=-.10,mata=.8),b7=lk('lesu',kp=-.2,mata=.45),b3=lk('lesu',kp=-.12,mata=.6)),KEP,depan(35.0,39.4,dur=m),[],benda=[antre(43.4,24)])
t+=m; d=T(9)-.1-t
D(t,'semuanya_ditolak','pagi',[TBB([[0,'geleng'],[.5,{'hy':84,'cd':.10,'kl':[-12,0],'kr':[14,0],'tl':[-6,74],'tr':[44,110],'jr':'ulur','alis':-.6,'senyum':-.3},'lembut']]),A(KEP,'b2',-.05,2.3,42,lk('lesu',kp=-.2))],KEP,[(0,(-.2,6.5),1.25,[.55,1.1,2.2],40,0),(d,(-.1,6.2),1.25,[.55,1.11,2.2],40,0)],benda=KBK,semburan=ASAP_JALAN(.10))
t=T(9)-.1; d=T(10)-.12-t
D(t,'tugasku_menyembuhkan','pagi',[TBB([[0,'tegap','lembut',{'alis':.3}],[1.9,'tegap','lembut',{'alis':-.3,'tr':[30,106],'jr':'buka','jl':'lemas'}]],toleh=[[0,-4],[9,0]])],KEP,[(0,(.55,4.4),.75,[1.12,1.2,2.2],42,2),(d,(.62,4.05),.80,[1.12,1.26,2.2],40,0)],benda=KBK,semburan=ASAP_JALAN(.08))
# ===== GUNTHER =====
IST=Lok(3,-4,0,1); COR=lambda L,u,v,ar=0:B(L,'corong',u,v,ar)
t=T(10)-.12; m=3.2
D(t,'istana_penguasa','pagi',[],IST,[(0,(.8,1.2),.5,[-2.0,8.2,-22],62,-3),(m,(.4,-1.0),.5,[-2.4,8.8,-22],60,-1)],[(.4,'dentam',.5)],benda=[COR(IST,1.9,-6.5,-20)],semburan=cerobong(110,.5),awan=3)
RG=Lok(24,14,0,1); 
def gunther(laku,**k): return dict(kerja='tegak',nama='gunther',di=RG.w(.15,-.2),arah=RG.a(155),angin=0,laku=laku,lari=0,siluet=dict(rupa='pengintai',kabur=.012,aura=.0,tebal=.004,rapi=1,dasar=0,mata='#000000',kMata=0,asap=0),**k)
def ruang(al=.06): return dict(benda=[{**B(RG,'jendelaKuasa',0,-1.7),'y':1.75},B(RG,'dindingPabrik',-2.0,-2.0,0,dict(lampu=0,h=5)),B(RG,'dindingPabrik',2.0,-2.0,0,dict(lampu=0,h=5)),B(RG,'mejaMakan',.1,.75),{**B(RG,'mikrofon',.45,.75),'y':.70}],semburan=[kabut(RG,0,.2,.6,(2,.7,.8),26,'#c88a50',al,(.4,1.2))],terang=.34,rona=dict(gr=[1.02,.75,1,.3],grB=[.02,.02,.04],grT=[1.05,.98,.92]))
t+=m; d=T(11)-.05-t
D(t,'cuma_suaranya','malam',[gunther(lk('tegap'))],RG,[(0,(-.55,4.4),1.0,[0,1.45,-.4],48,2),(d,(-.35,3.7),1.05,[0,1.5,-.4],46,0)],[(.2,'naik_tegang',.35)],**ruang())
t=T(11)-.05; m=2.45
PL=Lok(-3,17,0,1)
D(t,'pengeras_suara','pagi',[],PL,[(0,(.9,2.6),2.6,[0,4.15,0],44,6),(m,(.6,2.1),2.75,[0,4.15,0],40,4)],[(.0,'hentak_judul',.35)],benda=[COR(PL,0,0)],guncang=[[0,2.4,.008]],semburan=cerobong(80,.45),awan=3)
t+=m; d=T(12)-.1-t
TG=lambda n,u,v,ph,tl=0:A(PL,n,u,v,ph,lk('tengadah',mulut=.12,senyum=-.6,kl=[-7,0],kr=[8,0],tl=[-6,74],tr=[6,74]),toleh=[[0,tl],[9,tl]])
D(t,'semua_mendongak','pagi',[TG('b4',-.62,.1,10),TG('b1',.25,-.45,0),TG('b5',1.0,.25,-14),TG('b7',-1.35,-.9,14)],PL,[(0,(-.1,3.9),2.5,[-.05,1.05,-.2],46,0),(d,(-.05,3.7),2.6,[-.05,1.07,-.2],45,0)],semburan=[kabut(PL,0,-3,al=.12)])
t=T(12)-.1; d=T(13)-.08-t
D(t,'jadi_tiga_ratus','pagi',[],ANT,[(0,(6.2,-3.5),1.5,[-1.5,1.5,22],58,0),(d,(5.0,-2.6),2.3,[-1.2,1.2,22],58,0)],[(.2,'dentam',.4)],benda=[antre(30,300,3,lebar=.8),PAPAN],semburan=ASAP_JALAN(.14),awan=3)
t+=d; d=T(14)-.08-t
CR=Lok(1.6,50,-.2,1)
D(t,'antrean_itu_tidak_ada','pagi',[],CR,[(0,(1.2,3.4),1.5,[-1.2,3.0,-3],56,7),(d,(1.0,3.0),1.4,[-1.2,3.1,-3],54,5)],[],benda=[COR(CR,.1,-.3,8),antre(30,300,3,lebar=.8)],guncang=[[0,3,.006]],semburan=ASAP_JALAN(.12),awan=3)
t+=d; m=2.7
EMP=[antre(24,560,5,p=[[0,0],[1.5,40],[0,110]],lebar=.9),{**antre(24,300,4,p=[[3.6,0],[4.6,75]],lebar=.9,benih=4)},dict(jenis='antrean',di=[0,46],arah=90,isi=dict(jalur=[[0,-8],[0,-70]],n=240,lajur=4,benih=6)),dict(jenis='antrean',di=[0,46],arah=90,isi=dict(jalur=[[0,8],[0,70]],n=240,lajur=4,benih=7))]
D(t,'empat_ribu','pagi',[],ANT,[(0,(7,-13),9,[.5,1,14],60,0),(m,(5,-17),15,[.5,0,16],60,0)],[(.1,'dentam',.6)],benda=EMP,semburan=ASAP_JALAN(.10),awan=3)
t+=m; m=2.55
D(t,'bukan_cuma_lapar','pagi',baris(KEP,('b7',38.4),('b1',40.4),b7=lk('lesu',kp=-.12,mata=.5)),KEP,depan(38.4,38.4,.9,2.7,1.40,(33,29),m),[(.5,'detak_jantung',.35)],benda=[antre(42.0,30)],dof=dict(sasar='b7',tinggi=1.35,rentang=.9,kuat=11))
t+=m; d=T(15)-.55-t
D(t,'tak_ada_yang_mengaku','pagi',[A(ANT,'mika',.9,8.5,20,[[0,'tegak','lembut',SED],[1.2,'tegap','lembut',{'alis':.5,'senyum':-.6}]],toleh=[[0,-24],[1.1,14,'lembut'],[9,14]])]+baris(ANT,('b6',38.4),('b2',39.7),('b1',41.0)),ANT,[(0,(2.3,12.8),1.35,[.55,1.15,8],44,0),(d,(2.0,12.1),1.38,[.6,1.2,8],42,0)],benda=[antre(42.6,40),antre(20,14)],semburan=ASAP_JALAN(.12),awan=3)
# ===== PAK OTTO =====
OT=Lok(-2.4,52,1,.35)
OL=[[0,{'hy':78,'cd':.20,'kp':-.34,'kl':[-12,0],'kr':[12,0],'tl':[2,68],'tr':[10,68],'alis':-.8,'senyum':-.8,'mata':.4}]]
JAR=[antre(54.4,30),antre(36,13)]
def oa(l=None,ph=-50,**k): return A(OT,'otto',0,0,ph,l or OL,**k)
t=T(15)-.55; d=T(16)-.12-t
D(t,'ada_pak_otto','pagi',[oa(ph=-30)],OT,[(0,(.6,4.4),1.25,[.1,1.05,0],44,0),(d,(-.3,2.9),1.3,[0,1.18,0],38,0)],[(.9,'detak_jantung',.4)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.10)],dof=dict(sasar='otto',tinggi=1.3,rentang=1.2,kuat=9))
MA=lambda l=None,**k: A(OT,'mika',-1.05,.35,58,l,**k)
t=T(16)-.12; d=T(17)-.08-t
D(t,'ayo_pulang','pagi',[MA([[0,'tegak','lembut',{**SED,'mata':1.1}],[.3,{'hy':83,'cd':.14,'kl':[-10,0],'kr':[14,0],'tl':[-4,72],'tr':[44,104],'jr':'ulur','alis':-.7,'senyum':-.3,'mata':1.1},'lembut']]),oa(ph=-46)],OT,[(0,(-.55,4.9),1.3,[-.5,1.1,.1],38,0),(d,(-.55,4.7),1.3,[-.5,1.1,.1],38,0)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.10)])
t+=d; d=T(18)-.08-t
D(t,'aku_cuma_beban','pagi',[oa([[0,{**OL[0][1]}],[1.5,{**OL[0][1],'kp':-.44,'mata':.22,'cd':.26},'lembut']],ph=-22)],OT,[(0,(-.42,1.85),1.28,[-.02,1.26,0],34,0),(d,(-.38,1.62),1.28,[-.02,1.26,0],31,0)],[(1.5,'napas',.4)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.08)],dof=dict(sasar='otto',tinggi=1.3,rentang=.9,kuat=11))
t+=d; d=T(19)-.1-t
D(t,'siapa_yang_nyisain_roti','pagi',[MA([[0,'tegak','lembut',{'alis':-.6,'mata':1.05}],[1.5,{'hy':83,'cd':.08,'kl':[-10,0],'kr':[12,0],'tl':[-2,72],'tr':[20,104],'jr':'buka','alis':-.75,'senyum':-.1,'mata':.95},'lembut']],toleh=[[0,0],[9,0]])],OT,[(0,(-.25,2.2),1.42,[-1.0,1.36,.35],36,0),(d,(-.35,1.85),1.42,[-1.02,1.38,.35],33,0)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.08)],dof=dict(sasar='mika',tinggi=1.35,rentang=.9,kuat=10))
# ===== DUDUK DI SEBELAHNYA =====
TNH={'hx':-6,'hy':20,'cd':.12,'kp':-.12,'kl':[22,34],'kr':[30,30],'tl':[26,46],'tr':[32,48],'alis':-.3,'senyum':0,'mata':.8}
KRB=[B(OT,'bangku',0,1.02,0,dict(l=2.1))]+JAR
OD=lambda l=None,**k:A(OT,'otto',.46,1.1,-10,l or [[0,DDK]],**k)
MD=lambda l=None,**k:A(OT,'mika',-.46,1.1,12,l or [[0,{**DDK,'cd':.10,'kp':-.04,'mata':.95,'alis':-.2,'senyum':.2}]],**k)
t=T(19)-.1; d=T(20)-.1-t
D(t,'duduk_di_sebelahnya','pagi',[MD([[0,{**DDK,'hy':74,'cd':.2,'kp':-.05}],[.7,{**DDK,'cd':.10,'kp':-.04,'mata':.9,'alis':-.2,'senyum':.2},'lembut']],toleh=[[0,0],[1.4,0],[1.9,26,'lembut'],[9,26]]),OD()],OT,[(0,(-.9,5.4),1.05,[0,.95,1.0],42,0),(d,(-.6,4.8),1.05,[0,.95,1.0],41,0)],benda=KRB,semburan=[kabut(OT,0,-2.6,al=.08)])
t+=d; m=T(20)+2.35
D(t,'sudah_makan_belum','pagi',[MD([[0,{**DDK,'cd':.12,'kp':.02,'mata':1,'alis':-.4,'senyum':.45}]],toleh=[[0,24],[9,26]])],OT,[(0,(-.05,2.7),1.12,[-.44,1.08,1.1],35,0),(m-t,(-.1,2.45),1.12,[-.44,1.09,1.1],33,0)],benda=KRB,semburan=[kabut(OT,0,-2.6,al=.08)],dof=dict(sasar='mika',tinggi=1.1,rentang=.8,kuat=10))
t=m; m=T(21)+2.55
D(t,'tak_ada_yang_menanya','pagi',[OD([[0,DDK],[1.2,{**DDK,'kp':-.12,'mata':.9,'alis':-.9,'senyum':.05,'mulut':0,'cd':.14},'lembut'],[2.7,{**DDK,'kp':-.16,'mata':.55,'alis':-.8,'mulut':0,'senyum':.5,'cd':.14},'lembut']],toleh=[[0,8],[1.2,-20,'lembut'],[9,-20]])],OT,[(0,(.2,2.9),1.1,[.44,1.05,1.1],33,0),(m-t,(.25,2.5),1.1,[.44,1.07,1.1],30,0)],benda=KRB,semburan=[kabut(OT,0,-2.6,al=.06)],rona=DINGIN,dof=dict(sasar='otto',tinggi=1.1,rentang=.8,kuat=10))
t=m; d=T(22)-.35-t
D(t,'keluar_dari_antrean','pagi',[A(OT,'otto',.35,.5,-4,[[0,'~jalan_lelah',4]],pindah=lurus(.75,d)),A(OT,'mika',-.4,.35,4,[[0,JLN]],lari='sprint',pindah=lurus(.75,d),toleh=[[0,22],[9,22]])],OT,[(0,(-.3,4.7),.8,[0,1.05,.5],46,0),(d,(-.3,6.0),.85,[0,1.05,1.8],46,0)],[(.3+i*.55,f'tapak_jalan_{i%4+1}',.28) for i in range(4)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.10)],rona=DINGIN)
