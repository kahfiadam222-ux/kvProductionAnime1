"""Potong rekaman per pemeran menjadi baris, lalu susun menurut naskah. Keluaran: vo_eps8.wav, timeline_eps8.json, jangkar8.json."""
import json,subprocess,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); U=D+'/..'; SR=44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
# (akhir kata terakhir, awal kata berikutnya) di tiap jeda antarbaris, dari cap waktu rekaman
BATAS=dict(narator=[(4.52,5.28)],
 kai=[(4.44,5.12),(7.88,8.56),(11.58,12.19),(15.08,15.52),(18.09,18.24),(20.81,20.88),(22.33,22.40),(24.81,24.88),(27.93,28.0)],
 mika=[(2.2,2.8),(5.33,5.84)],kenshin=[(.76,1.5),(2.68,3.44)],lotteibu=[(3.32,4.07),(7.69,8.32)],kyui=[(3.37,3.92),(6.52,7.25),(7.74,8.24)],
 ayah=[(.96,1.39),(7.5,8.08),(11.07,12.1),(13.92,14.45)],kroll=[(.6,1.36),(2.32,3.07),(3.84,5.04)],pembeli=[(3.12,3.52),(6.88,7.36)])
def rms(x): return float(np.sqrt(np.mean(x**2)+1e-12))
Q={}
for k,B in BATAS.items():
    a=load(f'{U}/suara/{k}.mp3'); hop=int(.01*SR); env=np.array([rms(a[i:i+hop]) for i in range(0,len(a),hop)]); cut=[0]
    for e_,s_ in B:
        lo=max(0,int((e_-.25)*100)); hi=int((s_+.06)*100); e=env[lo:hi]; q=np.where(e<=e.min()*1.5+1e-4)[0]; cut.append(lo+int(q[len(q)//2]))
    cut.append(len(env)); L=[]
    for i in range(len(cut)-1):
        v=np.where(env[cut[i]:cut[i+1]]>.006)[0]; x=a[cut[i]*hop:cut[i+1]*hop]; x=x[max(0,v[0]-3)*hop:(v[-1]+12)*hop].copy()
        f=int(.008*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); L.append(x*min(.11/rms(x),.89/np.abs(x).max()))
    Q[k]=L
Q['kai']=Q['kai'][2:]            # dua baris pertama rekaman ini narasi, diganti suara Bram
Q['lotte']=Q['lotteibu'][:2]; Q['ibu']=Q['lotteibu'][2:]
NASKAH=open(D+'/naskah.txt').read().split('\n')
out=[]; n=0; TL=[]; J={}; idx={}
def diam(d):
    global n; z=np.zeros(int(d*SR),np.float32); out.append(z); n+=len(z)
for l in NASKAH:
    if not l or l.startswith('#'): continue
    if l[0]=='@': J[l[1:]]=round(n/SR,3)
    elif l[0]=='=': diam(float(l[1:]))
    else:
        s,t=l.split('|',1); x=Q[s][idx.get(s,0)]; idx[s]=idx.get(s,0)+1
        TL.append(dict(s=s,teks=t,mulai=round(n/SR,3),selesai=round((n+len(x))/SR,3))); out.append(x); n+=len(x); diam(.38)
assert all(idx[s]==len(Q[s]) for s in idx), {s:(idx[s],len(Q[s])) for s in idx}
x=np.concatenate(out); J['_akhir']=round(len(x)/SR,3)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-',U+'/suara/vo_eps8.mp3'],input=x.astype(np.float32).tobytes(),check=True)
json.dump(TL,open(D+'/timeline_eps8.json','w'),ensure_ascii=False,indent=1); json.dump(J,open(D+'/jangkar8.json','w'))
print('durasi',J['_akhir'],'baris',len(TL)); print(J)
for r in TL: print(r['mulai'],r['selesai'],r['s'],r['teks'])
