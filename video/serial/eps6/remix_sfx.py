import sys,os,json
from pathlib import Path
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah'; K=json.load(open(M+'/aset/sfx_ai/katalog.json'))
T={'zirah_derit':('tajam_derit',.7),'zirah_langkah_a':('tajam_langkah_a',.9),'zirah_langkah_b':('tajam_langkah_b',.9),'mendarat_kuat':('kirim_mendarat',0.7),'uap_desis':('tajam_uap',.55),'lompat':('tajam_lompat',.9),'peti_goyang':('tajam_peti',.8),'seret_kaki':('tajam_seret',.75),'hantam_bata':('dahsyat_k_bata',0.95),'jubah_kibas':('tajam_jubah',.6),'hantam_lantai':('dahsyat_k_lantai',1.05),'renyah_1':('tajam_remuk',.5),'renyah_2':('tajam_remuk',.6),'renyah_3':('tajam_remuk',.8),'renyah_4':('tajam_remuk',.4),'dentam':('tajam_dentam',.8),'kelebat_petir':('kirim_kelebat',0.55),'genggam_pedang':('kirim_genggam',1.0),'cabut_pedang':('kirim_cabut',1.35),'petir_bilah':('kirim_petir',0.75),'wus_cambuk':('kirim_ayun',1.1),'hindar_a':('kirim_ayun',0.9),'hindar_b':('kirim_ayun',0.85),'tapak_geser':('tajam_geser',.55),'besi_jatuh':('kirim_besi',0.6),'lesat':('tajam_lompat',.8),'tebas_kilat':('dahsyat_k_tebas',1.25),'hantam_pamungkas':('dahsyat_k_pamungkas',1.1),'zirah_belah':('dahsyat_k_zirah',1.0),'sarung_masuk':('kirim_sarung',1.3)}
# disisipkan ke remix.py: waktu tepat per gerakan + bunyi zirah mengecil sesuai jarak penjaga ke kamera
import json,wave,math,numpy as np
from scipy.signal import butter,sosfiltfilt
S=os.environ['S']; SF=S+'/gabung/skill/kartun-kisah/aset/sfx_ai'; A=json.load(open(S+'/eps6/film3/eps6_siap.json'))['adegan']
def serang(n):   # detik saat bunyi mulai "menghantam"
    w=wave.open(f'{SF}/{n}.wav'); x=np.abs(np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels())).max(1); return int(np.argmax(x>x.max()*.5))/w.getframerate()
def jarak(t):   # jarak penjaga ke kamera pada detik t
    for a in reversed(A):
        if float(a['mulai'])<=t+.001: break
    d=a.get('drone') or {}; g=[q for q in d.get('aktor',[]) if q['nama']=='penjaga']
    if not g: return None
    g=g[0]; u=t-float(a['mulai']); p=g.get('pindah') or [[0,0]]; s=np.interp(u,[q[0] for q in p],[q[1] for q in p]); r=math.radians(g.get('arah',0))
    gx,gz=g['di'][0]+s*math.sin(r),g['di'][1]+s*math.cos(r); k=d['kamera']['kunci']
    cx,cz=[float(np.interp(u,[q['t'] for q in k],[q['p'][i] for q in k])) for i in (0,2)]
    return math.hypot(gx-cx,gz-cz)
def jauh(n):   # versi teredam untuk sumber yang jauh
    w=wave.open(f'{SF}/{n}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(float)
    y=sosfiltfilt(butter(2,2200,'low',fs=w.getframerate(),output='sos'),x,axis=0); o=wave.open(f'{SF}/{n}_j.wav','wb'); o.setparams(w.getparams()); o.writeframes(np.clip(y,-32767,32767).astype('<i2').tobytes()); o.close()
    K=json.load(open(SF+'/katalog.json')); K[n+'_j']=dict(K[n],arti=K[n]['arti'][:40]+' (jauh)'); json.dump(K,open(SF+'/katalog.json','w'),indent=1,ensure_ascii=False)
ZIRAH=('tajam_derit','tajam_langkah_a','tajam_langkah_b','tajam_uap','tajam_dentam')
for n in ZIRAH+('kirim_mendarat',): jauh(n)
# (bunyi lama, kira-kira detiknya): (detik gerakan di gambar, patokan 'serang' atau 'puncak')
TEPAT={('cabut_pedang',125.5):(125.76,'puncak'),('wus_cambuk',127.2):(127.18,'puncak'),('wus_cambuk',128.4):(128.42,'puncak'),('wus_cambuk',129.8):(129.74,'puncak'),
('hantam_lantai',129.9):(129.9,'serang'),('tebas_kilat',134.1):(134.12,'serang'),('hantam_pamungkas',135.5):(135.66,'serang'),('zirah_belah',135.5):(135.68,'serang'),('renyah_3',135.6):(135.7,'serang'),
('kelebat_petir',133.7):(133.76,'serang'),('sarung_masuk',137.6):(137.76,'puncak')}

def langkah_besi(sfx):
    """Langkah penjaga dihitung dari rumus gerak mesin: lari menapak tiap 1,3 m, jalan tiap 0,55 m."""
    out=[]; k=0; catat=[]
    for a in A:
        t0=float(a['mulai']); d=a.get('drone') or {}
        g=[q for q in d.get('aktor',[]) if q['nama']=='penjaga' and q.get('pindah')]
        if not (100<t0<133) or not g: continue
        p=g[0]['pindah']; u=np.arange(0,d['dur'],1/240); x=np.interp(u,[q[0] for q in p],[q[1] for q in p]); s=np.concatenate([[0],np.cumsum(np.abs(np.diff(x)))])
        v=abs(p[-1][1]-p[0][1])/max(.01,p[-1][0]-p[0][0])
        if any(len(q)>2 and q[2]=='cepat' for q in p) and d['dur']<1.2: T_=[.34]          # terjang: satu hentakan saat mendarat
        else:
            awal,jarak_=(1.3,1.3) if v>1.8 else (.275,.55)
            T_=[float(u[np.argmax(s>=m)]) for m in np.arange(awal,s[-1],jarak_)]
        for q in T_: out.append(t0+q)
        catat.append((round(t0,1),'lari' if v>1.8 else 'jalan',[round(t0+q,2) for q in T_]))
    print('langkah',catat); return out
def ganti(sfx):
    zt=[t for t,nm,g in sfx if 'zirah_' in nm]
    out=[]; n=0; log=[]
    buang=('zirah_derit','zirah_langkah_a','zirah_langkah_b','uap_desis','dentam','petir_bilah','kelebat_petir')
    penjaga=lambda t: any(x-.6<t<x+.6 for x in zt)
    lama=[(t,nm[3:] if nm.startswith('ai_') else nm) for t,nm,g in sfx]
    sfx=[(t,nm,g) for (t,nm,g),(tt,b) in zip(sfx,lama) if not (100.7<t<138.8 and (b in buang or (b=='mendarat_kuat' and (t<101.9 or 109<t<110.6 or 132.4<t<132.8))))]
    tapak=[(t,.4 if t>111.1 else 1.0) for t in langkah_besi(sfx)]+[(t,.3) for t in (105.9,106.3,107.3,108.9)]   # penjaga di luar layar: samar
    for i,(t,k) in enumerate(sorted(tapak)):
        d=jarak(t); f=1.0 if d is None else max(.16,min(1.15,(3.6/d)**1.2)); suf='_j' if (k<1 or (d or 0)>6) else ''
        out.append((round(t-serang(f'besi_langkah{i%4}'),3),f'ai_besi_langkah{i%4}{suf}',round(1.1*f*k,3)))
    out.append((133.1,'ai_kirim_petir_muat',.8)); out.append((round(133.83-serang('dahsyat_petir_sambar'),3),'ai_dahsyat_petir_sambar',1.3))
    for t,nm,g in sorted(sfx):
        b=nm[3:] if nm.startswith('ai_') else nm
        if not (100.7<t<138.8 and b in T): out.append((t,nm,g)); continue
        baru,gg=T[b]
        if 136.5<=t<138.0:
            if b=='wus_cambuk': baru,gg=('kirim_putar',.6) if t<136.7 else ('kirim_ayun',.4)
            if b=='cabut_pedang': baru,gg='kirim_ayun',.35
            if b=='kelebat_petir': gg=.2
        elif b=='kelebat_petir': gg=1.1 if 133<t<134 else .3
        elif b=='genggam_pedang' and 133<t<134: gg=.8
        if 114.5<t<121.7: gg*=.5
        if 136.4<t<138.3: gg*=.6
        K=json.load(open(SF+'/katalog.json'))
        hit=[v for (bb,tt),v in TEPAT.items() if bb==b and abs(tt-t)<.08]
        if hit: w,cara=hit[0]; w-=serang(baru) if cara=='serang' else K[baru]['puncak']
        else: w=t+(min(.12,serang(b)) if os.path.exists(f'{SF}/{b}.wav') else 0)-serang(baru)
        if baru in ZIRAH or (baru=='kirim_mendarat' and jarak(t) is not None and b=='mendarat_kuat' and any(abs(x-t)<.6 for x in zt)):
            d=jarak(t); f=.35 if d is None else max(.16,min(1.15,(3.6/d)**1.2)); gg*=f; log.append((round(t,1),baru[6:],None if d is None else round(d,1),round(f,2)))
            if d is None or d>6: baru+='_j'
        out.append((round(max(0,w),3),'ai_'+baru,gg)); n+=1
    # momen Mika lompat - buntu: bunyi sepatu wajar, tanpa logam
    out=[(t,n,g) for t,n,g in out if not (105.8<t<109.2 and any(k in n for k in ('besi_langkah','tajam_lompat','tajam_peti','kirim_mendarat','tajam_seret','dahsyat_k_bata','tajam_jubah')))]
    out+=[(round(w-serang(n),3),'ai_'+n,g) for n,w,g in (('mika_lompat',106.35,.75),('mika_darat',106.9,.9),('mika_seret',108.02,.8),('mika_balik',108.52,.55))]
    out.append((123.6,'ai_kirim_dengung',.55)); print('diganti',n); print('zirah (detik,bunyi,jarak m,kekuatan):',log); return out
    

def LAGU(asli):   # musik ElevenLabs menggantikan musik bawaan, dengan tingkat keras yang sama
    T_=np.load(S+'/musik/lagu.npy')[:len(asli)].astype(np.float32); T_=np.pad(T_,((0,len(asli)-len(T_)),(0,0))).astype(np.float32)
    keras=lambda x: float(np.sqrt((np.asarray(x)**2).mean()))
    k=keras(asli)/keras(T_)*1.6; print('musik diganti, penguatan %.2f'%k); return T_*k
src=Path(M+'/scripts/buat.py').read_text().split('# 4. gambar')[0]
kunci='ep["subtitle"] = sub; J ='; assert kunci in src
src=src.replace(kunci,'sfx = ganti(sfx)\n'+kunci)
sys.argv=['buat.py',S+'/eps6/eps6.json','--out',S+'/eps6/film3','--rekaman',S+'/eps6/vo_eps6.mp3']
assert '; mix = bunyi.campur(' in src
src=src.replace('; mix = bunyi.campur(', '; mus = LAGU(mus); mix = bunyi.campur(').replace('# 3. audio + subtitle', '# 3. audio + subtitle\nep["durasi"] = 174.133')
exec(compile(src,M+'/scripts/buat.py','exec'),{'__file__':M+'/scripts/buat.py','__name__':'__main__','ganti':ganti,'LAGU':LAGU})
