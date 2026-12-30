"""Rakit VO revisi: kilas Eps 5, 'Beberapa hari kemudian', sapaan Kenshin baru, jeda cabut pedang dan menghindar. Rekaman lama lainnya dipakai apa adanya."""
import json,subprocess,hashlib,numpy as np; from naskah6 import *
ID={l.split()[0]:l.split()[2] for l in open('pv.txt')}; SR=44100
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
def f0(nm,L): return 'vo/'+nm+'_'+hashlib.md5(json.dumps({'inputs':[{'text':t,'voice_id':ID[SUARA[s]]} for s,t,_ in L],'model_id':'eleven_v4'}).encode()).hexdigest()[:8]
SELA={('antre',2):.5,('corong',4):.8,('duduk',5):1.0,('kejar',1):3.5,('duel',2):.6,('duel',3):11.6,('duel',4):1.0,('catatan',2):.8,('roti',2):.9}
def baris(f,L):
    y=baca(f+'.mp3'); B={}
    for g in json.load(open(f+'.json')): i=g['dialogue_input_index']; a,b=B.get(i,(9e9,0)); B[i]=(min(a,g['start_time_seconds']),max(b,g['end_time_seconds']))
    en=np.sqrt(np.convolve(y**2,np.ones(1323)/1323,'same')); amb=.05*np.percentile(en,97); O=[]
    for i,(s,tx,_) in enumerate(L):
        a,b=[int(v*SR) for v in B[i]]; k=np.flatnonzero(en[a:b]>amb); O.append([s,tx,(a+k[0])/SR,(a+k[-1])/SR])
    return y,O
out=[];TL=[];t=0
def tambah(nm,y,O,a,b,sela):   # potong y[a..b], sisipkan hening sesudah baris tertentu
    global t
    g=0; q0=int(a*SR); kunci=[i for i,o in enumerate(O) if o[2]>=a-.05 and o[3]<=b+.2]
    for i in kunci:
        s,tx,m,z=O[i]; TL.append(dict(s=s,teks=tx,mulai=round(t+m-a+g,3),selesai=round(t+z-a+g,3),adegan=nm))
        if (nm,i) in SELA:
            p=int((z+O[i+1][2])/2*SR) if i+1<len(O) else int(b*SR); out.extend([y[q0:p],np.zeros(int(SELA[nm,i]*SR),np.float32)]); q0=p; g+=SELA[nm,i]
    out.append(y[q0:int(b*SR)]); out.append(np.zeros(int(sela*SR),np.float32)); t+=b-a+g+int(sela*SR)/SR
# kilas Eps 5: diambil dari rekaman Eps 5 yang sudah disetujui
v5=baca('/home/user/kvproductionanime1/video/serial/eps5/vo_eps5.mp3'); en=np.sqrt(np.convolve(v5**2,np.ones(1323)/1323,'same')); L5=.04*np.percentile(en,95)
s=en[int(69.0*SR):int(70.4*SR)]; w=np.convolve(s,np.ones(4410)/4410,'same'); pot=69.0+int(w.argmin())/SR; print('jeda kalimat Darsa di',round(pot,2),'lirih',float(w.min()/L5))
def tepi(a,b): k=np.flatnonzero(en[int(a*SR):int(b*SR)]>L5); return a+k[0]/SR,a+k[-1]/SR
a,z=tepi(67.6,pot); SRC=[a]; tambah('kilas',v5,[['darsa','Maaf. Anakku dibawa mereka.',a,z]],a-.05,z+.12,.30)
a,z=tepi(123.0,125.45); SRC.append(a); json.dump(SRC,open('kilas.json','w')); tambah('kilas',v5,[['ayah','Kita jemput anakmu, bareng-bareng.',a,z]],a-.05,z+.12,.55)
y=baca('vo_r/buka2_1.mp3'); e2=np.sqrt(np.convolve(y**2,np.ones(1323)/1323,'same')); k=np.flatnonzero(e2[:int(1.62*SR)]>.05*np.percentile(e2,97)); tambah('buka',y,[['narator','Beberapa hari kemudian...',k[0]/SR,k[-1]/SR]],0,k[-1]/SR+.12,.55)
for nm,jd,L in ADEGAN:
    y,O=baris(f0(nm,L),L)
    if nm=='duel':
        yk=baca('vo_r/kb_2.mp3'); _,Ok=baris('vo_r/kb_2',[(0,'',0),(0,'',0)]); tambah('sapa',yk,[['kenshin','Mika, ya? Ayahmu nitip salam.',Ok[0][2],Ok[1][3]]],0,Ok[1][3]+.12,.14); a=(O[0][3]+O[1][2])/2
        tambah(nm,y,O,a,len(y)/SR,jd*.5)
    else: tambah(nm,y,O,0,len(y)/SR,jd*.5)
x=np.concatenate(out); (np.clip(x,-1,1)*32767).astype('<i2').tofile('vo6.raw'); json.dump(TL,open('timeline_eps6.json','w'),indent=1,ensure_ascii=False); print('durasi',len(x)/SR,t,len(TL))
for i,q in enumerate(TL): print(i,q['mulai'],q['selesai'],q['s'],q['teks'][:28])
