import re
src=open('pamer_audio.py').read(); exec(src.split("o=np.zeros")[0]); D=254/24
o=np.zeros((int(SR*D)+SR*2,2),np.float32)
exec(src[src.index('def put'):src.index("T=['guntur'")])
put('kibas',.2,.4,.6); put('desing',.85,.4,.6); put('kibas',1.7,.55,.6); put('mendarat',2.1,.6,.6); put('hampa',2.4,.45,1.0); put('kilatan',2.45,.35,.7)
put('kibas',2.85,.7,.6); put('kibas',3.25,.6,.6); put('mendarat',3.5,.45,.5); put('kibas',3.9,.55,.6); put('kibas',4.6,.65,.6); put('mendarat',5.05,.75,.6)
put('hisap',4.95,.45,.5); put('kilatan',5.32,.35,.6); put('desing_berat',5.50,.8,.7); put('hampa',5.62,.7,1.1); put('gemuruh',5.7,.3,1.0)
put('hisap',6.6,.4,.5); put('desing',7.04,.75,.6); put('kibas',7.10,.7,.6); put('hantam_ringan',7.2,.4,.6); put('hisap',7.3,.5,.5); put('gelegar',7.74,.45,1.5); put('hampa',7.78,.65,1.3); put('mendarat',8.15,.6,.6); put('denting',8.5,.3,1.0)
SRD=int(SR*D); p=np.abs(o).max(); o=np.tanh(o*1.15)/np.tanh(1.15*max(1,p))*.86; o=o[:SRD]; n=int(.4*SR); o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('uj/naira.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); print('puncak',np.abs(o).max(),'rms',20*np.log10(np.sqrt((o**2).mean())))
