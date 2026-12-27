import re
src=open('pamer_audio.py').read(); exec(src.split("o=np.zeros")[0]); D=18.0
o=np.zeros((int(SR*D)+SR*2,2),np.float32)
exec(src[src.index('def put'):src.index("T=['guntur'")])
for t in (0,9.0):
    put('kibas',max(0,t-.16)+.1,.45,.5); put('desing',t+.7,.35,.8)
    for z,g in ((1.55,.6),(2.9,.8),(4.6,1.1)): put('hisap',t+z-.45,.45*g,.7); put('kilatan',t+z,.5*g,.8); put('hampa',t+z,.5*g,1.0)
    put('kibas',t+1.72,.5,.4); put('bilah',t+1.84,.5,.6); put('kibas',t+3.02,.5,.4); put('bilah',t+3.14,.55,.6); put('desing_berat',t+7.7,.7,.7); put('bilah',t+7.86,.6,.7)
for i in range(9): put('desing',4.75+i*.09,.30,.5); put('denting',4.9+i*.09,.22,.6)
put('hampa',7.86,.6,1.1); put('kilatan',7.9,.4,.8)
put('hantam_berat',13.72,1.0,1.3); put('tanah_retak',13.75,.95,1.5); put('hantam',16.86,.6,.8)
SRD=int(SR*D); 
p=np.abs(o).max(); o=np.tanh(o*1.15)/np.tanh(1.15*max(1,p))*.86; o=o[:SRD]; n=int(.4*SR); o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('uj/rg.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); print('puncak',np.abs(o).max(),'rms',20*np.log10(np.sqrt((o**2).mean())))
