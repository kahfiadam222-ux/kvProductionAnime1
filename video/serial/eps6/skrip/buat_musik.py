import json,os,subprocess,concurrent.futures as cf,numpy as np
SR=44100
U=' Instrumental only, no vocals. Original anime film score, one consistent palette: felt piano, low strings, shakuhachi, distant forge anvil percussion, taiko.'
# (nama, mulai, selesai, kekuatan dB, prompt)
B=[('a_pembuka',0,13.7,-1,'Quiet tense but hopeful opening, soft piano motif over low string pad, gentle swell near the end.'),
('b_tempa',13.7,49.8,-2,'Melancholic industrial factory town at dawn: slow tired rhythm of distant hammers, mournful shakuhachi, low strings, poverty and hunger, restrained.'),
('c_gunther',49.8,77.3,-1,'Cold ominous authoritarian dread: low brass drone, mechanical ticking pulse, dissonant strings slowly rising as a crowd grows.'),
('d_otto',77.3,101.0,-2,'Very tender intimate sorrow turning warm: sparse felt piano and solo cello, lots of space, a little hope at the end.'),
('e_kejar',101.0,111.3,0,'Fast urgent chase: driving taiko and string ostinato from the very first second, relentless, high energy.'),
('f_kenshin',111.3,123.6,-3,'Sudden hush and suspense as a swordsman arrives: single low drone, soft heartbeat drum, thin shakuhachi.'),
('g_duel',123.6,138.6,-1,'Epic anime sword duel climax: taiko, fierce strings, rising to one huge final hit at about eleven seconds, then ringing decay.'),
('h_harapan',138.6,174.2,-1,'Begins in near silence, then warm gentle hope with piano and strings as people care for each other; the last twelve seconds turn uneasy and unresolved, a mystery hint.')]
def gen(q):
    n,a,b,_,p=q; f=n+'.mp3'
    if os.path.exists(f): return
    d=json.dumps(dict(prompt=p+U,music_length_ms=int(max(10,b-a+2.5)*1000),model_id='music_v2',force_instrumental=True))
    c=subprocess.run(['curl','-s','-m','400','-o',f,'-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128','-H','content-type: application/json','-d',d],capture_output=True,text=True).stdout
    if c!='200': print(n,c,open(f,errors='ignore').read()[:300]); os.remove(f)
with cf.ThreadPoolExecutor(2) as ex: list(ex.map(gen,B))
N=int(174.2*SR); T=np.zeros((N,2)); X=1.4   # detik silang halus
for n,a,b,db,p in B:
    if not os.path.exists(n+'.mp3'): raise SystemExit('belum ada '+n)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n+'.mp3','-af','loudnorm=I=-20:TP=-3:LRA=9','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
    i=int(max(0,a-X/2)*SR); j=min(N,int((b+X/2)*SR)); y=x[:j-i]; y=np.pad(y,((0,j-i-len(y)),(0,0)))*10**(db/20)
    m=int(X*SR); w=np.sin(np.linspace(0,np.pi/2,m))[:,None]
    if a>0: y[:m]*=w
    if b<174: y[-m:]*=w[::-1]
    T[i:j]+=y
    print(n,f'{a}-{b}',round(len(x)/SR,1),'dtk')
np.save('lagu.npy',T.astype(np.float32))
