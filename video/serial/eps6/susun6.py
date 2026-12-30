"""Episode 6 'Semua Baik-Baik Saja': menyusun bidikan dari waktu VO."""
import json, math, sys, random, re
sys.path.insert(0,'/tmp/claude-0/s/171780634141/scratchpad/gabung/skill/kartun-kisah/scripts'); import suara, numpy as np
S='/tmp/claude-0/s/171780634141/scratchpad/eps6/'
exec(open(S+'tokoh6.py').read())
def buruh(n,gaya,w,w2,w3,ram,**o): tokoh[n]=dict(nama=n,unsur='angin',senjata=None,mata=o.pop('mata','#5a4a3a'),rambut=ram,gaya=gaya,badan=dict(jenis='mantel',w=w,w2=w2,w3=w3),rinci=1,gayaPenuh=1,polos=1,jelaga=1.3,jenisMata=o.pop('jm','sendu'),proporsi=dict(t=.97,kp=.93,l=o.pop('l',.94),d=.92,lg=.88,kk=1,pg=0,dd=0,ot=.3,ph=.2,**o.pop('pp',{})),**o)
PW=dict(bd=.9,fg=.9)
buruh('b1','buruhTempa','#4c4a50','#8c8272','#3a3638',dict(gaya='acak',w='#2c2624',t='#5a4c44',dahi=10),besar=1.03)
buruh('b2','buruhWanitaTempa','#6a5a5c','#4a4648','#7a6a52',dict(gaya='bob',w='#3a2c28',t='#6a5044',dahi=6),cewek=1,pp=PW,jm='lembut')
buruh('b3','buruhTempa','#5a4c3e','#7a7a78','#33302e',dict(gaya='gundul',w='#8a8680',t='#c0bcb4'),tua=1,l=1.0,besar=1.05)
buruh('b4','buruhWanitaTempa','#4e5a58','#5a4c44','#8a7a5c',dict(gaya='kuncir',w='#7a4a30',t='#b07a50',dahi=8),cewek=1,pp=PW,besar=.97)
buruh('b5','buruhTempa','#6a5640','#a09078','#3e3a3a',dict(gaya='jabrik',w='#4a3a30',t='#7a604c',dahi=8),besar=.84,jm='lembut')
buruh('b6','buruhPetTempa','#48505a','#8a8478','#33363c',dict(gaya='cepak',w='#5a5048',t='#8a7c70',dahi=14),besar=1.0)
buruh('b7','buruhWanitaTempa','#7a5a48','#46424a','#5e646a',dict(gaya='sanggulRendah',w='#5a5450',t='#908880',dahi=8,uban=.4),cewek=1,tua=1,pp=PW)
tokoh['kenshin'].setdefault('pedangPinggang',2)
# ---- suara ----
TL=json.load(open(S+'timeline_eps6.json')); raw=suara.baca(S+'vo_eps6.mp3'); rp=suara.rapikan(raw); SR=suara.SR
n30=int(.03*SR); en=np.sqrt(np.mean(raw[:len(raw)//n30*n30].reshape(-1,n30)**2,1)); amb=max(.12*np.percentile(en,95),2.5*np.percentile(en,5)); i0=np.flatnonzero(en>min(amb,.5*en.max()))[0]
OFF=.15-max(0,(i0-2)*n30)/SR; x=np.concatenate([np.zeros(int(.15*SR),np.float32),rp]); FPS=12; L12=int(SR/FPS)
E=np.array([np.sqrt(np.mean(x[i:i+L12]**2)) for i in range(0,len(x)-L12,L12)]); P95=np.percentile(E,95)
for r in TL: r['a']=round(r['mulai']+OFF,2); r['z']=round(r['selesai']+OFF,2)
BUKA=[r for r in TL if r['adegan'] in('kilas','buka')]; TU=[r for r in TL if r not in BUKA]
T=lambda i:TU[i]['a']; Z=lambda i:TU[i]['z']; DURASI=round(TL[-1]['z']+1.6,2)
def mulut(n):
    v=['0']*(int(DURASI*FPS)+24)
    for r in TL:
        if r['s']==n:
            for k in range(int(r['a']*FPS),min(len(E),int(r['z']*FPS)+1)): v[k]='2' if E[k]>.55*P95 else '1' if E[k]>.14*P95 else '0'
    return ''.join(v)
ORANG=('mika','otto','tabib','kenshin'); MULUT={n:mulut(n) for n in ORANG}
# ---- tempat: u = kanan layar, v = ke arah kamera ----
class Lok:
    def __init__(s,cx,cz,fx,fz): l=math.hypot(fx,fz); s.C=(cx,cz); s.F=(fx/l,fz/l); s.R=(s.F[1],-s.F[0])
    def w(s,u,v): return [round(s.C[0]+u*s.R[0]+v*s.F[0],3),round(s.C[1]+u*s.R[1]+v*s.F[1],3)]
    def a(s,p): p=math.radians(p); return round(math.degrees(math.atan2(math.sin(p)*s.R[0]+math.cos(p)*s.F[0],math.sin(p)*s.R[1]+math.cos(p)*s.F[1])),1)
PLZ=Lok(3,13,0,1)       # alun, istana pabrik di belakang
ROT=Lok(-24,-1.5,.15,1) # pojok istirahat di Jalan Barat, toko di belakang
ANT=Lok(-2.4,32,0,1)    # antrean dilihat dari ekornya, istana jauh di belakang
KEP=Lok(-2.4,32,0,-1)   # depan rumah tabib, antrean memanjang di belakang
SIS=Lok(-2.4,40,1,.25)  # menyamping, rumah barat di belakang
LOR=Lok(-30,46,1,0)     # lorong buntu, kamera di sisi mulut lorong
MUL=Lok(-30,46,-1,0)    # lorong, kamera di sisi buntu
RUA=Lok(-30,46,1,0)
def A(L,n,u,v,phi=0,laku=None,**k):
    a=dict(kerja='tegak',nama=k.pop('nama',n),tokoh=n,di=L.w(u,v),arah=L.a(phi),angin=k.pop('angin',-12),laku=laku or [[0,'tegak']],lari=k.pop('lari',0),**k)
    if n=='kenshin' and not k.get('sarung'): a.setdefault('alat','w_katana')
    a.pop('sarung',None); return a
def B(L,j,u,v,ar=0,isi=None,**k): return dict(jenis=j,di=L.w(u,v),arah=L.a(ar),**({'isi':isi} if isi else {}),**k)
def cam(L,p,h,ke,fov,t=0,mr=0):
    q=L.w(*p); k=dict(t=round(t,3),p=[q[0],0,q[1]],atas=h,fov=fov)
    if isinstance(ke,str): k.update(ke=ke,naik=1.25)
    else: e=L.w(ke[0],ke[2]); k.update(ke=[e[0],ke[1],e[1]],keTanah=1)
    if mr: k['miring']=mr
    return k
adegan=[]; KATALOG={k:v['puncak'] for k,v in json.load(open('/tmp/claude-0/s/171780634141/scratchpad/sfxv3/katalog_baru.json')).items()}; KATALOG.update({k:v['puncak'] for k,v in json.load(open('/tmp/claude-0/s/171780634141/scratchpad/sfxr/katalog_baru.json')).items()})
AMB=[]
KELABU=dict(gr=[1.04,.56,1,.55],grB=[.10,.13,.18],grT=[.95,.99,1.06]); DINGIN=dict(gr=[1.02,.66,1,.4],grB=[.08,.11,.18],grT=[.94,.98,1.08]); LAGA=dict(gr=[1.10,.80,1,.2],grB=[.10,.12,.22],grT=[.97,.99,1.06]); HANGAT=dict(gr=[1.10,1.0,1,.35],grB=[.05,.04,.03],grT=[1.10,1.02,.90])
RONA=[KELABU]; BATAS=[]
def D(t0,nama,jam,ak,L,kk,sfx=(),goyang=.12,**k):
    """kk = [(t,(u,v),tinggi,ke,fov,miring)...]; bunyi (t, nama, kuat) digeser supaya puncaknya jatuh di t"""
    k.setdefault('kabur',.25); k.setdefault('terang',1.0)
    if ak or any(q.get('jenis')=='antrean' for q in k.get('benda',[])): k.setdefault('sepi',[[round(L.C[0],1),round(L.C[1],1),11],[-30,46,24],[-2.4,30,9],[-2.4,44,9],[-2.4,58,9],[-2.4,74,10],[-2.4,92,12]])
    a=dict(mulai=round(t0,3),potong=1,sfx=[dict(t=round(max(0,t-KATALOG.get(n,0)),3),n='ai_'+n,g=g) for t,n,g in sfx],gr=dict(k.pop('rona',None) or RONA[0]),
      drone=dict(nama=f'{len(adegan)+1:02d}_{nama}',wilayah='tempa',jam=jam,kupu=0,burung=k.pop('burung',0),alam=0,partikel=0,gerakAnime=1,aktor=[a for a in ak if a],kamera=dict(goyang=goyang,rendah=.08,kunci=[cam(L,q[1],q[2],q[3],q[4],q[0],q[5] if len(q)>5 else 0) for q in kk]),**k))
    adegan.append(a); return a
def lampu(L,u,y,v,w='#ff9a60',k=.3): q=L.w(u,v); return dict(di=[q[0],y,q[1]],w=w,k=k,kedip=.06,tanah=1)
def kabut(L,u,v,y=.5,luas=(6,.8,3),n=46,w='#8a9098',al=.12,uk=(1.0,2.8),**k): return dict(jenis='asap',di=L.w(u,v),naik=y,luas=list(luas),n=n,umur=5,laju=[.35,.05,0],sebar=.2,ukur=list(uk),warna=w,alfa=al,**k)
def cerobong(n=60,al=.30,w='#4a484e',**k): return [dict(jenis='asap',di=[x,z],y=y,luas=[.8,.3,.8],n=n,umur=8,laju=[2.4,2.7,.3],sebar=.9,ukur=[1.2,8],warna=w,alfa=al,**k) for x,z,y in CEROB]
CEROB=[(-11.4,-37,23),(-8,-31,20),(11.4,-37,23),(8,-31,20)]
def bara(L,u,v,y=1,n=40,luas=(2.5,1,1.5),**k): return dict(jenis='percik',di=L.w(u,v),naik=y,luas=list(luas),n=n,umur=2.4,laju=[.25,.7,0],sebar=.4,ukur=[.006,.016],warna='#ff9a3a',alfa=.9,terang=2.2,**k)
def percik(L,u,v,y,t,n=110,w='#ffd08a',l=.14,seb=3.0,lama=.5): return dict(jenis='percik',di=L.w(u,v),naik=y,luas=[.05,.05,.05],n=n,umur=lama,laju=[0,.6,0],sebar=seb,ukur=[.003,.011],warna=w,alfa=.95,terang=2.6,mulai=round(t,3),henti=round(t+l,3),berat=4)
def debu(L,u,v,t,l=.15,n=60,seb=1.1,uk=(.15,.6),al=.4,luas=(.35,.05,.35)): return dict(jenis='asap',di=L.w(u,v),naik=.05,luas=list(luas),n=n,umur=.9,laju=[0,.5,0],sebar=seb,ukur=list(uk),warna='#8a8480',alfa=al,mulai=round(t,3),henti=round(t+l,3))
lurus=lambda v,d,s=0:[[0,s],[round(d+.6,3),round(s+v*(d+.6),3),'lurus']]
SED={'senyum':-.8,'alis':-.6}; HGT={'senyum':.8,'alis':-.1}
def lk(p,**o): return [[0,p,'lembut',o]]
# pose khusus
ROTI={'hx':-4,'hy':47,'cd':.12,'kp':-.10,'kl':[33,0],'kr':[37,0],'lurus':.6,'tl':[26,60],'tr':[34,72],'alis':-.4,'senyum':-.1,'mata':.95}
DDK={'hx':-4,'hy':47,'cd':.24,'kp':-.28,'kl':[33,0],'kr':[37,0],'lurus':.6,'tl':[27,59],'tr':[28,59],'alis':-.7,'senyum':-.9,'mata':.8}
BENGKEL={'hx':0,'hy':78,'cd':.22,'kp':-.04,'kl':[-20,0],'kr':[18,0],'tl':[40,92],'tr':[44,104],'alis':.5,'senyum':.1,'jl':'kepal'}
JLN={'hx':0,'hy':84,'cd':.05,'kl':[-4,0],'kr':[5,0],'tl':[-6,18],'tr':[4,20],'alis':.3,'jl':'lemas','jr':'lemas'}
SIAP={'hx':-4,'hy':74,'cd':.16,'mr':-.08,'pd':.28,'kl':[-28,0],'kr':[24,0],'tl':[4,96],'tr':[38,112],'kp':.04,'alis':.8,'jl':'kepal','jr':'kepal'}
GAGANG={'tl':[4,91],'zl':17,'jl':'genggam','el':[-.8,-.2,.5,.6]}
exec(open(S+'adegan_a.py').read()); exec(open(S+'adegan_b.py').read())
# ---- rakit ----
adegan.sort(key=lambda a:a['mulai'])
for t,n,g in AMB: a=[q for q in adegan if q['mulai']<=t+1e-6][-1]; a.setdefault('sfx',[]).append(dict(t=round(t-a['mulai'],3),n='ai_'+n,g=g))
DIRI=dict(hy=86.5,kl=[-6,0],kr=[8,0],lurus=.5)
for a in adegan:
    if a.get('eps5') or a.get('gr')==LAGA: continue
    for w in a['drone']['aktor']:
        if w.get('pindah') or w.get('jalur') or w.get('siluet') or w.get('alat')=='w_palu' or 'mika_mem' in a['drone']['nama']: continue
        w['laku']=[[k[0],k[1],k[2] if len(k)>2 else 'lembut',{**(k[3] if len(k)>3 else {}),**DIRI}] if k[1] in ('tegak','lesu','tegap','dengar','geleng','tengadah','kaget') else [k[0],{**k[1],**DIRI},*k[2:]] if isinstance(k[1],dict) and 79<k[1].get('hy',84)<86.4 and k[1].get('kl',[0,0])[1]==0 else k for k in w.get('laku') or [[0,'tegak']]]
KG=0
for i,a in enumerate(adegan):
    if a.get('gr') is LAGA or a.get('gr')==LAGA: continue
    for w in a['drone']['aktor']:
        for k in w.get('laku') or []:
            if k[0]>.15 and len(k)>2 and k[2]=='lembut' and a['mulai']+k[0]-KG>.8: KG=a['mulai']+k[0]; a.setdefault('sfx',[]).append(dict(t=round(max(0,k[0]-.1),3),n='ai_kain_gesek',g=.30))
for i,a in enumerate(adegan):
    d=a['drone']; t0=a['mulai']; d['nama']=f"{i+1:02d}_"+re.sub(r'^\d+_','',d['nama']); J=[]
    if a.pop('eps5',0): continue
    for w in d['aktor']:
        n=w.get('tokoh'); w.setdefault('di',w.get('jalur',[None])[0])
        if n in MULUT and w.pop('diam',0)==0:
            v=MULUT[n]; e=(adegan[i+1]['mulai'] if i+1<len(adegan) else DURASI)
            if any(r['s']==n and r['a']<e-.05 and r['z']>t0+.05 for r in TL): w['bicara']=dict(v=v,t0=round(-t0,3),fps=FPS)
        w.pop('diam',0)
        if not any(q in a['drone']['nama'] for q in ('mika_kaget','kejar_','lompat_','jalan_buntu','menerjang','_tahan','_lenyap','_mendarat','hindar_')): w.setdefault('raut','tenang')
        for k in d['kamera']['kunci']:
            for u in (.2,.5,.8,1.0,1.1): J.append([round(k['p'][0]+(w['di'][0]-k['p'][0])*u,2),round(k['p'][2]+(w['di'][1]-k['p'][2])*u,2),.8])
    d['tanpaRumput']=d.get('tanpaRumput',[])+J
nas=[dict(id=f'n{i}',teks=r['teks'],jeda=.25) for i,r in enumerate(TL)]
ep=dict(nama='eps6',gaya='sinema',fps=60,durasi=DURASI,gayaSubtitle=dict(y=.845,ukuran=56),
  musik=dict(bpm=88,fase=[[0,.18],[BUKA[2]['a']-.3,.5],[T(1),.35],[T(2),.2],[T(5),.3],[T(10),.42],[T(12),.5],[T(15),.22],[T(20),.14],[T(22),.7],[T(23),.95],[T(24),.45],[T(27),.35],[Z(27),.12],[Z(27)+2.0,.75],[Z(27)+6.2,.15],[T(28)-3.0,.9],[T(29),.25],[T(31),.4],[T(32),.6],[T(33),.35]]),musikDb=-21,
  sfxDb=-5,sfxAI=1,gelegar=.6,hidup=1,lincah=1,modern=1,mantap=.8,kaburGerak=1,lebur=.2,jumlahCek=60,tokoh=tokoh,naskah=nas,adegan=adegan)
json.dump(ep,open(S+'eps6.json','w'),ensure_ascii=False,indent=1)
B_=[]
for i,a in enumerate(adegan):
    dur=(adegan[i+1]['mulai'] if i+1<len(adegan) else DURASI)-a['mulai']; q=LIHAT.get(re.sub(r'^\d+_','',a['drone']['nama']),[.2,.85]); B_.append({**a['drone'],'fps':60,'dur':round(dur+.3,2),'lihat':[round(dur*u,3) for u in q]}); a['_d']=dur
json.dump(dict(tokoh=tokoh,bidikan=B_),open(S+'lihat6.json','w'),ensure_ascii=False)
json.dump({b['nama']:a['gr'] for a,b in zip(adegan,B_)},open(S+'rona6.json','w'))
json.dump(ep,open(S+'eps6.json','w'),ensure_ascii=False,indent=1) if 0 else None
print(len(adegan),'bidikan',DURASI,'dtk'); print(' '.join(f"{a['drone']['nama']}@{a['mulai']:.1f}({a['_d']:.1f})" for a in adegan))
