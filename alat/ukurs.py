import json,wave,numpy as np
def b(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
def hp(x,a=220): F=np.fft.rfft(x); f=np.maximum(np.fft.rfftfreq(len(x),1/44100),1); return np.fft.irfft(F/np.sqrt(1+(a/f)**8),len(x))
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for nama,lama,baru,j0,j1,vo in(('LAGA','laga_o3/laga_kai_audio.wav','uj/m1/laga_kai_audio.wav','laga_o3/laga_kai_siap.json','uj/m1/laga_kai_siap.json',None),('EPS2','ep2/o3/video_eps2_kai_audio.wav','uj/m2/video_eps2_kai_audio.wav','ep2/o3/video_eps2_kai_siap.json','uj/m2/video_eps2_kai_siap.json','ep2/o3/video_eps2_kai_vo_jeda.wav')):
    A,B=json.load(open(j0)),json.load(open(j1)); print(nama,'adegan sama dgn yang dirender:',A['adegan']==B['adegan'],'subtitle',A['subtitle']==B['subtitle'])
    ev=[(round(a['t0']+q['t'],3),q['n']) for a in B['adegan'] for q in a.get('sfx',[]) if q['n'] in('hantam','hantam_berat','hantam_ringan','dentam')]
    for l,p in(('lama',lama),('baru',baru)):
        x=b(p); h=hp(x); S=44100; d=[r(h[int(t*S):int((t+.12)*S)])-r(h[max(0,int((t-.30)*S)):int((t-.04)*S)]) for t,_ in ev if t>.35]; c=[r(h[int(t*S):int((t+.12)*S)]) for t,_ in ev if t>.35]
        print(f' {l}: rentang HP, pukulan {np.mean(c):.1f} dB, lonjakan dari sebelumnya {np.mean(d):+.1f} dB, puncak {abs(x).max():.2f}, terpotong {int((abs(x)>.999).sum())}')
        if vo: v=b(vo); n=min(len(v),len(x)); k=np.dot(x[:n],v[:n])/np.dot(v[:n],v[:n]); s=x[:n]-k*v[:n]; e=abs(v[:n])>.02; print(f'   suaramu di atas bunyi lain: {r(k*v[:n][e])-r(s[e]):.1f} dB')
