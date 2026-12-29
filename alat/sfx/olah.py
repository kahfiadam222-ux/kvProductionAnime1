import os,subprocess,wave,numpy as np; from daftar import D
SR=44100; bad=[]
for g,v in D.items():
    os.makedirs('wav/'+g,exist_ok=True)
    for k,a,dt,p in v:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'mp3/{g}/{k}.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); m=np.abs(x).max(1); pk=m.max(); lp=g[:2]=='08'
        if pk<.02: bad.append((k,'nyaris hening',round(float(pk),3)))
        if not lp:
            i=max(0,int(np.argmax(m>pk*.03))-int(.004*SR)); j=len(m)-int(np.argmax(m[::-1]>pk*.006)); x=x[i:j]; n=min(len(x)//4,int(.03*SR)); x[-n:]*=np.linspace(1,0,n)[:,None]; x[:44]*=np.linspace(0,1,44)[:,None]
            x*=.89/pk
        else: x*=min(.7/pk,.06/max(1e-6,np.sqrt((x**2).mean())))
        m=np.abs(x).max(1); e=np.sqrt(np.convolve(x.mean(1)**2,np.ones(441)/441,'same')); t0=np.argmax(e)/SR; L=len(x)/SR
        clip=(m>=.885).mean()
        if clip>.02: bad.append((k,'rata/pecah',round(float(clip),3)))
        if L<dt*.35: bad.append((k,'pendek',round(L,2),dt))
        if g[:2] in('01','02','06') and t0>.55*L: bad.append((k,'puncak telat',round(t0,2),round(L,2)))
        w=wave.open(f'wav/{g}/{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
print(len(bad)); [print(*b) for b in bad]
