LIHAT=dict(putar_sarung=[.1,.14,.18,.22,.26,.30,.34,.38,.54,.7,.85,.98],cabut_pedang=[.1,.3,.45,.6,.68,.72,.8,.97],hindar_condong=[.1,.27,.33,.45,.95],hindar_runduk=[.1,.24,.3,.45,.95],hindar_samping=[.22,.27,.3,.34,.42],jalan_buntu=[.8,.95],mendarat=[.05,.15,.9],kerja_siang_malam=[.02,.12,.28,.36],harga_roti_naik=[.05,.30,.36,.85],kejar_depan=[.15,.3,.45,.6,.75,.9],lompat_peti=[.36,.46,.55,.66,.76],lenyap=[.62,.67,.70,.76],satu_tebasan=[.02,.04,.06,.1,.3,.6,.75,.97])
def antre(z0=35,n=44,lajur=1,p=None,**k): return dict(jenis='antrean',di=[-2.4,z0],arah=0,isi=dict(jalur=p or [[0,0],[.5,20],[-.2,60],[.4,120]],n=n,lajur=lajur,**k))
PAPAN=dict(jenis='papanTabib',di=[-4.6,29.6],arah=0)
ASAP_JALAN=lambda al=.12: [kabut(ANT,0,-6,1.0,(9,1.2,6),50,al=al),kabut(ANT,0,14,1.0,(9,1.2,8),50,al=al)]
def baris(L,*q,**lk_):   # orang di depan antrean: (tokoh, z) menghadap rumah tabib
    O=[]
    for n,z in q: O.append(dict(kerja='tegak',nama=n,tokoh=n,di=[-2.4+(.12 if len(O)%2 else -.1),z],arah=180,angin=-12,lari=0,laku=lk_.get(n) or [[0,'lesu','lembut',{'kp':-.22,'mata':.6}]]))
    return O
# ===== KOTA =====
# --- kilas Episode 5: bidikan aslinya, warnanya dipudarkan supaya terbaca sebagai ingatan ---
import copy; E5=json.load(open('/home/user/kvproductionanime1/video/serial/eps5/serial_eps5.json')); SRC=json.load(open(S+'kilas.json')); PUDAR=dict(gr=[1.10,.42,1,.5],grB=[.10,.09,.08],grT=[1.06,1.0,.92])
for q in ('ayah','ibu','darsa','kai','kakak'): tokoh.setdefault(q,E5['tokoh'][q])
def kilas(i,t0,j,label=None):
    a=copy.deepcopy(E5['adegan'][i]); a.update(mulai=round(t0,3),potong=1,gr=dict(PUDAR),eps5=1); a['drone'].update(nama='00_kilas_'+'ab'[j],wilayah='dlaga'); w0=SRC[j]-BUKA[j]['a']+t0   # detik rekaman lama saat bidikan ini mulai
    for w in a['drone']['aktor']:
        if w.get('bicara'): w['bicara']['t0']=round(-w0,3); w['bicara'].pop('alis',None)
    if label: a['lokasi']=label
    adegan.append(a)
kilas(30,0,0,['Sebelumnya...','Dlaga']); kilas(58,BUKA[1]['a']-.12,1)
t=BUKA[2]['a']-.35
D(t,'kota_dari_atas','pagi',[],Lok(0,0,0,1),[(0,(26,118),40,[2,14,-30],54),(3.1,(18,92),31,[1,13,-32],52)],[(.5,'peluit_pabrik',.45)],semburan=cerobong(150,.34)+[kabut(Lok(0,0,0,1),0,20,6,(50,3,40),70,al=.10,uk=(6,16))],awan=2)
adegan[-1]['lokasi']=['Beberapa hari kemudian','Tempa, kota pabrik']; AMB+=[(0,'suasana_dlaga',.3),(t,'suasana_pabrik',.75)]
t=T(0)-.15; GBS=Lok(-26,46,1,.12)
def tarik(L,n,nama,u,v,laju=.95,d=7,ke=20,**k):   # orang menarik gerobak: berdiri di antara dua gagang, telapak melingkari kayunya
    return dict(kerja='gerobak',nama=nama,tokoh=n,angin=-12,jalur=[L.w(u,v-3),L.w(u,v+ke)],tempuh=[[0,3],[d,3+laju*d,'lurus']],tarik={'y':103},**k)
def gerobakTarik(nama,b=1,**k): return dict(jenis='gerobak',ikut=nama,maju=-1.08,samping=.0375,arah=180,di=[0,0],s=.75,b=b,**k)
D(t,'jalan_pabrik','pagi',[tarik(GBS,'b1','g0',-.25,.2),A(GBS,'b4',1.25,-1.2,4,[[0,JLN]],lari='sprint',pindah=lurus(1.15,2.75)),A(GBS,'b6',-1.7,2.6,180,[[0,JLN]],lari='sprint',pindah=lurus(1.2,2.75))],GBS,
  [(0,(1.7,4.7),1.15,[-.05,1.0,.2],50,-2),(2.75,(1.2,5.9),1.05,[-.05,1.0,2.4],48,0)],[(.35,'gerobak_derit',.5),(1.7,'gerobak_derit',.45),(1.1,'uap_desis',.4)]+[(.2+i*.43,f'tapak_jalan_{i%4+1}',.35) for i in range(6)],benda=[gerobakTarik('g0')],semburan=[kabut(GBS,0,-4)],awan=2)
t=T(0)+2.55; d=2.5
MK={**BENGKEL,'cd':.26,'kp':.04,'tl':[42,96],'zl':6,'mata':.95}
D(t,'mika_memperbaiki','pagi',[A(PLZ,'mika',.1,0,-38,[[0,{**MK,'tr':[46,112]}],[.45,{**MK,'tr':[42,96],'cd':.30},'cepat'],[.8,{**MK,'tr':[46,112]},'lembut'],[1.2,{**MK,'tr':[42,96],'cd':.30},'cepat'],[1.6,{**BENGKEL,'cd':.05,'kp':.06,'tr':[26,72],'tl':[14,74]},'lembut']],pegang=dict(jenis='kunciPas',tangan='kanan'),toleh=[[0,10],[1.5,10],[1.85,40,'cepat'],[4,40]])],PLZ,
  [(0,(.9,2.6),1.0,[-.25,1.12,0],44,-3),(d,(.7,2.2),1.15,[-.15,1.24,0],41,0)],[(.42,'kunci_putar' if 'kunci_putar' in KATALOG else 'gigi_putar',.5),(1.18,'pipa_getar',.45),(1.45,'uap_desis',.4)],benda=[{**B(PLZ,'mesinUap',-1.25,.30,60)},{**B(PLZ,'gigi',2.4,-3.4,8),'y':1.4,'gerak':1,'putar':.8}],semburan=[percik(PLZ,-.42,.36,1.0,.45,60),percik(PLZ,-.42,.36,1.0,1.2,80),kabut(PLZ,0,-5)],lampu=[lampu(PLZ,-1.0,1.4,1.2,'#ffb070',.2)])
AMB.append((t,'suasana_bengkel',.45))
t+=d; d=T(1)-.08-t; AMB.append((t,'suasana_pabrik',.6))
D(t,'mika_di_tempa','pagi',[A(PLZ,'mika',.1,-2.2,8,[[0,JLN]],lari='sprint',pindah=lurus(1.25,d),toleh=[[0,18],[1.2,-14,'lembut'],[4,-14]])],PLZ,[(0,(-.5,1.7),.45,[.15,1.35,-2],56,3),(d,(-.2,4.2),.42,[.35,1.42,0],56,0)],[(.2+i*.46,f'tapak_jalan_{i%4+1}',.3) for i in range(6)],semburan=cerobong()+[kabut(PLZ,0,-6)],awan=2)
# ===== LAPAR =====
t=T(1)-.08; d=2.25; KR=Lok(-6,12,.25,1); AMB.append((t,'suasana_bengkel',.7))
# penempa: landasan tepat .60 m di depan badan, kepala palu jatuh di besi membara, tang menjepit ujung besinya
AR=50; FU,FV=math.sin(math.radians(AR)),math.cos(math.radians(AR)); PALU=[('b1',-.95,.35,.10),('b6',.35,-1.0,.42),('b4',1.55,-2.3,.72)]
PK0={**BENGKEL,'lurus':.4,'kl':[-22,0],'kr':[20,0],'tl':[33,76],'zl':12,'jl':'genggam','jr':'genggam','alis':.55,'senyum':-.35,'mata':.9,'miringR':.0,'zr':3}
def kj(n,u,v,f):
    K=[]
    for i in range(-1,4):
        for q,p,m in ((0,{'tr':[-4,144],'th':2.2,'cd':.06,'hy':81,'kp':-.12},'lembut'),(.16,{'tr':[-8,146],'th':2.35,'cd':.03,'hy':82,'kp':-.12},'lembut'),(.26,{'tr':[33,80],'th':.0,'cd':.40,'hy':75,'kp':-.16},'cepat'),(.36,{'tr':[33,83],'th':.05,'cd':.39,'hy':75,'kp':-.16},'lembut')):
            x=round(i*.95+f+.26+q,3)
            if x>=0: K.append([x,{**PK0,**p},m])
    if K[0][0]>0: K.insert(0,[0,{**PK0,'tr':[-4,144],'th':2.2,'cd':.05,'hy':81}])
    return A(KR,n,u,v,AR,K,alat='w_palu',pegang=dict(jenis='tangApi',tangan='kiri',ke=[.90,-.10,.42]))
PUKUL=[round(i*.95+f+.52,3) for _,u,v,f in PALU for i in range(-1,3) if 0<i*.95+f+.52<d]
D(t,'kerja_siang_malam','pagi',[kj(*q) for q in PALU],KR,[(0,(.55,3.7),1.1,[-.30,.92,0],54,-2),(d,(.25,3.4),1.12,[-.28,.92,0],52,0)],[(x,'tempa_'+'ab'[i%2],(.75,.5,.35)[i//2 if i<6 else 2]) for i,x in enumerate(PUKUL)]+[(.7,'uap_desis',.35)],
  benda=[B(KR,'landasan',u+.60*FU,v+.60*FV,AR+90) for _,u,v,_ in PALU]+[B(KR,'mesinUap',-2.4,-3.4,20)],semburan=[percik(KR,u+.60*FU,v+.60*FV,.71,x,90) for _,u,v,f in PALU for x in [round(i*.95+f+.52,3) for i in range(-1,3)] if 0<x<d]+[bara(KR,0,-1.5),kabut(KR,0,-4)],lampu=[lampu(KR,-.2,1.0,1.6,'#ff9a50',.14),lampu(KR,1.9,1.4,-1.2,'#ff8a3a',.16)],rona=DINGIN)
t+=d; d=T(2)-.1-t; AMB.append((t,'suasana_pabrik',.35))
D(t,'hampir_semua_lapar','pagi',[A(ROT,'b3',-.86,0,16,[[0,DDK]]),A(ROT,'b2',0,.0,-4,[[0,DDK],[.9,{**DDK,'tl':[13,64],'tr':[14,66],'zl':5,'zr':5,'cd':.32,'mata':.6},'lembut']]),A(ROT,'b5',.80,-.0,-18,[[0,{**DDK,'kp':-.08,'mata':1,'tl':[24,56],'tr':[25,56]}]])],ROT,[(0,(-2.6,4.3),1.5,[-.05,.78,.1],43,0),(d,(-2.0,4.3),1.45,[-.02,.78,.1],42,0)],[],benda=[B(ROT,'bangku',-.0,-.05,0,dict(l=3.0)),B(ROT,'tumpuk',2.6,-1.6),B(ROT,'guci',-2.5,-1.0)],semburan=[kabut(ROT,0,-3)])
# ===== ROTI =====
RB=[B(ROT,'bangku',0,-.05,0,dict(l=2.2)),B(ROT,'tumpuk',2.9,-1.8),B(ROT,'mesinUap',-2.9,-2.4,25)]
MKD={**DDK,'cd':.08,'kp':0,'mata':1.05,'alis':-.3,'senyum':.1}
def duduk(m=None,o=None,**k): return [A(ROT,'mika',-.56,.02,44,m or [[0,MKD]],toleh=k.get('tm',[[0,26],[9,26]])),A(ROT,'otto',.56,.02,-42,o or [[0,ROTI]],pegang=dict(jenis='rotiGenggam',tangan='kanan'),toleh=k.get('to',[[0,-24],[9,-24]]))]
RS=[kabut(ROT,0,-3)]; RL=[lampu(ROT,-1.8,1.4,-1.2,'#ff8a3a',.25)]
t=T(2)-.1; d=T(3)-.08-t
D(t,'mika_bertanya','pagi',duduk(m=[[0,MKD],[.45,{**MKD,'cd':.14,'tr':[42,92],'jr':'buka','alis':-.45,'mata':1.1},'lembut'],[1.7,{**MKD,'cd':.12,'tr':[38,82],'jr':'buka','alis':-.45,'mata':1.1},'lembut']],o=[[0,{**ROTI,'kp':-.02}],[1.2,{**ROTI,'kp':-.14},'lembut']]),ROT,[(0,(.25,4.2),1.15,[0,.96,0],40,0),(d,(.1,3.9),1.15,[0,.97,0],40,0)],[(.5,'duduk_kayu',.25)],benda=RB,semburan=RS,lampu=RL)
t+=d; m=1.35
D(t,'otto_menyimpan_roti','pagi',duduk(o=[[0,ROTI],[.5,{**ROTI,'tr':[25,80],'tl':[27,72],'cd':.08,'kp':-.04,'senyum':.25,'alis':-.5},'lembut']]),ROT,[(0,(-.35,2.5),1.18,[.36,1.02,0],38,0),(m,(-.30,2.3),1.18,[.38,1.03,0],37,0)],[(.45,'roti_bungkus',.5)],benda=RB,semburan=RS,lampu=RL)
t+=m; d=T(4)-.1-t
D(t,'aku_sudah_biasa','pagi',[A(ROT,'otto',.56,.02,-42,[[0,{**ROTI,'tr':[25,80],'tl':[27,72],'senyum':.55,'mata':.9,'alis':-.5,'kp':-.02}]],pegang=dict(jenis='rotiGenggam',tangan='kanan'),toleh=[[0,-14],[9,-16]])],ROT,[(0,(-.32,1.75),1.16,[.46,1.12,0],33,0),(d,(-.28,1.55),1.16,[.46,1.13,0],31,0)],benda=RB,semburan=RS,lampu=RL)
t=T(4)-.1; m=1.35
D(t,'roti_cuma_segini','pagi',[A(ROT,'otto',.56,.02,-14,[[0,{**ROTI,'tr':[38,76],'tl':[36,74],'zl':6,'zr':6,'kp':-.26,'senyum':-.5,'mata':.75}]],pegang=dict(jenis='rotiGenggam',tangan='kanan'))],ROT,[(0,(.30,1.45),1.12,[.40,.86,.3],34,-3),(m,(.32,1.30),1.10,[.40,.87,.3],32,-3)],benda=RB,semburan=RS,lampu=RL)
# --- beli roti: penjual di balik meja, koin pindah tangan, roti diterima tepat di telapak ---
t+=m; d=T(5)-.1-t; LP=Lok(-28,-3.1,.12,1); AMB.append((t,'suasana_ramai',.55))
JL={'hy':84,'cd':.10,'kl':[-9,0],'kr':[11,0],'tl':[8,72],'tr':[12,74],'alis':-.3,'senyum':-.3}; TKR=1.15   # detik roti berpindah tangan
PJ=[[0,{**JL,'tr':[34,98],'jr':'genggam','zr':8}],[.55,{**JL,'tr':[34,98],'zr':8,'kp':-.06}],[1.0,{**JL,'cd':.16,'tr':[52,104],'zr':4,'senyum':-.4},'lembut'],[TKR+.12,{**JL,'cd':.16,'tr':[52,104],'zr':4,'jr':'buka'}],[1.75,{**JL,'tr':[16,80]},'lembut']]
PB=[[0,{**JL,'tl':[30,92],'jl':'buka','kp':-.05}],[.45,{**JL,'cd':.12,'tl':[44,100],'zl':4,'jl':'buka'},'lembut'],[1.0,{**JL,'cd':.14,'tl':[50,103],'zl':3,'jl':'buka','alis':-.6},'lembut'],[TKR+.1,{**JL,'cd':.14,'tl':[50,103],'zl':3,'jl':'genggam','alis':-.6}],[1.9,{**JL,'cd':.08,'tl':[28,96],'zl':4,'kp':-.20,'jl':'genggam','alis':-.7,'senyum':-.6,'mata':.85},'lembut']]
D(t,'harga_roti_naik','pagi',[A(LP,'b1',.60,-.05,-66,PJ,nama='penjual',pegang=dict(jenis='rotiGenggam',tangan='kanan',sampai=TKR)),A(LP,'b7',-.62,-.05,64,PB,nama='pembeli',pegang=dict(jenis='rotiGenggam',tangan='kiri',dari=TKR)),A(LP,'b5',-.98,.50,58,[[0,{**JL,'kp':.12,'mata':1.1}],[1.9,{**JL,'kp':.16,'mata':1.1,'senyum':-.1},'lembut']],nama='anak')],LP,
  [(0,(.05,4.0),1.4,[-.08,1.06,0],46,0),(d,(.0,3.6),1.36,[-.08,1.06,0],44,0)],[(.35,'koin',.7),(TKR,'roti_bungkus',.65)],benda=[B(LP,'lapakRoti',.04,-.42,0)]+[dict(jenis='koin',di=LP.w(-.02+.05*i,.10+.05*(i%2)),y=None,naik=.862,rx=-1.5708,b=i+1,muncul=.35 if i else 0) for i in range(3)],semburan=[kabut(LP,0,-1.8,al=.06)],lampu=[lampu(LP,.1,2.0,1.2,'#ffc890',.14)])
for q in adegan[-1]['drone']['benda']: q.pop('y',None) if q.get('y') is None else None
# ===== ANTREAN =====
t=T(5)-.1; m=2.3; AMB.append((t,'suasana_ramai',.38))
D(t,'antrean_panjang','pagi',[A(ANT,'mika',3.4,24,176,[[0,JLN],[1.3,JLN],[1.65,{**JLN,'cd':-.02,'mata':1.1},'lembut']],lari='sprint',pindah=[[0,0],[1.45,1.7,'lurus'],[1.8,1.85,'cepat']],toleh=[[0,8],[1.1,-22,'lembut'],[4,-22]])],ANT,[(0,(3.3,27.6),1.55,[2.0,1.3,12],52,0),(m,(3.4,26.8),1.5,[1.7,1.25,10],51,0)],[(.2+i*.46,f'tapak_jalan_{i%4+1}',.28) for i in range(3)],benda=[antre(30,30),PAPAN],semburan=ASAP_JALAN(.16)+cerobong(40,.35),awan=2)
t+=m; d=T(6)-.06-t
D(t,'mika_heran','pagi',[A(KEP,'mika',-1.0,1.4,18,lk('tegak',mata=1.12,alis=-.35,senyum=-.2),toleh=[[0,30],[.7,4,'lembut'],[5,0]])]+baris(KEP,('b1',33.4),('b2',34.6),('b6',35.9)),KEP,[(0,(-.75,3.5),1.42,[-.86,1.34,1.4],36,0),(d,(-.8,3.15),1.42,[-.88,1.36,1.4],34,0)],benda=[antre(37.2,30)],semburan=ASAP_JALAN(.10),dof=dict(sasar='mika',tinggi=1.3,rentang=1.2,kuat=9))
TBB=lambda laku=None,ph=-66,**k: A(KEP,'tabib',1.05,2.2,ph,laku,**{'toleh':[[0,-8],[9,-8]],**k})
MKB=lambda laku=None,**k: A(KEP,'mika',-.30,2.3,66,laku,**{'toleh':[[0,8],[9,8]],**k})
DEP=lambda: baris(KEP,('b1',33.6),('b2',34.8),('b6',36.0))
KBK=[antre(37.2,34),PAPAN]
t=T(6)-.06; d=T(7)-.08-t
D(t,'antre_obat_ya','pagi',[TBB(lk('tegak',alis=-.4,senyum=-.3)),MKB([[0,'tegak','lembut',{'tr':[14,78]}],[.35,{'hy':84,'cd':.10,'kl':[-10,0],'kr':[12,0],'tl':[-4,72],'tr':[38,96],'jr':'buka','alis':-.3,'senyum':.2},'lembut']])],KEP,[(0,(.3,7.1),1.35,[.4,1.10,2.2],40,0),(d,(.35,6.8),1.35,[.4,1.11,2.2],40,0)],[],benda=KBK,semburan=ASAP_JALAN(.10))
t+=d; d=T(8)-.1-t
D(t,'minta_disuntik_mati','pagi',[TBB([[0,'tegak','lembut',{**SED,'mata':.95}],[1.1,'tegak','lembut',{'mata':.8,'kp':-.10,**SED,'tr':[34,96],'jr':'buka'}],[2.7,'tegak','lembut',{'mata':.9,'kp':-.04,**SED}]])],KEP,[(0,(-.25,3.9),1.42,[1.0,1.36,2.2],35,0),(d,(-.10,3.55),1.42,[1.02,1.38,2.2],32,0)],[(1.15,'detak_jantung',.4)],benda=KBK,semburan=ASAP_JALAN(.08),dof=dict(sasar='tabib',tinggi=1.35,rentang=1.0,kuat=11))
t=T(8)-.1; m=2.35; AMB.append((t,'suasana_sepi',.45))
ZK=lambda x,z:(-(x+2.4),32-z)
def depan(z0,z1,dx=1.7,dz=3.6,h=1.40,f=(42,41),dur=1): return [(0,ZK(-2.4+dx,z0-dz),h,[0,1.24,32-z0],f[0],0),(dur,ZK(-2.4+dx,z1-dz),h,[0,1.24,32-z1],f[1],0)]
D(t,'wajah_mereka','pagi',baris(KEP,('b3',35.0),('b4',37.2),('b1',39.4),('b7',41.6),b4=lk('lesu',kp=-.10,mata=.8),b7=lk('lesu',kp=-.2,mata=.45),b3=lk('lesu',kp=-.12,mata=.6)),KEP,depan(35.0,39.4,dur=m),[],benda=[antre(43.4,24)])
t+=m; d=T(9)-.1-t
D(t,'semuanya_ditolak','pagi',[TBB([[0,'geleng'],[.5,{'hy':84,'cd':.10,'kl':[-12,0],'kr':[14,0],'tl':[-6,74],'tr':[44,110],'jr':'ulur','alis':-.6,'senyum':-.3},'lembut']]),A(KEP,'b2',-.12,2.3,66,lk('lesu',kp=-.06,mata=.9))],KEP,[(0,(-.2,6.5),1.25,[.55,1.1,2.2],40,0),(d,(-.1,6.2),1.25,[.55,1.11,2.2],40,0)],benda=KBK,semburan=ASAP_JALAN(.10))
t=T(9)-.1; d=T(10)-.12-t
D(t,'tugasku_menyembuhkan','pagi',[TBB([[0,'tegap','lembut',{'alis':.3}],[1.9,'tegap','lembut',{'alis':-.3,'tr':[30,106],'jr':'buka','jl':'lemas'}]],ph=-46),A(KEP,'b2',-.12,2.3,66,lk('lesu',kp=.02,mata=1))],KEP,[(0,(.10,4.9),1.15,[.72,1.2,2.2],42,1),(d,(.16,4.5),1.18,[.78,1.25,2.2],40,0)],[],benda=KBK,semburan=ASAP_JALAN(.08))
# ===== GUNTHER =====
IST=Lok(3,-4,0,1); COR=lambda L,u,v,ar=0:B(L,'corong',u,v,ar)
t=T(10)-.12; m=3.2; AMB.append((t,'suasana_pabrik',.5))
D(t,'istana_penguasa','pagi',[],IST,[(0,(.8,1.2),.5,[-2.0,8.2,-22],62,-3),(m,(.4,-1.0),.5,[-2.4,8.8,-22],60,-1)],[(.4,'dentam',.5)],benda=[COR(IST,1.9,-6.5,-20)],semburan=cerobong(110,.5),awan=3)
RG=Lok(24,14,0,1); 
def gunther(laku,**k): return dict(kerja='tegak',nama='gunther',di=RG.w(.15,-.2),arah=RG.a(155),angin=0,laku=laku,lari=0,siluet=dict(rupa='pengintai',kabur=.012,aura=.0,tebal=.004,rapi=1,dasar=0,mata='#000000',kMata=0,asap=0),**k)
def ruang(al=.06): return dict(benda=[{**B(RG,'jendelaKuasa',0,-1.7),'y':1.75},B(RG,'dindingPabrik',-2.0,-2.0,0,dict(lampu=0,h=5)),B(RG,'dindingPabrik',2.0,-2.0,0,dict(lampu=0,h=5)),B(RG,'mejaMakan',.1,.75),{**B(RG,'mikrofon',.45,.75),'y':.70}],semburan=[kabut(RG,0,.2,.6,(2,.7,.8),26,'#c88a50',al,(.4,1.2))],terang=.34,rona=dict(gr=[1.02,.75,1,.3],grB=[.02,.02,.04],grT=[1.05,.98,.92]))
t+=m; d=T(11)-.05-t
D(t,'cuma_suaranya','malam',[gunther(lk('tegap'))],RG,[(0,(-.55,4.4),1.0,[0,1.45,-.4],48,2),(d,(-.35,3.7),1.05,[0,1.5,-.4],46,0)],[(.2,'naik_tegang',.35)],**ruang())
t=T(11)-.05; m=2.45
PL=Lok(-3,17,0,1)
D(t,'pengeras_suara','pagi',[],PL,[(0,(.9,2.6),2.6,[0,4.15,0],44,6),(m,(.6,2.1),2.75,[0,4.15,0],40,4)],[(.0,'corong_dengung',.7)],benda=[COR(PL,0,0)],guncang=[[0,2.4,.008]],semburan=cerobong(80,.45),awan=3)
t+=m; d=T(12)-.1-t
TG=lambda n,u,v,ph,tl=0:A(PL,n,u,v,ph,lk('tengadah',mulut=.12,senyum=-.6,kl=[-7,0],kr=[8,0],tl=[-6,74],tr=[6,74]),toleh=[[0,tl],[9,tl]])
D(t,'semua_mendongak','pagi',[TG('b4',-.62,.1,10),TG('b1',.25,-.45,0),TG('b5',1.0,.25,-14),TG('b7',-1.35,-.9,14)],PL,[(0,(-.1,3.9),2.5,[-.05,1.05,-.2],46,0),(d,(-.05,3.7),2.6,[-.05,1.07,-.2],45,0)],semburan=[kabut(PL,0,-3,al=.12)])
t=T(12)-.1; d=T(13)-.08-t; AMB.append((t,'suasana_ramai',.4))
D(t,'jadi_tiga_ratus','pagi',[],ANT,[(0,(6.2,-3.5),1.5,[-1.5,1.5,22],58,0),(d,(5.0,-2.6),2.3,[-1.2,1.2,22],58,0)],[(.2,'dentam',.4),(1.2,'antre_geser',.5)],benda=[antre(30,300,3,lebar=.8),PAPAN],semburan=ASAP_JALAN(.14),awan=3)
t+=d; d=T(14)-.08-t
CR=Lok(1.6,50,-.2,1)
D(t,'antrean_itu_tidak_ada','pagi',[],CR,[(0,(1.2,3.4),1.5,[-1.2,3.0,-3],56,7),(d,(1.0,3.0),1.4,[-1.2,3.1,-3],54,5)],[(.05,'corong_dengung',.6)],benda=[COR(CR,.1,-.3,8),antre(30,300,3,lebar=.8)],guncang=[[0,3,.006]],semburan=ASAP_JALAN(.12),awan=3)
t+=d; m=2.7
EMP=[antre(24,560,5,p=[[0,0],[1.5,40],[0,110]],lebar=.9),{**antre(24,300,4,p=[[3.6,0],[4.6,75]],lebar=.9,benih=4)},dict(jenis='antrean',di=[0,46],arah=90,isi=dict(jalur=[[0,-8],[0,-70]],n=240,lajur=4,benih=6)),dict(jenis='antrean',di=[0,46],arah=90,isi=dict(jalur=[[0,8],[0,70]],n=240,lajur=4,benih=7))]
D(t,'empat_ribu','pagi',[],ANT,[(0,(7,-13),9,[.5,1,14],60,0),(m,(5,-17),15,[.5,0,16],60,0)],[(.1,'dentam',.6),(1.0,'antre_geser',.6)],benda=EMP,semburan=ASAP_JALAN(.10),awan=3)
t+=m; m=2.55
D(t,'bukan_cuma_lapar','pagi',baris(KEP,('b7',38.4),('b1',40.4),b7=lk('lesu',kp=-.12,mata=.5)),KEP,depan(38.4,38.4,.9,2.7,1.40,(33,29),m),[(.5,'detak_jantung',.35)],benda=[antre(42.0,30)],dof=dict(sasar='b7',tinggi=1.35,rentang=.9,kuat=11))
t+=m; d=T(15)-.55-t
D(t,'tak_ada_yang_mengaku','pagi',[A(ANT,'mika',.9,8.5,20,[[0,'tegak','lembut',SED],[1.2,'tegap','lembut',{'alis':.5,'senyum':-.6}]],toleh=[[0,-24],[1.1,14,'lembut'],[9,14]])]+baris(ANT,('b6',38.4),('b2',39.7),('b1',41.0)),ANT,[(0,(2.3,12.8),1.35,[.55,1.15,8],44,0),(d,(2.0,12.1),1.38,[.6,1.2,8],42,0)],benda=[antre(42.6,40),antre(20,14)],semburan=ASAP_JALAN(.12),awan=3)
# ===== PAK OTTO =====
OT=Lok(-2.4,52,1,.35)
OL=[[0,{'hy':80,'cd':.16,'kp':-.20,'kl':[-12,0],'kr':[12,0],'tl':[2,70],'tr':[10,70],'alis':-.8,'senyum':-.8,'mata':.75}]]
JAR=[antre(54.4,30),antre(36,13)]
def oa(l=None,ph=-58,**k): return A(OT,'otto',0,0,ph,l or OL,**k)
t=T(15)-.55; d=T(16)-.12-t; AMB.append((t,'suasana_sepi',.5))
D(t,'ada_pak_otto','pagi',[oa(ph=-30)],OT,[(0,(.6,4.4),1.25,[.1,1.05,0],44,0),(d,(-.3,2.9),1.3,[0,1.18,0],38,0)],[(.9,'detak_jantung',.4)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.10)],dof=dict(sasar='otto',tinggi=1.3,rentang=1.2,kuat=9))
MA=lambda l=None,**k: A(OT,'mika',-1.0,.30,66,l,**{'toleh':[[0,8],[9,8]],**k})
t=T(16)-.12; d=T(17)-.08-t
D(t,'ayo_pulang','pagi',[MA([[0,'tegak','lembut',{**SED,'mata':1.1}],[.3,{'hy':83,'cd':.14,'kl':[-10,0],'kr':[14,0],'tl':[-4,72],'tr':[44,104],'jr':'ulur','alis':-.7,'senyum':-.3,'mata':1.1},'lembut']]),oa([[0,OL[0][1]],[.5,{**OL[0][1],'kp':.0,'mata':.95},'lembut']],toleh=[[0,0],[.5,-10,'lembut'],[9,-10]])],OT,[(0,(-.55,4.9),1.3,[-.5,1.1,.1],38,0),(d,(-.55,4.7),1.3,[-.5,1.1,.1],38,0)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.10)])
t+=d; d=T(18)-.08-t
D(t,'aku_cuma_beban','pagi',[oa([[0,{**OL[0][1]}],[1.5,{**OL[0][1],'kp':-.28,'mata':.7,'cd':.20,'tr':[14,96],'jr':'buka'},'lembut']],ph=-52,toleh=[[0,-8],[1.4,-8],[1.8,6,'lembut'],[9,6]])],OT,[(0,(-.62,1.95),1.30,[-.06,1.24,0],35,0),(d,(-.56,1.70),1.30,[-.06,1.25,0],32,0)],[(1.5,'napas',.4)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.08)],dof=dict(sasar='otto',tinggi=1.3,rentang=.9,kuat=11))
t+=d; d=T(19)-.1-t
D(t,'siapa_yang_nyisain_roti','pagi',[MA([[0,'tegak','lembut',{'alis':-.6,'mata':1.05}],[1.5,{'hy':83,'cd':.08,'kl':[-10,0],'kr':[12,0],'tl':[-2,72],'tr':[20,104],'jr':'buka','alis':-.75,'senyum':-.1,'mata':.95},'lembut']],angin=-14)],OT,[(0,(-.12,2.15),1.42,[-.96,1.34,.30],36,0),(d,(-.22,1.85),1.42,[-.98,1.36,.30],33,0)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.08)],dof=dict(sasar='mika',tinggi=1.35,rentang=.9,kuat=10))
# ===== DUDUK DI SEBELAHNYA =====
TNH={'hx':-6,'hy':20,'cd':.12,'kp':-.12,'kl':[22,34],'kr':[30,30],'tl':[26,46],'tr':[32,48],'alis':-.3,'senyum':0,'mata':.8}
KRB=[B(OT,'bangku',0,1.02,0,dict(l=2.4))]+JAR
OD=lambda l=None,**k:A(OT,'otto',.54,1.1,-40,l or [[0,DDK]],**k)
MD=lambda l=None,**k:A(OT,'mika',-.54,1.1,42,l or [[0,{**DDK,'cd':.10,'kp':-.02,'mata':1,'alis':-.3,'senyum':.2}]],**k)
t=T(19)-.1; d=T(20)-.1-t
D(t,'duduk_di_sebelahnya','pagi',[MD([[0,{**DDK,'hy':74,'kl':[14,0],'kr':[18,0],'cd':.24,'kp':-.05}],[.75,{**DDK,'cd':.10,'kp':-.02,'mata':1,'alis':-.3,'senyum':.2},'lembut']],toleh=[[0,-10],[1.2,-10],[1.7,20,'lembut'],[9,20]]),OD()],OT,[(0,(-.9,5.4),1.05,[0,.95,1.0],42,0),(d,(-.5,4.8),1.05,[0,.95,1.0],41,0)],[(.72,'duduk_kayu',.6)],benda=KRB,semburan=[kabut(OT,0,-2.6,al=.08)])
t+=d; m=T(20)+2.35
D(t,'sudah_makan_belum','pagi',[MD([[0,{**DDK,'cd':.12,'kp':.02,'mata':1.05,'alis':-.55,'senyum':.45}],[.5,{**DDK,'cd':.16,'kp':.02,'mata':1.05,'alis':-.6,'senyum':.4,'tr':[40,78],'jr':'buka'},'lembut']],toleh=[[0,16],[9,18]]),OD()],OT,[(0,(.35,2.9),1.16,[-.34,1.06,1.1],36,0),(m-t,(.28,2.65),1.16,[-.36,1.07,1.1],34,0)],benda=KRB,semburan=[kabut(OT,0,-2.6,al=.08)],dof=dict(sasar='mika',tinggi=1.1,rentang=1.2,kuat=6))
t=m; m=T(21)+2.55
D(t,'tak_ada_yang_menanya','pagi',[OD([[0,DDK],[1.2,{**DDK,'kp':-.12,'mata':.9,'alis':-.9,'senyum':.05,'mulut':0,'cd':.14},'lembut'],[2.7,{**DDK,'kp':-.16,'mata':.7,'alis':-.85,'mulut':0,'senyum':.55,'cd':.14},'lembut']],toleh=[[0,14],[1.2,-16,'lembut'],[9,-16]])],OT,[(0,(-.12,2.9),1.14,[.44,1.05,1.1],34,0),(m-t,(-.06,2.5),1.14,[.44,1.07,1.1],31,0)],benda=KRB,semburan=[kabut(OT,0,-2.6,al=.06)],rona=DINGIN,dof=dict(sasar='otto',tinggi=1.1,rentang=.8,kuat=10))
t=m; d=T(22)-.35-t
D(t,'keluar_dari_antrean','pagi',[A(OT,'otto',.35,.5,-4,[[0,'~jalan_lelah',4]],pindah=lurus(.75,d)),A(OT,'mika',-.4,.35,4,[[0,JLN]],lari='sprint',pindah=lurus(.75,d),toleh=[[0,22],[9,22]])],OT,[(0,(-.3,4.7),.8,[0,1.05,.5],46,0),(d,(-.3,6.0),.85,[0,1.05,1.8],46,0)],[(.3+i*.55,f'tapak_jalan_{i%4+1}',.28) for i in range(4)],benda=JAR,semburan=[kabut(OT,0,-2.6,al=.10)],rona=DINGIN)
