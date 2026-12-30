import json,os,hashlib,subprocess,base64,re,difflib,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor
from naskah6 import *
ID={l.split()[0]:l.split()[2] for l in open('pv.txt')}
def f0(nm,L):
    isi={'inputs':[{'text':t,'voice_id':ID[SUARA[s]]} for s,t,_ in L],'model_id':'eleven_v4'}; return isi,'vo/'+nm+'_'+hashlib.md5(json.dumps(isi).encode()).hexdigest()[:8]
Q=[(nm,L,k) for nm,_,L in ADEGAN if nm in('corong','duel') for k in range(3)]
def rek(q):
    nm,L,k=q; isi,f=f0(nm,L); o=f'{f}_t{k}'
    if os.path.exists(o+'.json'): return o
    subprocess.run(['curl','-s','-m','90','-o',o+'.t','-X','POST','https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_192','-H','content-type: application/json','-d',json.dumps(isi)]); d=json.load(open(o+'.t')); open(o+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(d['voice_segments'],open(o+'.json','w')); os.remove(o+'.t'); return o
with ThreadPoolExecutor(3) as x: O=list(x.map(rek,Q))
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4); b=lambda s:re.sub(r'[^a-z ]','',s.lower()).strip()
for nm in('corong','duel'):
    H=[]
    for (n,L,k),o in zip(Q,O):
        if n!=nm: continue
        s,_=m.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',o+'.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32),language='id',beam_size=2); h=' '.join(z.text.strip() for z in s); H.append((difflib.SequenceMatcher(None,b(h),b(' '.join(t for _,t,_ in L)),False).ratio(),o,h)); print(nm,k,round(H[-1][0],2),h)
    r,o,_=max(H); _,f=f0(nm,[L for n,_,L in ADEGAN if n==nm][0]); [shutil.copy(o+e,f+e) for e in('.mp3','.json')]
