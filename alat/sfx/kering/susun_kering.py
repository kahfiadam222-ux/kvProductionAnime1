# Susun bahan kering jadi 40 bunyi. Lapisan: (bahan, laju, kuat, puncak di detik ke-, sisa sesudah puncak)
import subprocess,wave,json,os,sys,numpy as np; from functools import lru_cache; from scipy.signal import butter,sosfiltfilt,resample
from daftar_kering import B
SR=44100; os.makedirs('wav',exist_ok=True)
fil=lambda x,a,b:sosfiltfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
amp=lambda x,w=220:np.sqrt(np.convolve(x**2,np.ones(w)/w,'same'))
@lru_cache(None)
def baca(k):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'mp3/{k}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float); return fil(x,35,17000)
def lapis(k,laju,sisa,masuk):
    x=baca(k); x=resample(x,int(len(x)/laju)) if laju!=1 else x; e=amp(x); p=int(e.argmax()); a=max(0,p-int(masuk*SR)); y=x[a:p+int(sisa*SR)].copy(); p-=a
    u=(np.arange(len(y))-p)/SR; y*=np.where(u<0,np.clip((u+masuk)/max(masuk*.8,.002),0,1)**1.5 if p>200 else 1,np.clip((sisa-u)/(sisa*.75),0,1)**1.3); y/=np.abs(y).max()
    if k[:3]=='bas': y=fil(np.tanh(y*6),70,2500); y*=.5/np.abs(y).max()  # bas diberi harmonik supaya terdengar di HP
    return (y if k[:3]=='bas' else fil(y,75,17000)),p
def rakit(L,peras=1.8):
    n=int(max(t+s for _,_,_,t,s,*_ in L)*SR)+2000; o=np.zeros((n,2)); 
    for k,laju,g,t,s,*m in L:
        y,p=lapis(k,laju,s,m[0] if m else .004); i=int(t*SR)-p
        if i<0: y=y[-i:]; i=0
        pan=m[1] if len(m)>1 else 0; o[i:i+len(y),0]+=y*g*(1-pan); o[i:i+len(y),1]+=y*g*(1+pan)
    o=np.tanh(o/np.abs(o).max()*peras)/np.tanh(peras); e=amp(o.mean(1)); j=len(e)-int(np.argmax(e[::-1]>e.max()*.008)); o=o[:j]; f=min(300,len(o)//4); o[-f:]*=np.linspace(1,0,f)[:,None]; o[:20]*=np.linspace(0,1,20)[:,None]; return o/np.abs(o).max()*.89
B_=lambda g=1,l=1,s=.13:('bas_1',l,g,.012,s); T_=lambda g=1,l=.62,s=.09:('tapak_kayu_1',l,g,.012,s)
R=dict(
 tapak_lari_1=[('tapak_batu_0',1,1,.01,.06),('tapak_kayu_1',.9,.5,.01,.04)],
 tapak_lari_2=[('tapak_batu_2',.92,1,.01,.06),('tapak_batu_5',1,.35,.01,.04)],
 tapak_lari_3=[('tapak_batu_4',.88,1,.01,.06),('remuk_2',1.2,.35,.015,.06)],
 tapak_lari_4=[('tapak_batu_5',.85,1,.01,.06),('tapak_kayu_1',.8,.55,.01,.04)],
 langkah_kayu=[('tapak_kayu_1',1,1,.01,.09),('tapak_kayu_0',1,.9,.5,.09),('tapak_kayu_1',.94,.95,1.0,.09),('tapak_kayu_0',1.05,.85,1.5,.09)],
 lompat=[('tapak_batu_0',.8,.8,.01,.05),T_(.6),('jet_3',1.15,.8,.09,.17,.07),('kain_3',1,.4,.12,.1,.03)],
 mendarat_kuat=[('batu_0',.8,1,.012,.12),T_(1,.5,.12),B_(.9),('krak_3',.7,.6,.01,.04),('puing_0',1,.3,.1,.25)],
 seret_kaki=[('seret_1',1,1,.06,.42,.05),('puing_1',1,.2,.2,.25)],
 jubah_kibas=[('kain_3',.9,1,.04,.1,.03),('kain_2',1,.7,.17,.09,.03),('kain_0',1.1,.45,.29,.1,.03)],
 wus_lembut=[('desing_0',1,.8,.09,.12,.08),('bisik_2',1,.4,.1,.12,.08)],
 wus_cambuk=[('desing_5',1.1,1,.05,.07,.05,-.3),('cambuk_3',1.2,.45,.08,.04),('desing_4',1.2,.7,.09,.07,.05,.3)],
 lesat=[('ledak_1',1.2,.6,.012,.06),('jet_1',1,1,.05,.2,.04,-.2),('desing_1',1,.8,.13,.1,.06,.3),T_(.5)],
 balik_cepat=[('jet_2',.8,.6,.24,.02,.23),('bisik_3',1,.4,.24,.01,.22),('cambuk_3',1,1,.25,.05),T_(0.001)],
 kelebat_lenyap=[('jet_0',1.3,.8,.02,.1),('cambuk_3',1.3,.8,.09,.04)],
 kelebat_muncul=[('cambuk_3',1,1,.012,.05),('jet_3',1.3,.7,.04,.13,.03),T_(.5)],
 kelebat_petir=[('zap_1',1,1,.012,.14),('cambuk_3',1,.7,.012,.05),('desing_4',1.1,.6,.09,.1,.06),('zap_3',1.2,.5,.16,.09)],
 kelebat_kaca=[('kaca_0',1,1,.012,.06),('desing_3',1.2,.7,.05,.1,.03),('kaca_2',1.2,.6,.12,.06),('kaca_2',1.45,.4,.17,.06)],
 kelebat_bayang=[('bisik_2',.8,.7,.07,.12,.06,-.35),('desing_berat_2',1,.9,.09,.1,.06),('bisik_3',.75,.6,.17,.12,.05,.35)],
 tonjok=[('tampar_0',1,1,.012,.07),T_(.9),B_(.6,1.1,.09)],
 tendang=[('tampar_3',.85,1,.012,.1),('cambuk_3',.9,.6,.01,.05),T_(1,.52,.11),B_(.9),('krak_4',.8,.5,.02,.04)],
 uppercut=[('tampar_2',.9,1,.012,.08),('krak_0',.75,.6,.01,.04),B_(.8),T_(.8),('jet_3',1.2,.45,.09,.14,.06)],
 pukul_tajam_1=[('tampar_0',1.12,1,.012,.06),('krak_1',.9,.5,.01,.03),T_(.8,.7)],
 pukul_tajam_2=[('cambuk_3',.8,.9,.012,.06),('tampar_2',1,.9,.012,.08),B_(.8),T_(.7)],
 pukul_tajam_3=[('tampar_3',1,1,.012,.08),('krak_3',.7,.8,.014,.05),T_(1,.55,.1)],
 terpental=[('jet_1',.9,.7,.05,.2,.04),('guling_0',1,1,.3,.12),('batu_0',.9,.6,.3,.08),T_(0.001),('guling_2',1,.8,.52,.12),('seret_2',1,.5,.7,.25,.08)],
 renyah_1=[('krak_0',.6,1,.012,.05),('batu_0',1.1,.8,.012,.08),('krak_5',.8,.5,.05,.04)],
 renyah_2=[('krak_3',.6,1,.012,.05),('krak_1',.7,.8,.045,.05),('remuk_1',.9,.9,.06,.12),('krak_4',.7,.6,.1,.05)],
 renyah_3=[('kaca_0',.6,.8,.012,.06),('krak_5',.5,1,.012,.06),T_(.7)],
 renyah_4=[('remuk_0',.85,1,.02,.12),('batu_0',.9,.9,.012,.08),('puing_0',1,.4,.1,.16)],
 dentam=[('ledak_1',.8,1,.012,.09),('ledak_0',.6,.9,.012,.12),B_(1,.9,.2),T_(1,.45,.14),('cambuk_3',.8,.6,.01,.05)],
 boom_1=[('ledak_2',.7,1,.012,.14),('ledak_0',.55,1,.012,.16),B_(1,.85,.24),('batu_0',.7,.6,.02,.12)],
 boom_2=[('ledak_4',.65,1,.012,.14),B_(1,.8,.24),T_(1,.4,.16),('krak_0',.6,.5,.01,.04)],
 boom_3=[('batu_0',.6,1,.012,.16),('ledak_1',.65,.9,.012,.12),B_(1,.85,.22),('remuk_0',.8,.6,.09,.14),('puing_2',1,.35,.18,.3)],
 boom_4=[('zap_1',.75,1,.012,.18),('ledak_1',.6,1,.012,.12),B_(.9,.9,.22),('zap_4',.9,.6,.14,.14)],
 dahsyat_1=[('ledak_1',.6,1,.012,.14),('ledak_4',.5,1,.012,.18),('ledak_2',.6,.8,.13,.16),B_(1,.75,.3),T_(1,.36,.18),('batu_0',.6,.7,.13,.16),('zap_1',.7,.5,.03,.16),('puing_1',1,.35,.3,.35)],
 dahsyat_2=[('batu_0',.5,1,.012,.18),('ledak_2',.55,1,.012,.16),B_(1,.75,.3),('batu_1',.8,.7,.12,.14),('remuk_2',.7,.8,.2,.2),('krak_3',.5,.6,.15,.06),('puing_0',1,.4,.33,.35)],
 hantam_pamungkas=[('tampar_3',.7,.8,.012,.1),('ledak_1',.65,1,.012,.14),('ledak_0',.5,.9,.012,.18),B_(1,.8,.28),T_(1,.4,.16),('cambuk_3',.7,.6,.01,.06),('jet_2',.8,.45,.16,.2,.1)],
 gelombang_kejut=[('ledak_2',.7,1,.012,.12),B_(.8,.85,.2),('jet_1',.7,.8,.07,.3,.05,-.2),('desing_berat_0',.8,.5,.16,.14,.08,.3)],
 hentak_judul=[('ledak_4',.6,.9,.012,.13),T_(1,.42,.16),B_(1,.85,.22),('kaca_1',.5,.35,.014,.12)],
)
R['lari_tanah']=[(q[0],q[1],q[2],q[3]+i*.25,q[4]) for i in range(8) for q in R[f'tapak_lari_{i%4+1}']]
nama={"tapak_lari_1": "Satu tapak lari di batu", "tapak_lari_2": "Satu tapak lari di batu", "tapak_lari_3": "Satu tapak lari di tanah", "tapak_lari_4": "Satu tapak lari di tanah", "lari_tanah": "Lari cepat beruntun", "langkah_kayu": "Langkah di lantai kayu", "lompat": "Lompatan kuat", "mendarat_kuat": "Mendarat keras", "seret_kaki": "Kaki terseret mengerem", "jubah_kibas": "Jubah berkibar", "wus_lembut": "Desing halus", "wus_cambuk": "Desing sangat cepat", "lesat": "Melesat dalam sekejap", "balik_cepat": "Waktu kembali cepat", "kelebat_lenyap": "Lenyap seketika", "kelebat_muncul": "Muncul di titik lain", "kelebat_petir": "Pindah sekejap dengan petir", "kelebat_kaca": "Pindah lewat cermin", "kelebat_bayang": "Pindah lewat bayangan", "tonjok": "Pukulan tinju padat", "tendang": "Tendangan mengenai badan", "uppercut": "Pukulan ke atas", "pukul_tajam_1": "Pukulan tajam padat", "pukul_tajam_2": "Pukulan tajam meledak", "pukul_tajam_3": "Tendangan tajam", "terpental": "Badan terpental dan jatuh", "renyah_1": "Retak renyah tajam", "renyah_2": "Retak renyah berlapis", "renyah_3": "Patahan keras", "renyah_4": "Kerikil remuk", "dentam": "Dentuman benturan", "boom_1": "Dentuman menggelegar", "boom_2": "Dentuman meriam", "boom_3": "Dentuman tanah", "boom_4": "Dentuman petir", "dahsyat_1": "Ledakan pamungkas", "dahsyat_2": "Hantaman tanah hancur", "hantam_pamungkas": "Hantaman pamungkas", "gelombang_kejut": "Gelombang kejut meluas", "hentak_judul": "Judul muncul"}; assert set(nama)==set(R),set(nama)^set(R); teks={k:p for k,_,_,p in B}; kat={}
for k in nama:
    if k in('balik_cepat','terpental'): R[k]=[q for q in R[k] if q[2]>.01]
    o=rakit(R[k]); w=wave.open(f'wav/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
    x=o.mean(1); e=amp(x,441); p=int(e.argmax()); P=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/SR); t=P.sum(); z=np.nonzero(e>e.max()*.1)[0][-1]/SR
    kat[k]=dict(arti=nama[k],kelompok='',lama=round(len(x)/SR,2),puncak=round(p/SR,3),prompt=' + '.join(dict.fromkeys(teks[q[0].rsplit('_',1)[0]].split(', completely dry')[0] for q in R[k])))
    print(f"{k:17s} {len(x)/SR:4.2f}s puncak {p/SR:.2f} padam(-20dB) {z:.2f} rendah {P[f<150].sum()/t*100:3.0f}% tengah {P[(f>=150)&(f<2000)].sum()/t*100:3.0f}% tajam {P[f>=2000].sum()/t*100:3.0f}%")
json.dump(kat,open('katalog_baru.json','w'),indent=1,ensure_ascii=False)
