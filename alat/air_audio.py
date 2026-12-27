import re
src=open('pamer_audio.py').read(); exec(src.split("o=np.zeros")[0]); D=250/24
o=np.zeros((int(SR*D)+SR*2,2),np.float32)
exec(src[src.index('def put'):src.index("T=['guntur'")])
put('kibas',.2,.4,.6); put('hampa',1.7,.4,1.1); put('hisap',1.85,.5,.9); put('gemuruh',2.2,.45,1.6); put('desing_berat',2.65,.45,.8); put('kibas',3.0,.45,.6)
put('hisap',3.5,.45,.6); put('kilatan',3.95,.35,.7); put('hampa',3.98,.5,1.0); put('desing_berat',4.6,.6,.6); put('hantam',4.80,.8,.8); put('gemuruh',4.84,.4,1.2)
put('hisap',5.35,.5,.6); put('kilatan',5.78,.4,.7); put('hampa',5.8,.6,1.1); put('desing',6.42,.6,.5); put('bilah',6.52,.5,.6); put('desing',6.82,.6,.5); put('bilah',6.93,.5,.6); put('hantam',6.95,.5,.7)
put('hisap',7.25,.5,.6); put('kilatan',7.70,.45,.8); put('gelegar',7.72,.55,1.6); put('hampa',7.8,.6,1.3); put('desing',8.25,.4,.8); put('denting',8.4,.4,1.2)
SRD=int(SR*D); p=np.abs(o).max(); o=np.tanh(o*1.15)/np.tanh(1.15*max(1,p))*.86; o=o[:SRD]; n=int(.4*SR); o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('uj/air.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); print('puncak',np.abs(o).max(),'rms',20*np.log10(np.sqrt((o**2).mean())))
