import json,subprocess,os,hashlib,base64,time,numpy as np; from concurrent.futures import ThreadPoolExecutor
ID={l.split()[0]:l.split()[2] for l in open('pv.txt')}; SR=44100; os.makedirs('vo',exist_ok=True)
SUARA=dict(N='Yono',A='Yono',M='Shamalia',K='Dicky',G='Jarot',P='Cakra',L='Raya',R='Kasim')
NAMA=dict(N='narator',A='kai',M='mika',K='kenshin',G='gunther',P='penjaga',L='lotte',R='kroll')
AD=[]; URUT=[]; blok=[]
def tutup():
    if blok: nm='v%02d'%len(AD); AD.append((nm,list(blok))); URUT.append(('suara',len(AD)-1)); blok.clear()
for l in open('naskah.txt').read().split('\n'):
    if not l or l.startswith('#'): continue
    if l[0]=='@': tutup(); URUT.append(('jangkar',l[1:]))
    elif l[0]=='=': tutup(); URUT.append(('diam',float(l[1:])))
    else: blok.append(tuple(l.split('|',1)))
tutup()
def rekam(q):
    nm,L=q; isi={'inputs':[{'text':t,'voice_id':ID[SUARA[s]]} for s,t in L],'model_id':'eleven_v4'}; f='vo/'+nm+'_'+hashlib.md5(json.dumps(isi).encode()).hexdigest()[:8]
    for k in range(3):
        if os.path.exists(f+'.json'): return f
        r=subprocess.run(['curl','-s','-m','120','-o',f+'.t','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_192','-H','content-type: application/json','-d',json.dumps(isi)],capture_output=True,text=True).stdout
        if r=='200': d=json.load(open(f+'.t')); open(f+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(d['voice_segments'],open(f+'.json','w')); os.remove(f+'.t'); return f
        print(nm,r,open(f+'.t',errors='ignore').read()[:200]); time.sleep(3)
with ThreadPoolExecutor(3) as x: F=list(x.map(rekam,AD))
assert all(F); out=[]; n=0; TL=[]; J={}
for jenis,q in URUT:
    t=n/SR
    if jenis=='jangkar': J[q]=round(t,3)
    elif jenis=='diam': z=np.zeros(int(q*SR),np.float32); out.append(z); n+=len(z)
    else:
        (nm,L),f=AD[q],F[q]
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32); B={}
        for g in json.load(open(f+'.json')): i=g['dialogue_input_index']; a,b=B.get(i,(9e9,0)); B[i]=(min(a,g['start_time_seconds']),max(b,g['end_time_seconds']))
        for i,(sp,tx) in enumerate(L): TL.append(dict(s=NAMA[sp],teks=tx,mulai=round(t+B[i][0],3),selesai=round(t+B[i][1],3)))
        z=np.zeros(int(.22*SR),np.float32); out+=[y,z]; n+=len(y)+len(z)
x=np.concatenate(out); (np.clip(x,-1,1)*32767).astype('<i2').tofile('vo.raw'); subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','vo.raw','-b:a','192k','vo_eps7.mp3'],check=True); json.dump(TL,open('timeline_eps7.json','w'),indent=1,ensure_ascii=False)
J['_akhir']=round(len(x)/SR,3); json.dump(J,open('jangkar.json','w'))
print('durasi',round(len(x)/SR,1),'| baris',len(TL)); print(J)
