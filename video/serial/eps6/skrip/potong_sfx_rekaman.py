import json,os,wave,numpy as np
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah/aset/sfx_ai'; SR=44100
w=wave.open(S+'/ref4/r.wav'); R=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)/32768
# nama: (mulai, lama, cari_awal)
C={'kirim_genggam':(43.76,.42,False),'kirim_cabut':(44.26,1.05,False),'kirim_ayun':(45.31,.45,False),'kirim_putar':(46.71,1.0,False),
'kirim_sarung':(49.41,.95,False),'kirim_dengung':(41.26,2.15,False),'kirim_petir':(33.8,1.8,False),'kirim_kelebat':(22.7,1.2,False),
'dahsyat_k_tebas':(76.02,1.0,True),'dahsyat_k_pamungkas':(55.45,1.0,True),'dahsyat_k_zirah':(56.95,1.05,True),'dahsyat_k_lantai':(67.86,.8,True),
'dahsyat_k_bata':(75.32,.7,True),'kirim_mendarat':(71.17,.5,True),'kirim_besi':(64.73,.7,True)}
K=json.load(open(M+'/katalog.json'))
for k,(t,d,cari) in C.items():
    i=int(t*SR)
    if cari:  # mulai tepat di serangan bunyi
        a=i-int(.1*SR); e=np.abs(R[a:i+int(.2*SR)]).max(1); i=a+max(0,int(np.argmax(e>e.max()*.3))-220)
    x=R[i:i+int(d*SR)].copy(); m=min(int(.12*SR),len(x)//3); x[-m:]*=np.linspace(1,0,m)[:,None]**1.5; x[:90]*=np.linspace(0,1,90)[:,None]; x*=.93/np.abs(x).max()
    o=wave.open(f'{M}/{k}.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype('<i2').tobytes()); o.close()
    e=np.convolve(x.mean(1)**2,np.ones(330)/330,'same'); K[k]=dict(arti='potongan rekaman kiriman',kelompok='gerak_benturan',lama=round(len(x)/SR,2),puncak=round(int(e.argmax())/SR,3),prompt=f'rekaman kiriman {i/SR:.2f}s')
    print(k,round(i/SR,2),K[k]['puncak'])
json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
