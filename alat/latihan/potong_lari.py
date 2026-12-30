import numpy as np, json, scipy.io.wavfile as w, shutil, os
from scipy.signal import find_peaks
M='../gabung/skill/kartun-kisah/aset/sfx_ai/'; os.system('ffmpeg -v error -y -i lari_user.mp3 -ac 2 -ar 44100 lari_st.wav'); sr,x=w.read('lari_st.wav'); x=x/32768.; m=x.mean(1); h=int(.002*sr)
e=np.array([np.sqrt(np.mean(m[i:i+h]**2)) for i in range(0,len(m)-h,h)]); p,_=find_peaks(20*np.log10(e+1e-6),distance=80,prominence=10)
C=[]
for q in p[1:-1]:
    pk=int(q*h); a=pk-int(.05*sr); seg=e[max(0,q-30):q+1]; on=q-30+int(np.argmax(seg>.12*e[q])); s=int(on*h)-int(.004*sr); L=int(.225*sr); y=x[s:s+L].copy()
    if len(y)<L: continue
    C.append((np.sqrt(np.mean(y**2)),s,y))
C.sort(key=lambda c:-c[0]); C=sorted(C[:8],key=lambda c:c[1])
k=json.load(open(M+'katalog.json')); kb=json.load(open('katalog_baru.json')); old=[abs(w.read(M+f'tapak_lari_{i}.wav')[1]/32768.).max() for i in range(1,5)]; print('puncak lama',old)
for i in range(1,5):
    if not os.path.exists(M+f'tapak_jalan_{i}.wav'): shutil.copy(M+f'tapak_lari_{i}.wav',M+f'tapak_jalan_{i}.wav'); k[f'tapak_jalan_{i}']={**k[f'tapak_lari_{i}'],'arti':'Tapak jalan di batu'}; kb[f'tapak_jalan_{i}']=k[f'tapak_jalan_{i}']
for i,(r,s,y) in enumerate(C,1):
    n=len(y); f=np.ones(n); a=int(.002*sr); f[:a]=np.linspace(0,1,a); b=int(.07*sr); f[-b:]=np.cos(np.linspace(0,np.pi/2,b))**2; y=y*f[:,None]; y*=.89/abs(y).max(); w.write(M+f'tapak_lari_{i}.wav',sr,(y*32767).astype(np.int16))
    pk=round(float(np.argmax(abs(y).max(1)))/sr,3); k[f'tapak_lari_{i}']=dict(arti='Tapak lari di jalan (rekaman asli)',kelompok='gerak_benturan',lama=.225,puncak=pk,sumber='Epidemic Sound: Footsteps, Human, Running, Street (berkas kiriman pengguna)'); kb[f'tapak_lari_{i}']=k[f'tapak_lari_{i}']; print(i,round(s/sr,2),pk)
json.dump(k,open(M+'katalog.json','w'),indent=1,ensure_ascii=False); json.dump(kb,open('katalog_baru.json','w'),indent=1,ensure_ascii=False)
