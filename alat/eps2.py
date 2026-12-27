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
e['adegan']=A
e['musik']={'bpm':84,'fase':[[0,.3],['@b',.55],['@c',.35],['@g',.5],['@i',.6],['@j',.45],['@m',.35],['@o',.25],['@p',.35],['@q:merah',.95],['@s',.6],['@t',.7],['@u',.85],['@v',1]]}
s=json.dumps(e,ensure_ascii=False,indent=1).replace('@i:difitnah','@n:difitnah'); open(base+'serial_eps2_kai.json','w').write(s); print(len(A))
