import json,os,subprocess,wave,numpy as np
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah/aset/sfx_ai'; SR=44100
A=' Natural realistic foley, close, dry, no reverb, no music, no voices, no metal.'
D={'mika_lompat':('A young woman springs into a jump: one quick boot push off stone and a light rush of jacket fabric.',.6),
'mika_darat':('A light person lands from a jump on brick pavement in leather boots: one soft solid thud with a little grit.',.6),
'mika_seret':('Leather boots skidding to a sudden stop on dusty brick pavement, short gritty scuff that fades.',.8),
'mika_balik':('A person quickly turns around: a soft jacket swish and one small boot scuff.',.6)}
K=json.load(open(M+'/katalog.json'))
for k,(p,d) in D.items():
    H=[]
    for n in range(4):
        f=f'{k}_{n}.mp3'
        if not os.path.exists(f):
            c=subprocess.run(['curl','-s','-m','120','-o',f,'-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(dict(text=p+A,duration_seconds=d,model_id='eleven_text_to_sound_v3',prompt_influence=.55))],capture_output=True,text=True).stdout
            assert c=='200',c
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=60','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
        e=np.abs(x).max(1); x=x[max(0,int(np.argmax(e>e.max()*.15))-150):]
        P=np.abs(np.fft.rfft(x.mean(1)))**2; fr=np.fft.rfftfreq(len(x),1/SR); tajam=P[fr>5000].sum()/P.sum()
        H.append((tajam,n,x))   # pilih yang paling lembut (paling sedikit desis/dentang tinggi)
    s,n,x=min(H,key=lambda h:h[0]); x=x*.85/np.abs(x).max(); m=int(.1*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; x[:40]*=np.linspace(0,1,40)[:,None]
    w=wave.open(f'{M}/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    e=np.convolve(x.mean(1)**2,np.ones(330)/330,'same'); K[k]=dict(arti=p[:60],kelompok='gerak_benturan',lama=round(len(x)/SR,2),puncak=round(int(e.argmax())/SR,3),prompt=p+A); print(k,'take',n,K[k]['lama'])
json.dump(K,open(M+'/katalog.json','w'),indent=1,ensure_ascii=False)
