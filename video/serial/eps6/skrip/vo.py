"""VO asli: tiap adegan sekali rekam (text-to-dialogue, eleven_v4), setelan bawaan, tanpa arahan, tanpa olahan. Audio hanya disambung urut."""
import json,subprocess,os,hashlib,base64,time,numpy as np; from concurrent.futures import ThreadPoolExecutor; from naskah6 import *
ID={l.split()[0]:l.split()[2] for l in open('pv.txt')}; SR=44100; os.makedirs('vo',exist_ok=True)
def rekam(q):
    nm,_,L=q; isi={'inputs':[{'text':t,'voice_id':ID[SUARA[s]]} for s,t,_ in L],'model_id':'eleven_v4'}; f='vo/'+nm+'_'+hashlib.md5(json.dumps(isi).encode()).hexdigest()[:8]
    for k in range(3):
        if os.path.exists(f+'.json'): return f
        r=subprocess.run(['curl','-s','-m','90','-o',f+'.t','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_192','-H','content-type: application/json','-d',json.dumps(isi)],capture_output=True,text=True).stdout
        if r=='200': d=json.load(open(f+'.t')); open(f+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(d['voice_segments'],open(f+'.json','w')); os.remove(f+'.t'); return f
        print(nm,r,open(f+'.t',errors='ignore').read()[:200]); time.sleep(2)
with ThreadPoolExecutor(3) as x: F=list(x.map(rekam,ADEGAN))
assert all(F); out=[]; t=0; TL=[]; SELA={8:.5,14:.8,20:1.0,23:3.5,26:.6,27:6.5,28:1.0,32:.8}  # hening untuk aksi, setelah baris nomor ini
for (nm,jd,L),f in zip(ADEGAN,F):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32); B={}
    for g in json.load(open(f+'.json')): i=g['dialogue_input_index']; a,b=B.get(i,(9e9,0)); B[i]=(min(a,g['start_time_seconds']),max(b,g['end_time_seconds']))
    en=np.sqrt(np.convolve(y**2,np.ones(1323)/1323,'same')); amb=.05*np.percentile(en,97)
    for i,(s,tx,_) in enumerate(L):
        a,b=[int(v*SR) for v in B[i]]; k=np.flatnonzero(en[a:b]>amb); TL.append(dict(s=s,teks=tx,mulai=round(t+(a+k[0])/SR,3),selesai=round(t+(a+k[-1])/SR,3),adegan=nm))
    n0=len(TL)-len(L); q0=0; tb=t; geser=0
    for i in range(len(L)):
        if n0+i in SELA:
            p=(int((TL[n0+i]['selesai']-geser-tb)*SR)+B[i+1][0]*SR)/2 if i+1<len(L) else len(y); p=int(min(p,len(y))); out+=[y[q0:p],np.zeros(int(SELA[n0+i]*SR),np.float32)]; q0=p; geser+=SELA[n0+i]
            for r in TL[n0+i+1:]: r['mulai']=round(r['mulai']+SELA[n0+i],3); r['selesai']=round(r['selesai']+SELA[n0+i],3)
    z=np.zeros(int(jd*.5*SR),np.float32); out+=[y[q0:],z]; t+=(len(y)+len(z))/SR+geser
x=np.concatenate(out); (np.clip(x,-1,1)*32767).astype('<i2').tofile('vo6.raw'); subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','vo6.raw','-b:a','192k','vo_eps6.mp3']); json.dump(TL,open('timeline_eps6.json','w'),indent=1,ensure_ascii=False)
n=sum(q['selesai']-q['mulai'] for q in TL if q['s']=='narator'); m=sum(q['selesai']-q['mulai'] for q in TL); print('durasi',round(len(x)/SR,1),'| narator',round(100*n/m),'% |',len(TL),'baris')
for i,q in enumerate(TL): print(i,q['mulai'],q['selesai'],q['s'],round(len(q['teks'])/(q['selesai']-q['mulai']),1),end=' ; ')
