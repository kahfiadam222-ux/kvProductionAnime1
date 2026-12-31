import json,os,subprocess,concurrent.futures as cf,numpy as np
SR=44100
U=' Instrumental only, no vocals. Original anime film score, one consistent palette: felt piano, low strings, shakuhachi, distant forge anvil percussion, taiko.'
# (nama, mulai, selesai, kekuatan dB, prompt)
B=[('a_pembuka',0,13.7,-1,'Quiet tense but hopeful opening, soft piano motif over low string pad, gentle swell near the end.'),
('b1_pabrik',13.7,32.1,0,'Industrial factory city theme that starts immediately: heavy rhythmic anvil clanks, steam hisses and piston percussion as the beat, a sad clear erhu melody on top, weary workers, hunger.'),
('b2_antrean',32.1,49.8,0,'Heartbreaking emotional theme from the first second: clear slow piano melody and weeping violins, grief, people who have lost the will to live, a healer refusing with sorrow.'),
('c1_gunther',49.8,61.7,0,'A tyrant speaks: menacing low brass and men-less deep drone, slow mechanical clockwork ticking, one distant iron bell, cold and threatening.'),
('c2_ribuan',61.7,77.3,0,'Dread growing relentlessly from the first second: pounding machine ostinato, dark strings climbing higher and louder, thousands of hopeless people, epic tragic anime.'),
('d1_otto',77.3,92.0,0,'Intimate despair: solo cello singing a slow tearful melody with sparse felt piano, an old man who feels he is a burden.'),
('d2_hangat',92.0,101.1,0,'Warm emotional turn from the first second: the piano melody blossoms with soft swelling strings, someone finally cares, tears of relief.'),
('e_kejar',101.1,111.3,0,'Full intensity anime chase from the very first beat: fast taiko, metal percussion, racing strings ostinato, brass stabs, danger.'),
('f_kenshin',111.3,123.6,-1,'A cool swordsman appears: confident Japanese theme, shakuhachi phrase, shamisen plucks, low taiko heartbeat, suspenseful and stylish.'),
('g1_duel',123.6,134.1,0,'Anime sword duel build-up: fast shamisen and taiko, rising strings and brass, intensity climbing steadily to the last second.'),
('g2_tebasan',134.1,143.9,0,'Opens with one gigantic orchestral and taiko impact and a triumphant heroic brass and choir-free strings statement, then rings out and fades into stillness.'),
('h1_pulang',143.9,155.6,0,'Gentle healing hope from the first second: tender piano melody with warm strings and soft flute, people asking each other if they have eaten, emotional anime ending.'),
('h2_misteri',155.6,174.2,0,'Uneasy mystery cliffhanger: pulsing low strings, distant cart wheels rhythm, sparse dissonant piano, tension rising, ending unresolved on a trembling chord.')]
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
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n+'.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-20:TP=-3:LRA=9','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
    i=int(max(0,a-X/2)*SR); j=min(N,int((b+X/2)*SR)); y=x[:j-i]; y=np.pad(y,((0,j-i-len(y)),(0,0)))*10**(db/20)
    m=int(X*SR); w=np.sin(np.linspace(0,np.pi/2,m))[:,None]
    if a>0: y[:m]*=w
    if b<174: y[-m:]*=w[::-1]
    T[i:j]+=y
    print(n,f'{a}-{b}',round(len(x)/SR,1),'dtk')
np.save('lagu.npy',T.astype(np.float32))
