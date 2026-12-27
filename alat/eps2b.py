import json,copy
base='/home/user/kartun-kisah/contoh/'
e=json.load(open(base+'serial_2_kai_dari_dlaga.json')); old=e['adegan']; tk=e['tokoh']
e['nama']='video_eps2_kai'; e.pop('subtitle',None); e['jumlahCek']=2
tk['kai'].update(kacamata='#1a1418', modern={'celana':'#2a3550'}, badan={'jenis':'rompi','w':'#c4552c','w2':'#f4f1ea','w3':'#7a3018'}); tk['kai'].pop('syal',None)
tk['ayah'].update(modern={'celana':'#3a3428','kaos':'#e8e2d2'}, badan={'jenis':'mantel','w':'#4a5a34','w2':'#4a5a34','w3':'#2a321e'}, sepatu='#5a3a22'); tk['ayah'].pop('jubah',None); tk['ayah'].pop('ikat',None)
tk['ibu'].update(modern={'rok':1,'celana':'#2a2430','kaos':'#f2e8da'}, badan={'jenis':'mantel','w':'#8a3048','w2':'#8a3048','w3':'#4a1626'}, ekor={'w':'#8a3048','d':'#5a1c30','n':6,'p':52}); tk['ibu'].pop('syal',None)
tk['kakak'].update(kacamata='#16161e', modern={'celana':'#2c2c34','kaos':'#f4f4f6'}, badan={'jenis':'mantel','w':'#1e3a64','w2':'#1e3a64','w3':'#101c34'}); tk['kakak'].pop('syal',None); tk['kakak'].pop('jubah',None)
tk['kakak']['rambut']={'gaya':'samping','w':'#1c1a22','t':'#4a4460'}
e['modern']=1; e['hidup']=1
for nama,plat,aksen,cape,p in (('kai','#3a4658','#38d8ff','#8a241c',76),('ayah','#4c5040','#ffb43c','#26361e',86),('ibu','#5c3c4a','#ff9ac4','#54182c',80),('kakak','#33456a','#8ae8ff','#16264a',80)):
    tk[nama]['zirahModern']={'w':plat,'aksen':aksen}; tk[nama]['jubah']={'w':cape,'d':cape,'n':6,'p':p}
tk['kai']['badan'].update(w='#1f5fc4', w3='#123a7c'); tk['kai']['modern']={'celana':'#1c2c52'}; tk['kai']['zirahModern']={'w':'#24447e','aksen':'#46e0ff'}; tk['kai']['jubah'].update(w='#1a4a9c', d='#1a4a9c')
tk['kakak']['badan'].update(w='#b0252c', w2='#b0252c', w3='#64121a'); tk['kakak']['modern']={'celana':'#3a1a20','kaos':'#f4f4f6'}; tk['kakak']['zirahModern']={'w':'#7a2430','aksen':'#ffc04a'}; tk['kakak']['jubah'].update(w='#8a161e', d='#8a161e')
tk['ayah'].pop('jenggot',None); tk['ayah'].update(tua=1, ramah=1, rambut={'gaya':'belakang','w':'#6e6862','t':'#c4bdb6'})
L=[("a","Di Dlaga, kalau ada masalah, orang tidak mencari penguasa."),("b","Mereka mencari Kai."),
("c","Warung sepi? Kai turun ke dapur, dan besoknya orang antre."),("d","Panen susah dijual? Kai yang atur dagangnya."),
("e","Warga ribut? Kai duduk, mendengar, lalu tahu siapa butuh apa."),("f","Irigasi rusak? Dia tidak cuma memperbaiki, dia bikin yang lebih canggih."),
("g","Pelan-pelan, kampung itu maju."),("h","Padahal, Kai cuma orang biasa."),("i","Tidak punya api, tidak punya petir."),
("j","Yang dia punya, ayah yang hebat,"),("k","ibu yang anggun dan bijaksana,"),("l","dan kakak seorang cendekiawan."),
("m","Tapi tidak semua orang senang."),("n","Ada yang iri, sampai Kai difitnah mencuri beras, padahal dia yang membagikannya."),
("o","Urusan cinta? Tiga kali jatuh cinta, tiga kali kandas."),("p","Dia tidak tahu, banyak yang diam-diam menunggunya."),
("q","Lalu suatu malam, langit Dlaga jadi merah."),("r","Pasukan datang dari semua arah."),("s","Kakaknya membaca panji mereka, dan wajahnya pucat."),
("t","Mereka tidak datang untuk merebut Dlaga."),("u","Mereka datang untuk mengambil satu orang."),("v","Dan namanya... Kai.")]
e['naskah']=[{'id':i,'teks':t,'jeda':.25} for i,t in L]; e['durasi']='@v.akhir+1.4'
def W(kerja,x,z,arah=1,**k): return dict(kerja=kerja,x=x,z=z,arah=arah,**k)
def S(mulai,latar,warga,kam,dur=3,**k):
    (x,y,l),(x2,y2,l2)=kam
    return dict(mulai=mulai,sempit=0,latar=latar,warga=warga,kamera=[{'t':0,'x':x,'y':y,'lebar':l},{'t':dur,'x':x2,'y':y2,'lebar':l2,'gerak':'lurus'}],fokus=3.2,**k)
def buka(tok,at,kerja,x,z,arah=1,**k): return W(kerja,x,z,arah,tokoh=tok,siluet=[at,.3],sempit=1,**k)
def kejut(at): return dict(kilasan=[[at,.55,.35]],sfx=[{'t':at,'n':'dentam','g':.5},{'t':at,'n':'wus','g':.6}])
A=[]
A.append(S(0,'dunia:dlaga',[W('protes',-1.3,-1.2),W('sedih',1.3,-1.0,-1),W('ngobrol',-.4,-2),W('tuduh',.7,-2.2,-1),W('jalan',-2.2,-3,laju=.4)],((-.3,1.8,5.0),(.1,1.7,4.2)),4,lokasi=['Dlaga','tanpa penguasa']))
A.append(S('@b-0.15','dunia:dlaga',[buka('kai','@b:Kai-0.1','tegak',0,.4,hadap=[[0,8],[1.2,70]]),W('lambai',-1.5,-1.4),W('lambai',1.5,-1.3,-1),W('tonton',2.2,-2.4,-1)],((0,1.9,3.4),(0,1.85,2.7)),2,lokasi=['Kai','yang selalu dicari'],**kejut('@b:Kai-0.1')))
A.append(S('@c-0.12','dunia:dlaga_rumah',[W('aduk',-.3,.2,tokoh='kai',hadap=60),W('tonton',1.2,-.5,-1),W('beli',1.9,-1.0,-1),W('ngobrol',-1.6,-1.3)],((-.2,1.6,4.0),(.2,1.55,3.4)),4,lokasi='Dapur'))
A.append(S('@d-0.12','dunia:dlaga',[W('bagi',-.4,.2,tokoh='kai',hadap=55),W('beli',.8,0,-1),W('panggul',1.8,-1.4,-1),W('pikul',-2.0,-2.0),W('gerobak',0,-3)],((.2,1.7,4.6),(0,1.65,3.8)),3,lokasi='Dagang'))
A.append(S('@e-0.12','dunia:dlaga',[W('siasat',0,.3,tokoh='kai',hadap=40),W('tuduh',-1.2,-.3),W('protes',1.3,-.4,-1),W('tonton',-2.0,-1.5),W('tonton',2.1,-1.6,-1)],((0,1.7,4.6),(0,1.6,3.5)),4.5,lokasi='Musyawarah'))
A.append(S('@f-0.12','dunia:dlaga_sawah',[W('siasat',-.6,.3,tokoh='kai',hadap=62),W('gergaji',.7,-.2,-1),W('cangkul',1.9,-1.4,-1),W('pikul',-2.1,-1.8),W('tempa',.1,-2.2)],((-.4,1.8,4.8),(.3,1.7,4.0)),5,lokasi='Irigasi baru',bendungan={'z':-3.6,'tinggi':1.3,'lebar':6}))
A.append({'mulai':'@g-0.12','latar':'dunia:dlaga/tinggi','lokasi':['Dlaga','pelan-pelan maju'],'kamera':[{'t':0,'x':6,'y':.2,'lebar':4.1,'ikutNaik':1},{'t':2.6,'x':-6,'y':.1,'lebar':3.7,'maju':70,'gerak':'lurus','ikutNaik':1}]})
A.append(S('@h-0.12','dunia:dlaga_senja',[W('senyum',0,.4,tokoh='kai',hadap=[[0,30],[2,75]])],((0,1.85,3.0),(0,1.85,2.5)),2.5))
for n in (2,3):
    a=copy.deepcopy(old[n]); a['mulai']='@i-0.12' if n==2 else '@i:petir-0.3'; a['kamera']=[{'t':0,'x':0,'y':1.75,'lebar':4.2},{'t':1.4,'x':0,'y':1.65,'lebar':3.5,'gerak':'lurus'}]; A.append(a)
A.append(S('@j-0.12','dunia:dlaga_rumah',[buka('ayah','@j:ayah-0.1','gagah',0,.2,hadap=[[0,15],[2,70]]),W('tonton',1.9,-1.6,-1)],((0,1.9,3.8),(0,1.95,3.0)),3,lokasi=['Ayah','yang hebat'],**kejut('@j:ayah-0.1')))
A.append(S('@k-0.12','dunia:dlaga_rumah',[buka('ibu','@k:anggun+0.1','senyum',0,.2,-1,hadap=[[0,85],[2,50]]),W('jemur',1.9,-2.0,-1)],((0,1.7,3.6),(0,1.8,2.9)),3,lokasi=['Ibu','anggun dan bijaksana'],**kejut('@k:anggun+0.1')))
A.append(S('@l-0.12','dunia:dlaga_rumah',[buka('kakak','@l:cendekiawan','siasat',-.3,.3,hadap=[[0,80],[2,45]]),W('senyum',1.2,-.6,-1,tokoh='kai')],((0,1.75,3.8),(-.2,1.8,3.0)),3,lokasi=['Kyui','kakak sang cendekiawan'],**kejut('@l:cendekiawan')))
a=copy.deepcopy(old[16]); a['mulai']='@m-0.12'; A.append(a)
a=copy.deepcopy(old[17]); a['mulai']='@n:difitnah-0.35'; A.append(a)
a=copy.deepcopy(old[18]); a['mulai']='@n:padahal-0.1'; A.append(a)
a=copy.deepcopy(old[19]); a['mulai']='@o-0.12'; A.append(a)
for n,m in ((20,'@o:Tiga-0.1'),(22,'@o:kandas-0.9')):
    a=copy.deepcopy(old[n]); a['mulai']=m; a.pop('lokasi',None); a.pop('sfx',None); a.pop('kilasan',None)
    for w in a['warga']: w.pop('sampai',None)
    A.append(a)
a=copy.deepcopy(old[23]); a['mulai']='@p-0.15'; A.append(a)
a=copy.deepcopy(old[24]); a['mulai']='@q-0.12'; A.append(a)
a=copy.deepcopy(old[25]); a['mulai']='@q:langit-0.1'
for k in ('hentak','kilasan','guncang','sfx'):
    a[k]=json.loads(json.dumps(a[k]).replace('@l:merah','@q:merah'))
A.append(a)
P=lambda l:[{'x':x,'z':z,'unsur':u,'tinggi':h} for x,z,u,h in l]
a=copy.deepcopy(old[26]); a['mulai']='@r-0.12'; a['panji']=P([(-2.5,-1.8,'api',3.2),(-1.2,-3.0,'es',3.6),(.15,-4.4,'petir',4.2),(1.1,-2.8,'angin',3.6),(2.1,-1.8,'gelap',3.2)]); A.append(a)
for n,m in ((2,'@r:datang+0.35'),(3,'@r:semua'),(4,'@r:arah+0.1')):
    a=copy.deepcopy(old[n]); a['mulai']=m; a['latar']='dunia:dlaga_merah'; A.append(a)
A.append(S('@s-0.12','dunia:dlaga_merah',[W('tegak',-.5,.3,tokoh='kakak',hadap=[[0,75],[3,35]])],((-.2,2.0,3.6),(-.4,2.0,2.5)),4,lokasi='Kyui membaca panji',panji=P([(.05,-1.5,'gelap',3.0),(-1.6,-2.4,'api',3.2),(.7,-3.2,'petir',3.8)]),wargaBawaan=0,burung=0))
a=copy.deepcopy(old[26]); a['mulai']='@t-0.12'; a['kamera']=[{'t':0,'x':-.6,'y':2.0,'lebar':3.4},{'t':3,'x':.8,'y':1.95,'lebar':3.6,'gerak':'lurus'}]; a['panji']=P([(-1.6,-3.0,'es',3.4),(1.4,-2.6,'angin',3.4)]); a.pop('sfx',None); A.append(a)
a=copy.deepcopy(old[4]); a['mulai']='@u-0.12'; a['latar']='dunia:dlaga_merah'; a['kamera']=[{'t':0,'x':0,'y':1.8,'lebar':4.2},{'t':3,'x':0,'y':1.85,'lebar':2.4,'gerak':'lurus'}]; A.append(a)
A.append(S('@v-0.12','dunia:dlaga_merah',[W('tegak',0,.6,tokoh='kai',hadap=[[0,20],[2,78]]),W('jalan',-2.0,-3,tokoh='malam',siluet=1,bawa=1,laju=.05),W('jalan',1.9,-3,-1,tokoh='bara',siluet=1,bawa=1,laju=.05)],((0,1.95,3.4),(0,1.95,2.2)),3,lokasi=['Kai','yang mereka cari'],panji=P([(-1.35,-3.0,'gelap',3.6),(.6,-3.0,'api',3.6)]),wargaBawaan=0,burung=0,hentak=['@v:Kai'],kilasan=[['@v:Kai',.5,.4]],sfx=[{'t':'@v:Kai','n':'dentam','g':1}]))

e['lincah']=1; e['mantap']=.8; e['sfxDb']=-5; e.pop('duaan',None); e['kaburGerak']=1; e['lebur']=.34
C='cepat'
def cari(n,tok=None,ker=None,k=0):
    L=[w for w in A[n]['warga'] if (tok is None or w.get('tokoh')==tok) and (ker is None or w['kerja']==ker)]; return L[k]
def laku(w,J,**k): w['laku']=[list(q) for q in J]; w.pop('laju',None); w['kerja']='tegak'; w.update(k)
def kam(n,*K):
    A[n]['kamera']=[dict(zip(('t','x','y','lebar','miring','gerak'),q)) for q in K]
def bunyi(n,*S): A[n].setdefault('sfx',[]); A[n]['sfx']+= [{'t':t,'n':m,'g':g} for t,m,g in S]
riang=lambda t:[[0,'tegak'],[t,'ancang',C],[t+.22,'riang',C],[t+.42,'ancang',C,{'hy':74}],[t+.62,'riang',C],[t+.84,'santai',C]]
sorak=lambda t:dict(lompat=[[0,0],[t+.1,0],[t+.26,.24,'naik'],[t+.42,0,'jatuh'],[t+.5,0],[t+.66,.24,'naik'],[t+.82,0,'jatuh']])
tepuk=lambda t,n=5:[[0,'santai'],[t,'tepuk',C]]+[[round(t+.11*(i+1),3),'tepuk2' if i%2==0 else 'tepuk',C] for i in range(2*n)]+[[t+.11*(2*n+2),'santai','lembut']]
# 0 pembuka: orang bertengkar, menoleh mencari seseorang
laku(cari(0,ker='tuduh'),[[0,'tunjuk'],[.5,'ancang',C],[.68,'tunjuk',C],[1.5,'lerai',C],[2.1,'tunjuk',C],[3.0,'geleng',C],[3.5,'sapa',C],[3.8,'sapa2',C],[4.1,'sapa',C]])
laku(cari(0,ker='sedih'),[[0,'lesu'],[1.3,'geleng',C],[2.0,'lesu','lembut'],[3.0,'dengar',C],[3.8,'tengadah',C]])
kam(0,(0,-.5,1.9,5.4,.02),(1.9,-.1,1.75,4.5,-.01,'lurus'),(2.25,.35,1.7,3.9,-.03,C),(4.5,.5,1.7,3.7,-.02,'lurus'))
# 1 Kai: berlari masuk sebagai siluet, mengerem, sibak jubah
laku(cari(1,'kai'),[[0,'tegap'],[.42,'tegap'],[.60,'rem',C],[.78,'rem'],[.96,'sibak',C],[1.30,'sibak'],[1.50,'kacamata',C],[1.85,'kacamata'],[2.05,'pinggang',C]],pindah=[[0,-2.3],[.55,-.22,'lurus'],[.82,0,C]],hadap=[[0,20],[.55,24],[.92,72],[2,66]],silang=0)
for k in (0,1): laku(cari(1,ker='lambai'),[[0,'dengar'],[.75+.1*k,'ancang',C],[.95+.1*k,'sapa',C],[1.15,'sapa2',C],[1.35,'sapa',C],[1.55,'sapa2',C],[1.75,'sapa',C],[1.95,'sapa2',C],[2.15,'sapa',C]])
kam(1,(0,-.9,1.6,3.9,.03),(.55,-.25,1.7,3.6,.03,'lurus'),(.95,0,1.92,2.5,-.03,C),(2.4,0,1.95,2.25,-.01,'lurus'))
bunyi(1,(.05,'tapak',.8),(.24,'tapak',.8),(.42,'tapak',.8),(.56,'gesekan',.7),(.90,'kibas',.9))
# 2 dapur: masuk meluncur, mengaduk, mencicip, lalu orang antre
laku(cari(2,ker='tonton'),[[0,'dengar'],[2.2,'tengadah',C],[2.6,'ancang',C],[2.8,'riang',C],[3.0,'ancang',C],[3.3,'siapTangkap',C],[3.9,'santai',C]],lompat=[[0,0],[2.68,0],[2.84,.22,'naik'],[3.0,0,'jatuh']])
laku(cari(2,ker='beli'),[[0,'tegak'],[2.0,'tegak'],[3.0,'santai'],[3.4,'sapa',C],[3.6,'sapa2',C],[3.8,'sapa',C],[4.1,'santai',C]],pindah=[[0,1.6],[1.9,1.6],[3.0,-.05,'lurus']])
for i,(x,z) in enumerate(((2.6,-.75),(3.3,-1.0))): A[2]['warga'].append(W('tegak',x,z,-1)); laku(A[2]['warga'][-1],[[0,'tegak'],[2.9+.2*i,'santai'],[3.4+.2*i,'tepuk',C],[3.5+.2*i,'tepuk2',C],[3.6+.2*i,'tepuk',C],[3.7+.2*i,'tepuk2',C],[4.1,'santai',C]],pindah=[[0,1.8],[2.0+.15*i,1.8],[3.1+.2*i,-.15,'lurus']])
kam(2,(0,-.35,1.55,4.0,-.02),(1.05,-.3,1.5,3.6,-.02,'lurus'),(1.4,.0,1.42,2.6,.03,C),(2.35,.05,1.42,2.45,.03,'lurus'),(2.8,.55,1.55,4.1,-.01,C),(4.5,.7,1.55,3.8,0,'lurus'))
bunyi(2,(1.35,'kibas',.5),(2.82,'mendarat',.4))
# 3 dagang: Kai melempar karung, pembeli menangkap
laku(cari(3,'kai'),[[0,'karung'],[.45,'karung','lembut',{'hy':74}],[.98,'karungAyun',C],[1.12,'karungAyun','lurus',{'hy':66}],[1.26,'lempar',C],[1.55,'lempar'],[1.85,'tunjuk',C],[2.25,'tunjuk'],[2.5,'pinggang',C]],barang={'jenis':'karung','lempar':[1.25,1.70],'ke':'penangkap','busur':26},x=-.62,z=.1,hadap=[[0,34],[1.1,20],[1.7,22],[2.5,62]])
laku(cari(3,ker='beli'),[[0,'dengar'],[.8,'siapTangkap',C],[1.67,'siapTangkap'],[1.86,'tangkap',C],[2.1,'karung',C],[2.4,'karung','lembut',{'cd':-.1,'mulut':.8,'alis':-.6}],[3.0,'karung']],barang={'jenis':'karung','dari':1.70},hadap=24,nama='penangkap',x=1.05,z=.1,arah=-1)
kam(3,(0,-.1,1.55,4.3,.02),(1.1,.0,1.5,3.6,.03,'lurus'),(1.55,.35,1.45,3.1,-.04,C),(2.3,.35,1.45,3.0,-.03,'lurus'),(2.6,.0,1.6,3.5,.01,C),(3.2,0,1.6,3.4,0,'lurus'))
bunyi(3,(1.12,'desing',.7),(1.70,'hantam_ringan',.45))
# 4 ribut: Kai melompat ke tengah, melerai, duduk mendengar, paham, menunjuk
laku(cari(4,'kai'),[[0,'gulung'],[.30,'gulung'],[.46,'mendarat',C],[.70,'mendarat'],[.92,'lerai',C],[1.55,'lerai'],[1.85,'duduk',C],[2.7,'duduk'],[2.95,'dengar',C,{'hy':52,'kl':[-26,0],'kr':[24,0],'tr':[19,114]}],[3.7,'dengar','lembut',{'hy':50,'kl':[-26,0],'kr':[24,0],'tr':[19,112]}],[4.0,'paham',C],[4.35,'paham'],[4.55,'tunjuk',C],[4.85,'tunjuk'],[5.05,'tunjukBalik',C],[5.6,'pinggang',C]],pindah=[[0,-1.0],[.44,0,'lurus']],lompat=[[0,1.0],[.44,0,'jatuh']],putar=[[0,2.2],[.40,6.283,'lurus'],[.401,0]],hadap=[[0,30],[.9,80],[2.9,58],[3.9,72],[4.6,42],[5.05,70]])
laku(cari(4,ker='tuduh'),[[0,'tunjuk'],[.22,'ancang',C],[.36,'tunjuk',C],[.75,'kaget',C],[1.6,'sinis',C],[2.5,'tunjuk',C],[2.75,'lerai',C],[3.0,'tunjuk',C],[3.9,'santai',C],[4.7,'dengar',C],[5.05,'hormat',C],[5.6,'santai','lembut']])
laku(cari(4,ker='protes'),[[0,'lerai'],[.2,'tunjuk',C],[.75,'kaget',C],[1.7,'geleng',C],[2.9,'lerai',C],[3.3,'tunjuk',C],[3.9,'santai',C],[4.65,'tengadah',C],[5.2,'tepuk',C],[5.31,'tepuk2',C],[5.42,'tepuk',C],[5.53,'tepuk2',C],[5.64,'tepuk',C]])
kam(4,(0,0,1.9,4.9,.02),(.40,0,1.6,4.2,.02,'lurus'),(.95,0,1.65,3.2,-.03,C),(1.75,0,1.6,3.1,-.02,'lurus'),(2.1,0,1.3,2.8,.02,C),(3.8,0,1.3,2.5,.02,'lurus'),(4.1,0,1.75,2.9,-.03,C),(5.8,0,1.65,3.5,0,'lurus'))
A[4]['guncang']=[[.46,.35]]; bunyi(4,(.05,'kibas',.8),(.45,'mendarat',.9),(.86,'kibas',.7),(4.5,'desing',.5),(5.0,'desing',.5))
# 5 irigasi: periksa, palu tiga kali, menunjuk hasil
laku(cari(5,'kai'),[[0,'jongkok'],[.75,'jongkok','lembut',{'tr':[42,26]}],[1.0,'pikir',C],[1.4,'pikir'],[1.62,'paluAtas',C],[1.75,'paluKena',C],[1.98,'paluAtas',C],[2.12,'paluKena',C],[2.35,'paluAtas',C],[2.49,'paluKena',C,{'hy':60}],[2.75,'paluKena'],[3.0,'paham',C],[3.4,'paham'],[3.65,'tunjukBalik',C],[4.2,'tunjukBalik'],[4.45,'pinggang',C]],alat='w_palu',hadap=[[0,30],[.9,56],[1.55,18],[2.7,18],[3.0,66]],pindah=[[0,.1],[1.4,.1],[1.65,.22,C]])
kam(5,(0,-.5,1.35,3.5,.02),(1.0,-.4,1.45,3.2,.01,'lurus'),(1.6,-.1,1.35,2.7,-.04,C),(2.7,0,1.35,2.6,-.04,'lurus'),(3.05,0,1.75,4.4,.01,C),(4.9,.35,1.75,4.6,0,'lurus'))
bunyi(5,(1.75,'hantam_ringan',.5),(1.75,'denting',.25),(2.12,'hantam_ringan',.5),(2.12,'denting',.25),(2.49,'hantam_ringan',.6),(2.49,'denting',.3))
A[5]['guncang']=[[2.49,.2]]
# 7 orang biasa: berjalan ke kamera, membetulkan kacamata, tersenyum
laku(cari(7,'kai'),[[0,'tegak'],[1.15,'tegak'],[1.40,'kacamata',C],[1.8,'kacamata'],[2.05,'santai',C],[2.9,'santai','lembut',{'kp':.06,'mulut':.3}]],pindah=[[0,-1.25],[1.2,0,'lurus']],hadap=[[0,26],[1.1,30],[1.5,72]])
kam(7,(0,-.9,1.75,3.5,.01),(1.15,-.05,1.8,3.1,.01,'lurus'),(1.55,0,1.95,2.2,-.02,C),(2.9,0,1.97,2.05,-.01,'lurus'))
bunyi(7,(.1,'tapak',.4),(.62,'tapak',.4),(1.1,'tapak',.4))
# 10 ayah
laku(cari(10,'ayah'),[[0,'silangD' if 0 else 'tegap'],[1.05,'tegap'],[1.25,'sibak',C],[1.6,'sibak'],[1.85,'pinggang',C],[2.4,'pinggang','lembut',{'kp':.06,'mulut':.4,'alis':-.3}]],hadap=[[0,20],[1.1,24],[1.35,70]])
kam(10,(0,.15,1.7,3.7,.03),(1.1,.1,1.75,3.4,.03,'lurus'),(1.4,0,1.95,2.5,-.03,C),(2.6,0,1.97,2.3,-.01,'lurus')); bunyi(10,(1.2,'kibas',.9))
# 11 ibu: berputar anggun, tangan terulur
laku(cari(11,'ibu'),[[0,'anggun'],[.40,'anggun'],[.75,'belai',C],[1.2,'belai'],[1.6,'anggun','lembut']],hadap=[[0,-70],[.35,-60],[.72,70],[1.6,60]])
kam(11,(0,-.1,1.65,3.4,-.02),(.45,-.05,1.7,3.2,-.02,'lurus'),(.8,0,1.85,2.4,.02,C),(1.9,0,1.87,2.3,.01,'lurus')); bunyi(11,(.42,'kibas',.6))
# 12 Kyui: membaca gulungan, menutup, membetulkan kacamata; Kai menepuk tangan
laku(cari(12,'kakak'),[[0,'baca'],[1.45,'baca','lurus',{'kp':-.26}],[1.72,'kacamata',C],[2.1,'kacamata'],[2.35,'paham',C],[2.9,'paham','lembut',{'tr':[14,160]}]],barang={'jenis':'gulungan','sampai':1.52},hadap=[[0,62],[1.5,62],[1.9,72],[2.4,50]])
laku(cari(12,'kai'),[[0,'dengar'],[1.6,'santai',C],[1.9,'tepuk',C],[2.02,'tepuk2',C],[2.14,'tepuk',C],[2.26,'tepuk2',C],[2.38,'tepuk',C],[2.5,'tepuk2',C],[2.7,'pinggang',C]])
kam(12,(0,-.1,1.65,3.6,.02),(1.4,-.2,1.7,3.2,.02,'lurus'),(1.75,-.25,1.85,2.4,-.03,C),(2.3,-.2,1.85,2.3,-.02,'lurus'),(2.55,.15,1.75,3.1,.01,C),(3,.15,1.75,3.0,0,'lurus')); bunyi(12,(1.5,'kibas',.6))
# 13 iri
laku(cari(13,'iri'),[[0,'sinis'],[.9,'sinis','lembut',{'kp':-.06}],[1.5,'geleng',C],[2.3,'sinis',C],[2.9,'pikir',C],[3.4,'pikir'],[3.6,'tunjuk',C],[4.0,'tunjuk']],hadap=[[0,60],[1.4,30],[2.3,66],[3.5,24]])
kam(13,(0,-.2,1.75,4.0,.02),(2.2,-.3,1.8,3.2,.03,'lurus'),(2.55,-.7,1.95,2.1,-.05,C),(3.4,-.7,1.95,2.0,-.05,'lurus'),(3.65,.1,1.75,3.9,.0,C),(4.2,.15,1.75,3.8,0,'lurus'))
# 14 difitnah
laku(cari(14,'iri'),[[0,'ancang'],[.14,'tunjuk',C],[.6,'tunjuk'],[.8,'ancang',C],[.94,'tunjuk',C],[1.8,'tunjuk']],hadap=[[0,22]])
laku(cari(14,'kai'),[[0,'santai'],[.18,'kaget',C],[.6,'kaget'],[.85,'tahanDiri',C],[1.15,'geleng',C],[1.45,'tahanDiri',C],[1.9,'tahanDiri']],pindah=[[0,0],[.18,0],[.5,.18,C]])
kam(14,(0,-.2,1.75,4.1,-.03),(.2,.1,1.75,3.3,-.06,C),(1.0,.2,1.75,3.0,-.05,'lurus'),(1.2,.4,1.8,2.6,.03,C),(2,.4,1.8,2.5,.03,'lurus')); bunyi(14,(.10,'desing_berat',.6),(.9,'desing',.5))
# 15 membagikan
laku(cari(15,'kai'),[[0,'karung'],[.40,'karung'],[.62,'karungAyun',C],[.80,'lempar',C],[1.05,'lempar'],[1.3,'pinggang',C],[2.2,'pinggang','lembut',{'mulut':.4}]],barang={'jenis':'karung','lempar':[.80,1.16],'ke':'penangkap','busur':18},x=-.55,z=.1,hadap=[[0,30],[1.0,24],[1.4,60]])
laku(cari(15,ker='beli'),[[0,'siapTangkap'],[1.13,'siapTangkap'],[1.30,'tangkap',C],[1.5,'karung',C],[1.6,'hormat',C,{'tl':[24,96],'tr':[26,94]}],[2.0,'karung',C]],barang={'jenis':'karung','dari':1.16},hadap=24,nama='penangkap',z=.1); [w for w in A[15]['warga'] if w['kerja']=='tegak'][-1]['x']=1.05
laku(cari(15,ker='senyum'),riang(1.2),**sorak(1.2)); laku(cari(15,ker='lambai'),riang(1.35),**sorak(1.35))
kam(15,(0,.05,1.55,4.0,.02),(.7,.1,1.5,3.6,.02,'lurus'),(1.1,.3,1.5,3.1,-.03,C),(2.3,.35,1.6,3.6,0,'lurus')); bunyi(15,(.70,'desing',.6),(1.16,'hantam_ringan',.4))
# 16-18 cinta
laku(cari(16,'kai'),[[0,'bungaDada'],[.35,'bungaDada'],[.55,'kacamata',C,{'tr':[24,116],'tl':[8,140]}],[1,'bungaDada',C]],barang={'jenis':'bunga'})
laku(cari(17,'kai'),[[0,'bungaDada'],[.35,'bungaDada'],[.52,'ancang',C,{'tr':[6,100]}],[.68,'bungaUlur',C],[1.15,'bungaUlur'],[1.45,'kaget',C,{'tr':[44,112]}],[1.9,'lesu',C]],barang={'jenis':'bunga','layu':1.55},pindah=[[0,-.7],[.45,0,'lurus']])
laku(cari(18,'kai'),[[0,'bungaDada'],[.25,'bungaDada'],[.42,'bungaUlur',C],[.82,'bungaUlur'],[1.05,'kaget',C,{'tr':[40,110]}],[1.45,'lesu','lembut'],[2.1,'lesu']],barang={'jenis':'bunga','layu':1.0})
laku(cari(18,'cinta3'),[[0,'anggun'],[.45,'dengar',C],[.80,'tolakHalus',C],[1.15,'hormat',C],[1.5,'tegak',C],[2.1,'tegak']],pindah=[[0,0],[1.45,0],[2.3,-.5,'masuk']])
kam(17,(0,-.6,1.65,3.9,.02),(.6,-.4,1.65,3.5,.02,'lurus'),(.8,-.15,1.65,3.0,-.03,C),(2,-.1,1.6,3.3,.02,'lurus'))
kam(18,(0,-.2,1.65,3.4,-.02),(.8,-.15,1.65,3.1,-.02,'lurus'),(1.1,-.5,1.75,2.3,.04,C),(2.2,-.5,1.7,2.1,.04,'lurus')); bunyi(17,(.6,'kibas',.4)); bunyi(18,(1.0,'dentam',.4))
# 19 tidak tahu ada yang menunggu
laku(cari(19,'kai'),[[0,'lesu'],[.5,'lesu'],[1.1,'tegak','lembut'],[1.4,'kacamata',C],[1.8,'kacamata'],[2.1,'santai',C],[3.2,'santai'],[4.6,'tegak']],pindah=[[0,0],[2.6,0],[4.6,1.5,'masuk']],hadap=[[0,60],[2.2,60],[2.8,30]])
for k,w in enumerate([w for w in A[19]['warga'] if not w.get('tokoh')]):
    t=1.5+.22*k; laku(w,[[0,'tegak'],[t,'dengar',C],[t+.7,'belai' if k%2 else 'sapa',C],[t+1.2,'sapa2' if k%2==0 else 'bungaDada',C],[t+2,'lesu' if k%3==0 else 'anggun','lembut']])
kam(19,(0,0,1.9,2.6,.01),(1.3,0,1.9,2.9,.01,'lurus'),(1.75,.1,1.75,4.4,-.02,C),(4.6,.6,1.7,4.0,0,'lurus'))
# 20-21 langit merah
laku(cari(20,'kai'),[[0,'tegak'],[.75,'tegak'],[.95,'tengadah',C],[1.6,'tengadah']],pindah=[[0,-.8],[.8,0,'lurus']],hadap=[[0,28],[.85,34],[1.1,60]])
laku(cari(21,'kai'),[[0,'tengadah'],[.55,'tengadah'],[.75,'kaget',C],[1.15,'kaget'],[1.4,'tegap',C],[1.9,'tegap']],pindah=[[0,0],[.6,0],[.85,-.22,C]])
bunyi(21,(.70,'kibas',.8))
# 26 Kyui membaca panji
laku(cari(26,'kakak'),[[0,'baca',C,{'kp':.1}],[.55,'baca','lembut',{'kp':.18}],[.8,'kacamata',C],[1.45,'kacamata'],[1.7,'tunjuk',C,{'tr':[54,146]}],[2.2,'tunjuk','lurus',{'tr':[54,146]}],[2.5,'kaget',C],[3.6,'kaget','lurus',{'cd':-.24}]],hadap=[[0,30],[.8,60],[1.65,26],[2.5,58]],pindah=[[0,0],[2.35,0],[2.7,-.25,C]],barang={'jenis':'gulungan','sampai':.62})
kam(26,(0,-.2,1.9,3.4,.02),(1.3,-.3,1.95,2.9,.02,'lurus'),(1.75,-.05,2.0,3.3,-.04,C),(2.35,-.05,2.0,3.3,-.04,'lurus'),(2.65,-.75,1.98,2.0,.05,C),(3.8,-.75,1.98,1.9,.05,'lurus')); bunyi(26,(1.65,'desing',.5),(2.46,'kibas',.7))
# 29 Kai: jubah tersibak, kuda-kuda
laku(cari(29,'kai'),[[0,'tegak'],[.9,'tegak','lurus',{'kp':-.2}],[1.32,'sibak',C],[1.62,'sibak'],[1.85,'tegap',C],[2.3,'tegap'],[2.55,'kacamata',C],[3.4,'kacamata']],pindah=[[0,-.7],[.75,0,'lurus']],hadap=[[0,22],[.8,26],[1.3,70]])
kam(29,(0,-.5,1.7,3.6,.02),(1.2,0,1.85,3.0,.02,'lurus'),(1.5,0,2.0,2.1,-.04,C),(2.3,0,2.0,2.05,-.03,'lurus'),(2.6,0,2.08,1.35,.02,C),(3.4,0,2.08,1.25,.02,'lurus')); bunyi(29,(1.28,'kibas',1))
e['adegan']=A
e['musik']={'bpm':84,'fase':[[0,.3],['@b',.55],['@c',.35],['@g',.5],['@i',.6],['@j',.45],['@m',.35],['@o',.25],['@p',.35],['@q:merah',.95],['@s',.6],['@t',.7],['@u',.85],['@v',1]]}
s=json.dumps(e,ensure_ascii=False,indent=1).replace('@i:difitnah','@n:difitnah'); open('/tmp/claude-0/s/171780634141/scratchpad/kk/contoh/serial_eps2_kai.json','w').write(s); print(len(A))
