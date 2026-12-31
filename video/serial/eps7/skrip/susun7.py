import json,math,random
S='/tmp/claude-0/s/171780634141/scratchpad/'
exec(open(S+'eps7/pustaka.py').read().replace("SFX.extend((round(t0+t,3),n,g) for t,n,g in sfx)","_s=[(t,n,g) for t,n,g in sfx]"))
E6=json.load(open(S+'eps6/eps6.json'))['tokoh']
for k in ('mika','kai','penjaga'): tokoh[k]=E6[k]
for k in ('b1','b2','b3','b4','b5','b6','b7'): tokoh[k]=E6[k]
TL=json.load(open(S+'eps7/timeline_eps7.json'))
J_=json.load(open(S+'eps7/jangkar.json'))
def L(awal): return max(0,next(r['mulai'] for r in TL if r['teks'].startswith(awal))-.12)
TURUN={**TURUN,'hy':91.2,'kl':[-9,0],'kr':[9,0],'senyum':0}   # berdiri tegak, lutut lurus
# ---- shot() ditambah: catat bunyi per bidikan dan tebasan pada lawan yang tumbang ----
_shot=shot
def shot(nama,dur,aktor,kunci,guncang=(),semburan=(),kilat=(),sfx=(),goyang=.12,**k):
    sm=list(semburan); sf=list(sfx); gc=list(guncang)
    for a in aktor:
        K=a.pop('_kena',None)
        if not K: continue
        x,z,y,t=K
        sm+=[busur(x,z,y+1.15,t-.05,'#ff3050',1.25,0,random.uniform(-.6,.6),random.choice([-.8,.8]),-2.0,1.2,.3),busur(x,z,y+1.0,t,'#ffffff',.9,0,random.uniform(-.6,.6),random.choice([2.3,.8]),-1.8,1.0,.26),percik(x,z,y+1.1,t,90,'#ffd0d8'),debu(x,z,y,t+.45,50)]
        sf+=[(t,'tajam_t_a' if False else 'zirah_belah',.35)]
    _shot(nama,dur,aktor,kunci,gc,sm,kilat,sf,goyang,**k); SHOT[-1]['_sfx']=list(sf)
def tumbang_laku(t): return [[0,JG],[max(0,t-.22),{**JG,'tr':[-30,118],'cd':-.08},'lembut'],[t-.02,TJ,'cepat'],[t+.06,'kaget','cepat']]
def lontar(n,x,z,y,dari,t,jauh=4.5,jatuh=None,besar=None,**k):
    "lawan jelas kena tebas: kilatan sayatan, terpelanting, lalu tergeletak telentang dan tidak bangun"
    a=ar((x,z),dari); jauh,_=aman(x,z,y,a,min(jauh,2.6)); N[0]+=1
    o=ragam(dict(kerja='tegak',nama=n,tokoh='jagaLepas',di=W(x,z),y=y,arah=a,angin=-10,lari=0,laku=tumbang_laku(t),
                 pindah=[[0,0],[t,0],[t+.42,.5-jauh,'keluar']],lompat=[[0,0],[t,0],[t+.18,1.0,'keluar'],[t+.46,-.55,'masuk']],putar=[[0,0],[t+.03,0],[t+.44,1.5708,'lurus']],**k),N[0])
    o['_kena']=(x,z,y,t); return o
LAGA=json.load(open(S+'eps7/laga.json'))
for b in LAGA['blok']: exec(b)
PUSTAKA={s['nama']:s for s in SHOT}; SHOT.clear()
# ======================= adegan cerita =======================
def mulut(sp,a,z):
    "bingkai mulut dari waktu VO, relatif terhadap awal bidikan"
    L=[]
    for r in TL:
        if r['s']==sp and r['selesai']>a and r['mulai']<z:
            t=max(0,r['mulai']-a); i=0
            while t<min(r['selesai'],z)-a: L.append([round(t,2),(.55,.15,.4,.1)[i%4]]); t+=.11; i+=1
            L.append([round(t,2),0])
    R=[]
    for q in sorted(L):
        if not R or q[0]>R[-1][0]+.005: R.append(q)
    return R
def org(nm,tk,x,z,arah,pose='tegak',y=0,sp=None,waktu=None,extra=None,**k):
    "tokoh di dunia; bila sp diisi, mulutnya bergerak mengikuti VO"
    laku=[[0,pose]] if not isinstance(pose,list) else pose
    if sp:
        a,z_=waktu; base=laku[0][1]; ub=laku[0][3] if len(laku[0])>3 else {}
        laku=[[0,base,'lembut',{**ub,'mulut':0}]]+[[t+.001,base,'cepat',{**ub,'mulut':m}] for t,m in mulut(sp,a,z_)]
    return dict(kerja='tegak',nama=nm,tokoh=tk,di=W(x,z),y=y,arah=arah,angin=-10,lari=0,laku=laku,**k)
def B(j,x,z,arah=0,isi=None,**k): return dict(jenis=j,di=W(x,z),arah=arah,**({'isi':isi} if isi else {}),**k)
def sorot(x,y,z,w='#ffb070',k=.5): return dict(di=[x,y,OZ+z],w=w,k=k,kedip=.04,tanah=1)
URUT=[]   # (indeks baris VO tempat bidikan dimulai atau detik, pembuat)
def adegan(mulai_,fn): URUT.append((mulai_,fn))
def dorong(durasi,daur=.9,**ubah):
    "langkah mendorong gerobak: kaki melangkah, badan tegak, kedua tangan tetap di gagang"
    pg={**TURUN,'cd':.06,'tl':[30,92],'tr':[30,92],'jl':'genggam','jr':'genggam',**ubah}
    KK=(([-20,0],[18,0],90.4),([-2,0],[2,9],91.2),([18,0],[-20,0],90.4),([2,9],[-2,0],91.2))
    return [[round(i*daur/4,3),{**pg,'kl':KK[i%4][0],'kr':KK[i%4][1],'hy':KK[i%4][2]},'lurus'] for i in range(int(durasi/(daur/4))+2)]
def cerita(nama,dur,aktor,kunci,benda_tambah=(),padam=(),**k):
    sh_=dict(k); bunyi=list(k.get('sfx',())); bd=[dict(b,isi={**b['isi'],'padam':1}) if (padam=='semua' or i in padam) else b for i,b in enumerate(BENDA)]
    _shot(nama,dur,aktor,kunci,sh_.pop('guncang',()),sh_.pop('semburan',()),sh_.pop('kilat',()),sh_.pop('sfx',()),sh_.pop('goyang',.06),**sh_)
    SHOT[-1]['benda']=bd+list(benda_tambah); SHOT[-1]['_sfx']=bunyi; SHOT[-1]['kabur']=.2
def laga(nama): 
    def f(a,z,d): s=json.loads(json.dumps(PUSTAKA[nama])); s['dur']=round(d,3); SHOT.append(s)
    return f
def ar_(x,z,tx,tz): return ar((x,z),(tx,tz))
KK='kenshin'
# --- pembuka: Gunther hanya bayangan di depan mikrofon ---
def f(a,z,d):
    cerita('gunther',d,[org('gu','jagaLepas',0,13,0,'tegak',9,siluet=dict(rupa='raksasa',mata='#ffb040'))],[kam(0,(.9,9.9,16.6),(0,10.2,13),44,-4),kam(d,(.5,10.2,15.4),(0,10.3,13),38,-2)],
        [B('mikrofon',0,13.9,y_=0) if False else dict(jenis='mikrofon',di=W(.05,13.7),naik=9.6,arah=180)],padam=(1,),lampu=[sorot(1.2,11,14.5,'#ffa040',.6)],sfx=[(.1,'angin_malam',.3)])
adegan('gunther',f)
# --- pulang ---
def f(a,z,d):
    cerita('pulang',d,[org('k',KK,-.55,0,ar_(-.55,0,.55,.25),'tegak',7,'kenshin',(a,z),sarung=1),org('m','mika',.55,.25,ar_(.55,.25,-.55,0),'tegak',7,'mika',(a,z))],
        [kam(0,(.3,8.7,4.6),(0,7.95,.1),42,3),kam(d*.5,(-.9,8.5,3.8),(0,8.0,.1),40,-3),kam(d,(.9,8.6,3.6),(0,8.0,.1),38,2)],lampu=[sorot(1,9,2)],sfx=[(.2,'angin_malam',.3)])
adegan('pulang',f)
# --- gerbang: Lotte ---
GERBANG=[B('dindingPabrik',x,-28,0,dict(l=4,lampu=i%2)) for i,x in enumerate((-10,-6,6,10))]
def f(a,z,d):
    bt=[a,L('Lotte, gerobak'),L('Jangan tanya'),L('Aku nggak bakal'),L('...Matthias'),z]
    PL=(.75,-24.6); PM=(-.45,-24.2); hl=ar_(*PL,*PM); hm=ar_(*PM,*PL)
    def lewat(t0,dur_):
        O=[]; A=[]
        for i in range(3):
            x0=-7.5+4.2*i+1.5*(t0-bt[0])%9.0
            A.append(org(f'gd{i}',('b1','b3','b5')[i],x0,-28.6,90,dorong(dur_,cd=.1,tl=[14,96],tr=[14,96],zl=33,zr=33),0,pindah=[[0,0],[dur_,.9*dur_,'lurus']]))
            O.append(dict(jenis='gerobak',di=[0,0],ikut=f'gd{i}',maju=-.81,samping=.0375,arah=180,s=.58,isi=dict(muat=7),b=i+1))
        return A,O
    def lotte(u,v,pose,toleh=0,lirik=False):
        o=org('lt','lotte',*PL,hl,pose,0,'lotte',(u,v),pegang=[{'jenis':'catatan'}]); dd=v-u
        if lirik: o['hadap']=[[0,hl]]+[[round(dd*q,2),hl+w,'lembut'] for q,w in ((.18,0),(.3,38),(.45,38),(.58,-34),(.72,-34),(.86,0))]
        return o
    def mika(u,v,maju=0): 
        o=org('m','mika',*PM,hm,'tegak',0,'mika',(u,v))
        if maju: o['pindah']=[[0,-maju],[min(1.0,v-u),0,'lurus']]
        return o
    CATAT=[[0,'baca']]
    for k,(u,v) in enumerate(zip(bt,bt[1:])):
        dd=round(v-u,3); A,O=lewat(u,dd)
        if k==0: akt=[lotte(u,v,CATAT),mika(u,v,1.1)]; km=[kam(0,(3.4,2.0,-19.5),(-.2,1.15,-26),48,3),kam(dd,(2.2,1.7,-20.6),(.2,1.15,-25),42,1)]
        elif k==1: akt=[lotte(u,v,CATAT),mika(u,v)]; km=[kam(0,(1.9,1.5,-22.4),(-.4,1.35,-24.2),32,-3),kam(dd,(1.6,1.5,-22.8),(-.4,1.4,-24.2),29,-4)]
        elif k==2: akt=[lotte(u,v,'lesu',lirik=True),mika(u,v)]; km=[kam(0,(-1.1,1.5,-22.2),(.75,1.3,-24.6),34,4),kam(dd,(-.7,1.45,-22.8),(.75,1.3,-24.6),29,5)]
        elif k==3: akt=[lotte(u,v,'lesu'),mika(u,v,.22)]; km=[kam(0,(-2.6,1.6,-20.6),(.15,1.2,-24.4),36,-3),kam(dd,(-1.9,1.55,-21.2),(.15,1.25,-24.4),32,-2)]
        else: akt=[lotte(u,v,'lesu',lirik=False),mika(u,v)]; km=[kam(0,(-.6,1.45,-22.9),(.75,1.35,-24.6),28,6),kam(dd,(-.4,1.4,-23.2),(.75,1.35,-24.6),23,8)]
        cerita('gerbang',dd,akt+A,km,GERBANG+O,lampu=[sorot(.2,2.4,-23,'#ffb060',.7),sorot(-3,2.6,-27,'#ff9a50',.4)],sfx=[(.2,'kain_gesek',.3),(.1,'gerobak_derit' if False else 'tapak_geser',.2)])
adegan('gerbang',f)
# --- susup: Mika di balik gerobak, Kenshin melompat di atap, gudang penuh makanan busuk ---
def f(a,z,d):
    mk=org('m','mika',-4.6,-18.6,90,'tegak',0,pindah=[[0,0],[d,6.0,'lurus']]); mk['lari']='sprint'
    cerita('susup_mika',d,[mk,org('b','b6',.6,-23.4,90,'tegak',0,pindah=[[0,0],[d,1.4,'lurus']])],
        [kam(0,(-2.2,1.4,-13.6),(-3.6,.95,-18.6),44,-5),kam(d,(2.4,1.4,-13.6),(1.0,.95,-18.6),44,4)],[B('gerobak',-1.0,-21.6,90,dict(muat=9))]+GERBANG,lampu=[sorot(0,2.6,-18,'#ffb060',.6)],sfx=[(.1+.3*i,'tapak_geser',.35) for i in range(4)])
adegan('susup_mika',f)
def f(a,z,d):
    cerita('susup_atap',d,[kai('k',0,.5,7,0,[[0,{**KU,'hy':58}],[.3,{**KU,'hy':48,'cd':.6},'cepat'],[.5,'iaiLepas','cepat'],[1.1,{**KU,'hy':66},'lembut'],[1.6,{**KU,'hy':48,'cd':.6},'cepat']],
        pindah=[[0,0],[.35,.3],[1.45,11.8,'lurus'],[d,12.2,'keluar']],lompat=[[0,0],[.35,0],[.9,5.4,'keluar'],[1.45,2,'masuk']],gema=gema(KG['warna'],[[.35,1.5]],3,.05))],
        [kam(0,(7,9.5,-3),(0,7.8,1),50,8),kam(d,(8,11.5,5),(0,8.6,10),52,-6)],semburan=[hentak(0,12.8,9,1.46,1.6,CY,24),debu(0,.6,7,.35,70)],sfx=[(.35,'wus_cambuk',.8),(1.46,'mendarat_kuat',.9)])
adegan('susup_atap',f)
GUDANG=[B('dindingPabrik',x,-42,0,dict(l=4,lampu=i%2)) for i,x in enumerate((-8,-4,0,4,8))]+[B('tumpuk',x,z_,0,dict(n=9),b=i+1) for i,(x,z_) in enumerate(((-3.2,-39.5),(-1.6,-40),(0,-39.3),(1.7,-40.1),(3.3,-39.4),(-2.4,-37.8),(2.5,-37.9),(-.8,-38.4)))]
def f(a,z,d):
    lalat=[dict(jenis='asap',di=W(x,-39),y=1.0,naik=0,luas=[1.6,.3,.8],n=34,umur=4,laju=[0,.15,0],sebar=.2,ukur=[.3,1.0],warna='#6a7a40',alfa=.16) for x in (-2,1.6)]
    cerita('gudang',d,[org('m','mika',.2,-35.2,180,[[0,'tegak'],[L('Ini makanan')-a,'heran','cepat']],0,sp=None)],
        [kam(0,(3.5,4.6,-30.5),(0,.9,-39.5),52,-4),kam(L('Ini makanan')-a,(.9,1.5,-32.4),(.1,1.1,-37),42,3),kam(d,(-2.6,3.4,-33),(0,1.0,-39.5),48,-3)],GUDANG,semburan=lalat,lampu=[sorot(0,3,-37,'#c8d070',.45),sorot(3,3,-38,'#ff9a50',.4)])
adegan('gudang',f)
# --- puncak menara: Gunther disuruh baca, Kroll di belakangnya ---
def f(a,z,d):
    t1=L('Pak Gunther, kenapa')-a
    cerita('puncak_a',d,[org('gu','jagaLepas',-.3,13.4,0,'tegak',9,siluet=dict(rupa='bungkuk',mata='#ffb040')),org('m','mika',.55,14.9,ar_(.55,14.9,-.3,13.4),'tegak',9,'mika',(a,z)),org('k',KK,1.35,14.4,ar_(1.35,14.4,-.3,13.4),'tegak',9,sarung=1)],
        [kam(0,(1.6,10.6,18.8),(.2,9.9,13.8),46,5),kam(t1,(-.9,10.0,16.6),(-.25,10.2,13.4),38,-4),kam(d,(-.7,10.1,16.2),(-.25,10.2,13.4),34,-2)],
        [dict(jenis='mikrofon',di=W(-.25,14.0),naik=9.5,arah=180)],padam=(1,),lampu=[sorot(1,11,15,'#ffa040',.6)])
adegan('puncak_a',f)
def f(a,z,d):
    cerita('puncak_b',d,[org('kr','kroll',-.2,11.6,0,'hormat' if False else 'pinggang',9,'kroll',(a,z)),org('m','mika',.75,13.9,ar_(.75,13.9,-.2,11.6),'tegak',9,'mika',(a,z)),org('k',KK,1.6,13.2,ar_(1.6,13.2,-.2,11.6),'tegak',9,sarung=1)],
        [kam(0,(1.9,10.4,16.4),(.4,9.9,13),44,3),kam(L('Kenapa warga')-a,(.3,9.7,14.6),(-.2,10.15,11.6),32,7),kam(d,(.25,9.7,14.3),(-.2,10.2,11.6),29,8)],padam=(1,),lampu=[sorot(-1,10.6,12.6,'#ff4030',.6),sorot(1.5,11,15,'#ffa040',.4)])
adegan('puncak_b',f)
# --- alarm: penjaga besi muncul ---
def f(a,z,d):
    bs=[org(f'p{i}','penjaga',x,z_,ar_(x,z_,0,13),[[0,'tegak'],[d,'tegak']],y,pindah=[[0,-1.6],[d,0,'lurus']]) for i,(x,z_,y) in enumerate(((-2.4,2.2,7),(0,2.6,7),(2.4,2.0,7),(-2.6,-1.6,7),(2.0,-.5,7),(-3,6,0),(0,7,0),(3,6,0),(-6,12,0),(6,11,0)))]
    cerita('alarm',d,bs,[kam(0,(.4,7.6,9.6),(0,8.4,2),52,9),kam(d*.55,(6,10,9),(0,6,5),56,-9),kam(d,(8,14,12),(0,6,7),54,4)],
        guncang=[[t,.2,.09] for t in (.5,1.2,1.9,2.6,3.3)],lampu=[sorot(0,9.5,6,'#ff3020',.8)],sfx=[(.05,'dentam',.9)]+[(.5+.7*i,'zirah_langkah_'+'ab'[i%2],.8) for i in range(5)])
adegan('alarm',f)
adegan('kepung',laga('kepung'))
def f(a,z,d):
    cerita('pesan',d,[kai('k',0,0,7,ar_(0,0,.3,3),[[0,{**TURUN,'mulut':0}]]+[[t+.001,TURUN,'cepat',{'mulut':m}] for t,m in mulut('kenshin',a,z)]),org('m','mika',-.75,-.7,20,'kaget' if False else 'tegak',7,'mika',(a,z))]+
        [jg(f'w{i}',x,z_,7,(0,0)) for i,(x,z_) in enumerate(((-2.9,2.2),(-.9,3.3),(1.7,3.0),(3.1,1.2)))],
        [kam(0,(1.9,8.7,3.8),(-.2,8.1,-.2),42,-5),kam(L('Kamu sendirian')-a,(-1.7,8.5,3.0),(-.4,8.0,-.4),38,4),kam(L('Cukup aku')-a,(.9,8.2,2.7),(0,8.2,0),34,-7),kam(d,(.7,8.15,2.5),(0,8.25,0),32,-8)],lampu=[sorot(1,9,2)])
adegan('pesan',f)
# --- tebas: diam, lalu hilang ---
def f(a,z,d):
    cerita('diam',d,[kai('k',0,0,7,0,[[0,KU],[d,{**KU,'hy':50,'cd':.55},'lembut']])]+[jg(f'w{i}',x,z_,7,(0,0)) for i,(x,z_) in enumerate(((-2.9,2.2),(-1.0,3.3),(1.7,3.0),(3.1,1.2),(-3,-1),(3,-1.4)))],
        [kam(0,(.9,7.7,2.6),(0,7.9,0),38,-9),kam(d,(.35,7.75,1.55),(0,8.15,0),30,-12,gerak='cepat')],kilat=[petir((-.5,7.4,.2),(.6,8.6,.1),d-.5,d-.4)],sfx=[(.1,'genggam_pedang',.8),(d-.55,'cabut_pedang',1.0)],goyang=.03)
adegan('diam',f)
adegan('kilat',laga('kilat'))
adegan('serbu',laga('serbu'))
adegan('putar',laga('putar'))
def f(a,z,d):
    pos=[(-2.3,11.2),(0.9,11.0),(-2.5,13.6),(2.4,13.4),(-1.6,15.4),(1.6,15.5)]
    urut=[0,3,4,1,2,5]; jalur=[(0,13)]
    for i in urut: x,z_=pos[i]; jalur.append((x*.62,13+(z_-13)*.62))
    jalur.append((0,13))
    jr=[0]
    for p,q in zip(jalur,jalur[1:]): jr.append(jr[-1]+math.dist(p,q))
    lj=[.22+.19*i for i in range(len(jalur)-1)]
    tp=[[0,0]]+sum(([[t,jr[i],'lurus'],[t+.09,jr[i+1],'cepat']] for i,t in enumerate(lj)),[])
    PS=('iaiLepas','iaiSilang','iaiNaik','bacok3')
    kn=dict(kerja='tegak',nama='k',tokoh='kenshin',di=W(*jalur[0]),y=9,arah=0,angin=-30,lari=0,alat='w_katana',jalur=[W(*q) for q in jalur],tempuh=tp,
        laku=[[0,{**KU,'hy':60}]]+sum(([[t,{**KU,'hy':58},'lurus'],[t+.07,PS[i%4],'cepat']] for i,t in enumerate(lj)),[]),gema=gema(KG['warna'],[[.2,d]],4,.028))
    lw=[]; sm=[]
    for n_,i in enumerate(urut):
        x,z_=pos[i]; t=lj[n_]+.11; lw.append(lontar(f'rt{i}',x,z_,9,(0,13),t,1.6))
    for i,(p,q) in enumerate(zip(jalur,jalur[1:])):
        t=lj[i]+.02; mx,mz=(p[0]+q[0])/2,(p[1]+q[1])/2; d_=math.atan2(q[0]-p[0],q[1]-p[1])+1.57
        sm+=[busur(mx,mz,10.0+(i%3)*.2,t,[UNGU,CY,'#ffffff'][i%3],2.2,(-1.45,-1.1,-.1)[i%3],d_,(.4,-.6,.2)[i%3],lama=.34),busur(q[0],q[1],10.1,t+.07,'#ffffff',1.3,random.uniform(-.8,.8),random.uniform(0,6),lama=.2)]
    shot('rentet',d,[kn]+lw,[kam(0,(.4,11.6,6.2),(0,9.9,13),52,8),kam(lj[2],(6.2,12.4,9),(0,9.8,13),50,-13,gerak='cepat'),kam(lj[4],(-5.6,11.2,8.6),(0,9.8,13),50,12,gerak='cepat'),kam(lj[-1]+.25,(1.0,15.5,7.0),(0,9.2,13.2),54,-6,gerak='cepat'),kam(d,(.6,16,7.4),(0,9.2,13.2),52,2)],
        guncang=[[t+.11,.16,.12] for t in lj[:6]],semburan=sm,kilat=[dict(petir((0,10.2,13),(x,9.3,z_),lj[n_]+.1,lj[n_]+.2),tenang=1) for n_,(x,z_) in enumerate(pos[::3])],
        sfx=[(.15,'beruntun',1.0)]+[(t+.08,'tebas_kilat',.6) for t in lj[::2]]+[(lj[-1]+.5,'hantam_pamungkas',.9)],goyang=.18)
    SHOT[-1]['kabur']=.3
adegan('rentet',f)
# --- sapuan besar: delapan lawan tumbang serentak ---
def f(a,z,d):
    pos=[(-2.6,23),(3.0,24.2),(-3.3,25.6),(3.2,26),(-2.2,28.6),(2.6,28.8),(-.6,29.8),(.9,22.4)]
    jalur=[(0,21.6),(-2.0,23.4),(2.0,24.2),(-2.6,26),(2.4,26.6),(-1.4,28.4),(1.9,28.4),(0,26)]
    jr=[0]
    for p,q in zip(jalur,jalur[1:]): jr.append(jr[-1]+math.dist(p,q))
    tp=[[0,0],[.3,0]]+[[.3+.16*i,jr[i],'cepat'] for i in range(1,len(jalur))]
    akhir_=.3+.16*(len(jalur)-1); TJ_=akhir_+.75   # pedang masuk sarung: semua roboh bersamaan
    kn=dict(kerja='tegak',nama='k',tokoh='kenshin',di=W(*jalur[0]),y=6,arah=0,angin=-30,lari=0,alat='w_katana',jalur=[W(*q) for q in jalur],tempuh=tp,
        laku=[[0,{**KU,'hy':58}],[.3,{**KU,'hy':58}]]+[[.36+.16*i,('iaiLepas','iaiSilang','iaiNaik','bacok3')[i%4],'cepat'] for i in range(len(jalur)-1)]+[[akhir_+.2,{**KU,'hy':50,'cd':.5},'lembut'],[TJ_,TURUN,'lembut']],gema=gema(KG['warna'],[[.3,akhir_+.2]],3,.035))
    sm=[]
    for i,(p,q) in enumerate(zip(jalur,jalur[1:])):
        t=.34+.16*i; mx,mz=(p[0]+q[0])/2,(p[1]+q[1])/2; d_=math.atan2(q[0]-p[0],q[1]-p[1])+1.57
        sm+=[busur(mx,mz,7.0+(i%3)*.15,t,[UNGU,CY,'#ffffff'][i%3],2.3,(-1.45,-1.2,0)[i%3],d_,(.4,-.5,.2)[i%3],lama=.55)]
    sm+=[hentak(0,26,6,TJ_+.05,3.6,UNGU,100),busur(0,26,7.1,TJ_,UNGU,4.2,-1.57,0,0,0,6.4,lama=.45),busur(0,26,7.3,TJ_+.08,CY,3.4,-1.57,0,0,0,6.4,lama=.45)]
    lw=[lontar(f'sp{i}',x,z_,6,(0,26),TJ_+i*.025,2.0) for i,(x,z_) in enumerate(pos)]
    shot('sapu',d,[kn]+lw,[kam(0,(.6,8.2,17.4),(0,6.8,25),52,8),kam(akhir_*.55,(8.5,11.5,22),(0,6.7,26),54,-11,gerak='cepat'),kam(akhir_+.2,(2.4,9.6,18.4),(0,6.9,26),44,3,gerak='cepat'),kam(TJ_,(2.0,9.4,19),(0,6.8,26),42,0),kam(TJ_+.25,(3.0,13.5,16.5),(0,6.3,26),56,-7,gerak='cepat'),kam(d,(1.0,16,18),(0,6,26),54,3)],
        guncang=[[.34+.16*i,.14,.08] for i in range(7)]+[[TJ_,.45,.26]],semburan=sm,kilat=[dict(petir((0,7.2,26),(x,6.3,z_),TJ_,TJ_+.14),tenang=1) for x,z_ in pos[::2]],
        sfx=[(.3+.16*i,'tebas_kilat',.75) for i in range(7)]+[(akhir_+.45,'sarung_masuk',1.0),(TJ_,'hantam_pamungkas',1.0),(TJ_+.02,'zirah_belah',1.0),(TJ_+.45,'besi_jatuh',.9)],henti=[[TJ_+.02,3]],goyang=.14)
    SHOT[-1]['kabur']=.3; SHOT[-1]['terang']=1.15
adegan('sapu',f)
adegan('lompat',laga('lompat'))
adegan('godam',laga('godam'))
adegan('udara',laga('udara'))
adegan('pedang',laga('pedang'))
adegan('balas',laga('balas'))
adegan('orbit',laga('orbit'))
adegan('akhir',laga('akhir'))
def f(a,z,d):
    rb=[lontar(f'rb{i}',x,z_,6,(0,26),0.0,.5) for i,(x,z_) in enumerate(((-2.8,23),(2.6,23.6),(-3.2,27),(3,27.4),(-1.4,29.4),(1.6,29),(-.2,22.6)))]
    for o in rb: o.pop('_kena'); o['lompat']=[[0,-.55]]; o['putar']=[[0,1.5708]]; o['laku']=[[0,'kaget']]; o.pop('pindah')
    pz=[org(f'z{i}','penjaga',x,z_,random.randint(0,359),'tegak',6) for i,(x,z_) in enumerate(())]
    cerita('tumbang',d,[kai('k',0,26,6,0,[[0,TURUN]])]+rb+pz,[kam(0,(2,8.0,21.5),(0,6.6,26),48,-4),kam(d,(-4,14,18),(0,6,26),54,3)],lampu=[sorot(0,9,24,'#9080ff',.5)],sfx=[(.2,'besi_jatuh',.6)])
adegan('tumbang',f)
# --- Mika dicegat ---
def f(a,z,d):
    cerita('cegat',d,[org('m','mika',-.2,-21,ar_(-.2,-21,1.3,-21.6),[[0,'heran']],0,'mika',(a,z)),org('p','penjaga',1.5,-21.7,ar_(1.5,-21.7,-.2,-21),'tegak',0,pindah=[[0,-1.0],[1.6,0,'lurus']])],
        [kam(0,(-.6,1.2,-15.6),(.7,1.5,-21.4),50,7),kam(L('Ke tempat')-a,(1.4,1.7,-15.8),(.6,1.2,-21.3),44,-4),kam(d,(1.2,1.6,-16.2),(.6,1.2,-21.3),42,-5)],GERBANG,lampu=[sorot(0,3,-19,'#ff8040',.7)],sfx=[(.4,'zirah_langkah_a',.9),(1.1,'zirah_langkah_b',.9)],guncang=[[.4,.2,.08],[1.1,.2,.08]])
adegan('cegat',f)
def f(a,z,d):
    tk=2.84
    gr=dict(jenis='gerobak',di=W(0,-21),arah=90,isi=dict(muat=9),terbang=dict(t0=tk,t1=tk+1.0,dari=[-1.6,0,OZ-21],ke=[5.2,0,OZ-21],busur=0,tinggal=1))
    mk_=1
    lw=[lontar(f'gr{i}',x,-21+dz,0,(x-3,-21+dz),tk+.45+.14*i,1.6) for i,(x,dz) in enumerate(((1.4,0),(2.5,.4),(3.6,-.3)))]
    for o in lw: o['tokoh']='penjaga'; o.pop('alat',None); o['lompat']=[[0,0],[o['_kena'][3],0],[o['_kena'][3]+.2,1.1,'keluar'],[o['_kena'][3]+.55,-.85,'masuk']]
    shot('gerobak',d,[dict(org('m','mika',-3.4,-21.0,90,[[0,'tegak'],[tk-.15,'lempar','cepat'],[tk+.3,'tegak','lembut']],0,pindah=[[0,0],[tk-.5,1.4,'lurus']],seret=[[0,tk-.5]]),lari='sprint')]+lw,
        [kam(0,(-2.4,.8,-17.4),(-1.4,.7,-21),50,-9),kam(tk,(.2,1.6,-16.4),(.4,.8,-21),50,3),kam(tk+.9,(4.6,2.4,-15.6),(2.6,.7,-21),50,10,gerak='cepat'),kam(d,(4.2,3.4,-15),(2.8,.5,-21),48,4)],
        guncang=[[tk+.45,.5,.2]],semburan=gesek(-3.4,-2.0,-21,0,.2,max(.6,tk-.5))+[hentak(2.5,-21,0,tk+.5,2.2,'#ff9020',50),debu(1.5,-21,0,tk,120)],sfx=[(.2,'tapak_geser',.8),(tk-.1,'hantam_lantai',.8),(tk+.1,'gigi_putar',.6),(tk+.5,'hantam_pamungkas',.9),(tk+1.0,'besi_jatuh',1.0)],goyang=.14)
    SHOT[-1]['benda']=[dict(jenis='gerobak',di=W(-1.6,-21),arah=90,isi=dict(muat=9),hilang=tk-.001),gr]+BENDA+GERBANG
adegan('gerobak',f)
# --- kilat berpindah di area luas: hilang, muncul di atap lain, lawan tumbang ---
def blink(nama,rute,dt,kunci_fn):
    def f(a,z,d):
        P=[(G[i][0]-.9,G[i][1],G[i][4]) for i in rute]; y0=P[0][2]
        T=[.25+dt*i for i in range(len(P))]; jr=[0]
        for p,q in zip(P,P[1:]): jr.append(jr[-1]+math.dist(p[:2],q[:2]))
        tp=[[0,0]]; lp=[[0,0]]
        for i in range(1,len(P)):
            t=T[i]; tp+=[[t-.035,jr[i-1],'lurus'],[t,jr[i],'lurus']]; lp+=[[t-.035,P[i-1][2]-y0,'lurus'],[t,P[i][2]-y0,'lurus']]
        PS=('iaiLepas','iaiSilang','iaiNaik','bacok3')
        kn=dict(kerja='tegak',nama='k',tokoh='kenshin',di=W(P[0][0],P[0][1]),y=y0,arah=0,angin=-30,lari=0,alat='w_katana',jalur=[W(p[0],p[1]) for p in P],tempuh=tp,lompat=lp,
            laku=[[0,{**KU,'hy':60}]]+sum(([[t,{**KU,'hy':60},'lurus'],[t+.06,PS[i%4],'cepat']] for i,t in enumerate(T)),[]),gema=gema(KG['warna'],[[.2,d]],3,.02))
        lw=[]; sm=[]; kl=[]
        for i,(x,z_,h) in enumerate(P):
            t=T[i]+.08; lw.append(lontar(f'{nama}{i}',x+1.2,z_+.3,h,(x,z_),t,1.6))
            sm+=[busur(x+.5,z_,h+1.1,t-.02,[CY,UNGU,'#ffffff'][i%3],2.0,-1.4,random.uniform(0,6),(.4,-.5,.2)[i%3],lama=.22),percik(x,z_,h+1.1,T[i],120,'#cfe0ff'),hentak(x,z_,h,T[i],1.5,CY,18)]
            if i: kl.append(dict(petir((P[i-1][0],P[i-1][2]+1.2,P[i-1][1]),(x,h+1.1,z_),T[i]-.04,T[i]+.12),tenang=1,tebal=.07))
        shot(nama,d,[kn]+lw,kunci_fn(d,P,T),guncang=[[t+.08,.14,.14] for t in T],semburan=sm,kilat=kl,
            sfx=[(t,'petir_bilah',.55) for t in T]+[(t+.08,'tebas_kilat',.7) for t in T]+[(T[-1]+.35,'hantam_pamungkas',.8)],goyang=.1)
        SHOT[-1]['kabur']=.12; SHOT[-1]['terang']=1.15; SHOT[-1]['kamera']['tepat']=1
    return f
def ikuti(arah):
    "tiap lompatan satu potongan kamera dari atas-samping (di atas atap tetangga), lalu tarikan lebar"
    def f(d,P,T):
        K=[]
        for i,(x,z,h) in enumerate(P[:-1]):
            sd=math.radians(arah[i%len(arah)]); ke=(x+.6,h+.8,z); p=(x+.6+math.sin(sd)*3.4,h+5.2,z+math.cos(sd)*3.4)
            a=0 if i==0 else T[i]-.02
            K+=[kam(round(a,3),p,ke,48,(5,-6,3)[i%3],gerak='lurus'),kam(round(T[i+1]-.06,3),p,ke,48,(5,-6,3)[i%3],gerak='lurus')]
        x,z,h=P[-1]; K+=[kam(round(T[-1],3),(x+3,h+5,z-4),(x+.6,h+.8,z),50,-3,gerak='lurus'),kam(d,(x+9,h+16,z-15),(x-2,h-2,z+6),56,3)]
        return K
    return f
adegan('blink1',blink('blink1',(2,0,1,3,5,7),.42,ikuti((200,140,250,160,20,230))))
adegan('blink2',blink('blink2',(4,6,8,7,1,0),.38,ikuti((300,60,200,330,110,180))))
# --- Kenshin menghampiri penjaga besi cadangan yang masih diam ---
def f(a,z,d):
    ps=[org(f'p{i}','penjaga',x,z_,ar_(x,z_,0,13),[[0,'jongkok']],9) for i,(x,z_) in enumerate(((-2.6,11),(2.6,11.4),(-2.0,15.6),(2.8,15.2),(0,16),(-1.6,10),(1.7,10)))]
    k_=kai('k',0,7.2,7,0,[[0,{**KU,'hy':52,'cd':.4}],[.25,'iaiLepas','cepat'],[.95,{**KU,'hy':56},'lembut'],[1.5,TURUN,'lembut']],pindah=[[0,0],[.2,0],[1.0,3.6,'lurus'],[1.5,3.8,'lurus'],[min(d-.3,3.6),5.8,'lurus']],lompat=[[0,0],[.2,0],[.6,3.4,'keluar'],[1.0,2,'masuk']])
    k_['lari']='jalan'
    cerita('hampiri',d,ps+[k_],[kam(0,(6.5,11.5,4),(0,9,10),50,6),kam(1.1,(2.6,10.6,7.4),(0,10,11),44,-3),kam(d,(.4,11.4,7.2),(0,9.9,13.4),48,0)],lampu=[sorot(0,12,15,'#6070a0',.5)],sfx=[(.2,'wus_cambuk',.6),(1.0,'mendarat_kuat',.8),(2.0,'tapak_geser',.4),(2.7,'tapak_geser',.4)])
adegan('hampiri',f)
# --- menara berdengung: zirah bangkit ---
BESI=((-2.6,11),(2.6,11.4),(-2.0,15.6),(2.8,15.2),(0,16),(-1.6,10),(1.7,10))
def f(a,z,d):
    ps=[org(f'p{i}','penjaga',x,z_,ar_(x,z_,0,13),[[0,'jongkok'],[1.6+i*.12,'jongkok'],[2.6+i*.12,'tegak','lembut']],9) for i,(x,z_) in enumerate(BESI)]
    cerita('bangkit',d,ps+[kai('k',0,13,9,0,[[0,TURUN]])],[kam(0,(.3,9.4,6.6),(0,11,16),50,0),kam(1.6,(3.5,10,8),(0,9.8,13),50,8),kam(d,(.3,13.5,7.4),(0,9.6,13),56,-9)],
        kilat=[dict(petir((0,19,16),(x,10.6,z_),1.3+i*.1,1.5+i*.1),tenang=1) for i,(x,z_) in enumerate(BESI[::2])],lampu=[sorot(0,12,15,'#40d0ff',.9)],guncang=[[.1,1.2,.05],[1.5,.5,.12]],sfx=[(.1,'mesin_mati',.5),(1.3,'petir_bilah',.8),(2.2,'zirah_derit',.9),(2.7,'uap_desis',.7)])
adegan('bangkit',f)
def f(a,z,d):
    tb=[.7+i*.27 for i in range(9)]
    PS=('iaiLepas','iaiSilang','iaiNaik','bacok3')
    k_=kai('k',0,13,9,0,[[0,{**KU,'hy':62}]]+sum(([[t-.07,'iaiRapat','lurus'],[t,PS[i%4],'cepat']] for i,t in enumerate(tb)),[]),hadap=[[0,70]]+[[t-.09,(70,-70,0)[i%3],'cepat'] for i,t in enumerate(tb)],gema=gema(KG['warna'],[[tb[0]-.2,d]],3,.035))
    ps=[org(f'p{i}','penjaga',x,13,ar_(x,13,0,13),[[0,'tegak']]+sum(([[t-.02,'tegak'],[t+.07,'kaget','cepat'],[t+.4,'tegak','lembut']] for t in tb[i::3]),[]),9) for i,x in enumerate((-1.7,1.7))]
    ps.append(org('p2','penjaga',0,14.8,180,[[0,'tegak']]+sum(([[t-.02,'tegak'],[t+.07,'kaget','cepat'],[t+.4,'tegak','lembut']] for t in tb[2::3]),[]),9))
    cerita('tebas_besi',d,[k_]+ps,[kam(0,(3.4,10.6,6.6),(0,10,13),52,-9),kam(tb[0],(-2.8,10.2,7.4),(-.6,10,13),46,10,gerak='cepat'),kam(tb[3],(2.8,10.2,7.4),(.6,10,13),46,-10,gerak='cepat'),kam(tb[6],(.6,12.4,6.4),(0,10,13.6),52,6,gerak='cepat'),kam(d,(.4,11.6,7),(0,10,13.6),48,0)],
        guncang=[[t,.2,.13] for t in tb],semburan=sum(([percik(x,z_,10.2,t,120,'#ffe0a0'),busur(x*.6,z_,10.1,t-.04,[UNGU,CY,'#ffffff'][i%3],1.9,-1.4+.3*(i%2),(1.57,-1.57,0)[i%3],.3*(i%2))] for i,(t,(x,z_)) in enumerate(zip(tb,((-1,13),(1,13),(0,13.8))*3))),[]),sfx=[(t,'adu_bilah',.9) for t in tb])
adegan('tebas_besi',f)
def f(a,z,d):
    th=.7; dd=DDK=None
    k_=kai('k',0,13,9,0,[[0,TAHAN],[th,'kaget','cepat'],[th+.9,{**KU,'hy':44,'cd':.6},'lembut']],pindah=[[0,0],[th,0],[th+.3,-2.9,'keluar']],lompat=[[0,0],[th,0],[th+.14,.7,'keluar'],[th+.3,0,'masuk']],seret=[[th+.3,d]])
    cerita('terlempar',d,[k_,org('p','penjaga',0,14.6,180,[[0,'tegak'],[th-.3,'tinggi','lembut'],[th,'bacok3','cepat']],9,pindah=[[0,0],[th,.6,'cepat']])],
        [kam(0,(4.6,10.4,9),(0,10,13),52,-8),kam(th,(5.2,10.6,11.6),(0,10,12),48,12,gerak='cepat'),kam(d,(4.0,10.4,12.4),(0,9.8,10.4),44,-6)],[B('dindingPabrik',0,9.6,0,dict(l=4,h=3,lampu=0),y_=0) if False else dict(jenis='dindingPabrik',di=W(0,9.55),naik=9,arah=0,isi=dict(l=3.4,h=2.4,lampu=0))],
        guncang=[[th,.5,.3],[th+.32,.4,.24]],semburan=[hentak(0,10.2,9,th+.32,1.8,CY,60),percik(0,13.6,10.2,th,180,'#ffd890'),debu(0,10,9,th+.3,200)],sfx=[(th,'hantam_pamungkas',1.0),(th+.32,'hantam_lantai',1.0),(th+.4,'puing_1',.7)],henti=[[th+.02,3]],goyang=.16)
adegan('terlempar',f)
def f(a,z,d):
    cerita('teriak',d,[org('m','mika',-.4,-21,ar_(-.4,-21,3,-18),[[0,'heran','lembut',{'mulut':0}]]+[[t+.001,'heran','cepat',{'mulut':m}] for t,m in mulut('mika',a,z)],0)],
        [kam(0,(1.3,1.4,-18.4),(-.4,1.15,-21),34,6),kam(d,(1.1,1.35,-18.8),(-.4,1.15,-21),30,7)],GERBANG,lampu=[sorot(1,2.5,-19,'#ff9050',.6)])
adegan('teriak',f)
def f(a,z,d):
    cerita('jangan',d,[kai('k',0,13,9,0,[[0,{**TURUN,'mulut':0}]]+[[t+.001,TURUN,'cepat',{'mulut':m}] for t,m in mulut('kenshin',a,z)])],
        [kam(0,(1.1,9.9,15.6),(0,9.8,13),36,-7),kam(d,(.9,9.8,15.1),(0,9.85,13),32,-8)],lampu=[sorot(1,11,15,'#9080ff',.6)])
adegan('jangan',f)
def f(a,z,d):
    cerita('napas',d,[kai('k',0,13,9,0,[[0,TURUN],[d*.5,{**TURUN,'kp':-.14},'lembut'],[d,TURUN,'lembut']])],
        [kam(0,(1.0,9.5,15.3),(0,9.8,13),34,-6),kam(d,(.6,9.4,14.7),(0,9.8,13),30,-4)],kilat=[dict(petir((-.5,9.4,13.2),(.5,10.2,13.1),.2,.3),tenang=1,kuat=.9),dict(petir((.4,9.3,13.2),(-.3,9.9,13.1),1.3,1.36),tenang=1,kuat=.5)],lampu=[sorot(1,10.5,14,'#6050a0',.4)],sfx=[(.2,'petir_bilah',.3)])
adegan('napas',f)
def f(a,z,d):
    ps=[org(f'p{i}','penjaga',x,z_,ar_(x,z_,0,13),'tegak',9,pindah=[[0,-1.0],[d,.5,'lurus']]) for i,(x,z_) in enumerate(BESI)]
    cerita('maju',d,ps+[kai('k',0,13,9,0,[[0,{**TURUN,'mulut':0}]]+[[t+.001,TURUN,'cepat',{'mulut':m}] for t,m in mulut('kenshin',a,z)])],
        [kam(0,(.4,9.35,7.0),(0,9.9,13),44,10),kam(L('Aku nggak bisa')-a,(.3,13,8.4),(0,9.5,13),52,-8),kam(d,(.2,16.5,8.6),(0,9.2,13),54,6)],
        guncang=[[.2+.45*i,.2,.1] for i in range(int(d/.45))],lampu=[sorot(0,12,13,'#ff3020',.7)],sfx=[(.2+.45*i,'zirah_langkah_'+'ab'[i%2],.8) for i in range(int(d/.45))])
adegan('maju',f)
# --- gelap ---
BEKU=[org(f'p{i}','penjaga',x,z_,ar_(x,z_,0,13),[[0,'tegak']],9) for i,(x,z_) in enumerate(BESI)]
def f(a,z,d):
    cerita('lampu1',d,[],[kam(0,(16,19,-18),(0,6,16),50,3),kam(d,(14,18,-15),(0,6,16),47,1)],padam=(1,),lampu=[sorot(0,9,13,'#ffb060',.4)],sfx=[(.2,'mesin_mati',1.0),(.25,'dentam',.6)])
SHOT_TERANG=None
adegan('lampu1',f)
def f(a,z,d):
    s1=d*.45
    cerita('lampu2',s1,[],[kam(0,(14,18,-15),(0,6,16),47,1),kam(s1,(12,19,-12),(0,6,16),50,-1)],padam=tuple(range(0,16,2)),sfx=[(.1,'mesin_mati',.8),(.6,'dentam',.7)])
    cerita('gelap_total',d-s1,[],[kam(0,(12,19,-12),(0,6,16),50,-1),kam(d-s1,(10,22,-9),(0,5,16),54,2)],padam='semua',sfx=[(.05,'mesin_mati',1.0),(.1,'dentam',1.0)])
    SHOT[-2]['terang']=.55; SHOT[-1]['terang']=.3
adegan('lampu2',f)
def f(a,z,d):
    cerita('beku',d*.55,BEKU+[kai('k',0,13,9,0,[[0,TURUN]])],[kam(0,(3,11,7.6),(0,9.8,13),52,6),kam(d*.55,(1.4,10.6,8),(0,9.9,13),48,2)],padam='semua',lampu=[sorot(1,11,9,'#6080d0',.45)],sfx=[(.15,'zirah_derit',1.0),(.5,'uap_desis',.8)])
    SHOT[-1]['terang']=.7
    cerita('rumah_tabib',d*.45,[],[kam(0,(8,15,-12),(-4,9,42),38,0),kam(d*.45,(5,14,-8),(-4,10,42),28,0)],padam=tuple(i for i in range(16) if i!=11),lampu=[sorot(-4,13,37,'#ffd080',1.2)])
    SHOT[-1]['terang']=.75
adegan('beku',f)
# --- Kai ---
def krol_(a,z,x=.6): return org('kr','kroll',x,11.6,ar_(x,11.6,-1.4,14.6),[[0,'heran']],9,'kroll',(a,z))
def kai_(a,z,datang=False): return org('kai','kai',-2.0,15.6,ar_(-2.0,15.6,-.3,13.2),'tegak',9,'kai',(a,z),pegang=[{'jenis':'kunciPas'}],pindah=[[0,-1.2],[.7,0,'lurus']] if datang else [[0,0]])
def potong(nama,fokus,fov,mr,datang=False):
    def f(a,z,d):
        ke,p=((-2.0,10.05,15.6),(1.2,10.2,11.6)) if fokus=='kai' else ((.6,10.05,11.6),(-.7,10.2,15.4))
        cerita(nama,d,[krol_(a,z),kai_(a,z,datang)],[kam(0,p,ke,fov,mr),kam(d,(p[0]*.85+ke[0]*.15,p[1],p[2]*.85+ke[2]*.15),ke,fov-3,mr)],padam=(1,),
            lampu=[sorot(-1,11,14,'#ffb060',.7),sorot(1.5,10.6,11,'#6080d0',.4)],sfx=[(.2,'tapak_geser',.4)] if datang else [])
    return f
adegan('siapa',potong('siapa','kroll',34,7)); adegan('tukang',potong('tukang','kai',40,-6,True)); adegan('apa',potong('apa','kroll',30,9)); adegan('tiga_hari',potong('tiga_hari','kai',36,-3))
def f(a,z,d):
    cerita('kai_mika',d,[org('kai','kai',-.55,13,ar_(-.55,13,.55,13.2),'tegak',9,'kai',(a,z),pegang=[{'jenis':'kunciPas'}]),org('m','mika',.55,13.2,ar_(.55,13.2,-.55,13),'riang' if False else 'tegak',9,'mika',(a,z))],
        [kam(0,(.6,10.1,18.4),(0,9.9,13.1),42,-3),kam(L('Kalau kubilang')-a,(-.8,10.0,18),(0,9.95,13.1),40,3),kam(d,(-.6,10,17.7),(0,10,13.1),38,3)],padam=(1,),lampu=[sorot(0,11,15,'#ffb060',.7)])
adegan('kai_mika',f)
# --- akhir ---
WARGA=['b1','b2','b3','b4','b5','b6','b7']
def f(a,z,d):
    s1=round(d*.5,3)
    wg=[org(f'w{i}',WARGA[i%7],-3.2+1.05*i,-33+(i%3)*.9,0,'tegak',0,pindah=[[0,0],[d,4.2,'lurus']],pegang=[{'jenis':'oborTangan'}]) for i in range(7)]
    ob=[dict(jenis='obor',di=W(x,-27.6),isi=dict(h=2.1)) for x in (-3.6,3.6)]
    cerita('obor',s1,wg,[kam(0,(.6,2.0,-20),(0,1.2,-30),52,3),kam(s1,(3.6,4.4,-19),(0,1.0,-30),50,-3)],GERBANG+ob,lampu=[sorot(x,2.2,-29,'#ff9030',.9) for x in (-2,2)],sfx=[(.1,'pintu_besi' if False else 'dentam',.7)])
    du=[org(f'w{i}',WARGA[i%7],math.sin(i/7*6.28)*1.9,-31+math.cos(i/7*6.28)*1.9,ar_(math.sin(i/7*6.28)*1.9,-31+math.cos(i/7*6.28)*1.9,0,-31),'duduk',0,pegang=[{'jenis':'roti'}]) for i in range(7)]
    cerita('makan',d-s1,du,[kam(0,(.4,3.4,-24),(0,.7,-31),46,-2),kam(d-s1,(2.6,4.8,-23.6),(0,.6,-31),50,3)],GERBANG+[B('kuali',0,-31),B('tumpuk',-2.8,-29.4,0,dict(n=6))],lampu=[sorot(0,2.4,-30,'#ffa040',1.1)])
adegan('obor',f)
def f(a,z,d):
    kr=org('kr','kroll',-.6,-36,90,dorong(d,.8,cd=.1,alis=-.6,tl=[14,96],tr=[14,96],zl=33,zr=33),0,pindah=[[0,0],[d,3.6,'lurus']])
    gr=dict(jenis='gerobak',di=[0,0],ikut='kr',maju=-1.07,samping=.0375,s=.73,arah=180,isi=dict(muat=2))
    cerita('kabur',d,[kr],[kam(0,(3.4,1.45,-33.6),(-.6,1.05,-36),42,-2,gerak='lurus'),kam(d,(6.6,1.45,-34.0),(2.8,1.05,-36),40,2,gerak='lurus')],[gr],lampu=[sorot(2,2.6,-33,'#6080ff',.6),sorot(1,2.0,-33.5,'#ffb060',.6)],sfx=[(.2,'gigi_putar',.5)])
adegan('kabur',f)
def f(a,z,d):
    cerita('halaman',d,[org('kr','kroll',0,-36,0,[[0,'baca','lembut',{'mulut':0}]]+[[t+.001,'baca','cepat',{'mulut':m}] for t,m in mulut('kroll',a,z)],0,pegang=[{'jenis':'catatan'}])],
        [kam(0,(.9,1.9,-33),(0,1.45,-36),42,5),kam(d,(.25,1.7,-34),(0,1.65,-36),34,9)],lampu=[sorot(.8,2.4,-34,'#ff5030',.8)],sfx=[(.2,'kain_gesek',.4)])
adegan('halaman',f)
# ======================= susun =======================
tokoh['lotte']=dict(nama='Lotte',unsur='angin',senjata=None,mata='#5a6a4a',rambut=dict(gaya='sanggulRendah',w='#8a4a2a',t='#c07a48',dahi=8),gaya='buruhWanitaTempa',badan=dict(jenis='mantel',w='#4e5a4a',w2='#6a5a48',w3='#a89a70'),cewek=1,besar=1.02,kacamata='#3a2c20',rinci=1,gayaPenuh=1,polos=1,proporsi=dict(t=.96,kp=.92,l=.9,d=.94,lg=.86,kk=1,pg=-.08,dd=.02,ot=.4,ph=.2,bd=.9,fg=.9))
tokoh['kroll']=dict(nama='Kroll',unsur='angin',senjata=None,mata='#8a2a20',jenisMata='tajam',rambut=dict(gaya='samping',w='#141012',t='#3a3038',dahi=16),gaya='ottoTempa',badan=dict(jenis='mantel',w='#46141c',w2='#c0a060',w3='#1a0c10'),kacamata='#c0a060',besar=1.18,rinci=1,gayaPenuh=1,polos=1,proporsi=dict(t=1.05,kp=.86,l=.96,d=.96,lg=1.0,kk=1,pg=0,dd=0,ot=.3,ph=.15))
AKHIR=J_['_akhir']
waktu=sorted([(J_[x],fn) for x,fn in URUT],key=lambda q:q[0])
CEPAT={J_[x] for x in ('kilat','serbu','putar','rentet','lompat','godam','udara','pedang','balas','orbit','akhir','tebas_besi')}
def padatkan(s,k=.5):
    def baris(L,idx=(0,)):
        for q in L or []:
            for i in idx: q[i]=round(q[i]*k,4)
    s['dur']=round(s['dur']*k,3)
    for o in s['aktor']:
        for n in ('laku','pindah','lompat','putar','hadap','tempuh'): 
            if isinstance(o.get(n),list): baris(o[n])
        baris(o.get('seret'),(0,1))
        if o.get('gema'): baris(o['gema'].get('jendela'),(0,1))
    baris(s['kamera']['kunci'] and None)
    for q in s['kamera']['kunci']: q['t']=round(q['t']*k,4)
    baris(s.get('guncang'),(0,))
    for q in s.get('semburan',[])+s.get('busur',[])+s.get('hentak',[]):
        for n in ('t','mulai','henti','sampai'):
            if n in q: q[n]=round(q[n]*k,4)
    for q in s.get('kilat',[]): baris(q.get('jendela'),(0,1))
    if isinstance(s.get('henti'),list): baris(s['henti'])
    for b in s.get('benda',[]):
        if 'terbang' in b: b['terbang']={**b['terbang'],'t0':b['terbang']['t0']*k,'t1':b['terbang']['t1']*k}
    s['_sfx']=[(q*k,m,g) for q,m,g in s.get('_sfx',[])]
for i,(a,fn) in enumerate(waktu):
    z=waktu[i+1][0] if i+1<len(waktu) else AKHIR
    assert z-a>.6,(i,a,z); n0=len(SHOT)
    if a in CEPAT:
        fn(a,a+2*(z-a),round(2*(z-a),3))
        for s_ in SHOT[n0:]: s_['benda']=[dict(b) for b in s_['benda']]; padatkan(s_)
    else: fn(a,z,round(z-a,3))
    j=sum(s['dur'] for s in SHOT[n0:]); assert abs(j-(z-a))<.05,(SHOT[n0]['nama'],j,z-a)
for s_ in SHOT:
    if s_['nama'] in ('godam','pedang','udara','balas'):
        for k in s_['kamera']['kunci']:
            p,e=k['p'],k['ke']; k['p']=[e[0]+(p[0]-e[0])*1.75, e[1]+max(2.6,(p[1]-e[1])*1.6+1.2), e[2]+(p[2]-e[2])*1.75]
def lerp(P,t,i=1):
    if not P: return 0
    if t<=P[0][0]: return P[0][i]
    for q,w in zip(P,P[1:]):
        if q[0]<=t<=w[0]: return q[i]+(w[i]-q[i])*((t-q[0])/max(1e-6,w[0]-q[0]))
    return P[-1][i]
for s_ in SHOT:
    for o in s_['aktor']:
        if o.get('y',None)==0: del o['y']
    if s_['nama'] not in ('kilat','serbu','putar','lompat','godam','udara','pedang','balas','orbit','akhir'): continue
    for o in s_['aktor']:
        if o['nama']!='k' and o['tokoh']!='kenshin': continue
        baru=[]
        for q in o['laku']:
            if baru and len(q)>2 and q[2]=='cepat' and q[0]-baru[-1][0]>.09: baru.append([round(q[0]-.06,3),baru[-1][1],'lurus']+baru[-1][3:])
            baru.append(q)
        o['laku']=baru
for s_ in SHOT:   # efek pedang hanya saat mengena: busur yang berdekatan waktunya dibuang
    if 'blink' in s_['nama']: continue
    pakai=[]
    for q in sorted(s_.get('busur',[]),key=lambda q:q['t']):
        if not pakai or q['t']-pakai[-1]['t']>=.24: pakai.append(q)
    s_['busur']=pakai
# tokoh kini berdiri lebih tinggi: bidikan dialog dinaikkan sedikit
NAIK={'jangan':.42,'napas':.52,'gerbang':.14,'pulang':.08,'puncak_b':.3,'siapa':.2,'apa':.2,'tukang':.08,'tiga_hari':.08,'kai_mika':.1,'halaman':.06}
for s_ in SHOT:
    q=NAIK.get(s_['nama'])
    if q:
        for k in s_['kamera']['kunci']: k['p'][1]+=q*.6; k['ke'][1]+=q
# bingkai per bidikan dibulatkan terhadap waktu absolut supaya tidak bergeser dari VO
t=0; SFXA=[]
for i,s in enumerate(SHOT):
    s['nama']=f"{i:02d}_{s['nama']}"; s['mulai']=round(t,3); n=round((t+s['dur'])*30)-round(t*30)
    SFXA+=[(round(t+q,3),m,g) for q,m,g in s.pop('_sfx',[])]; t+=s['dur']; s['nbingkai']=n
    for k in s['kilat']: k['tenang']=1; k['kuat']=min(k.get('kuat',1.7),1.7)
    s.pop('gambarBentur',None); s['lihat']=[round(s['dur']*u,2) for u in (.15,.55,.9)]
tk={}
for s in SHOT:
    for o in s['aktor']: tk[o['tokoh']]=tokoh[o['tokoh']]
json.dump(dict(fps=30,tokoh=tk,bidikan=SHOT),open(S+'eps7/eps7.json','w'),ensure_ascii=False)
json.dump(sorted(SFXA),open(S+'eps7/sfx.json','w'))
print(len(SHOT),'bidikan',round(t,2),'dtk',sum(s['nbingkai'] for s in SHOT),'bingkai')
for s in SHOT: print(s['nama'],s['mulai'],s['dur'],len(s['aktor']),end=' ; ')
