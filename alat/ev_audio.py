import re
src=open('pamer_audio.py').read(); exec(src.split("o=np.zeros")[0]); D=24.0
o=np.zeros((int(SR*D)+SR*2,2),np.float32)
exec(src[src.index('def put'):src.index("T=['guntur'")])
# Kawah
put('kibas',.15,.4,.6); put('desing_berat',.8,.45,.8); put('api',1.0,.35,1.1)
for b,h,g in ((1.95,2.47,.75),(3.90,4.41,.9),(5.92,6.53,1.1)):
    put('hisap',b-.45,.45*g,.7); put('kilatan',b,.4*g,.7); put('kibas',h-.14,.5,.4); put('hantam_berat',h,.95*g,1.3); put('tanah_retak',h+.03,.95*g,1.5); put('api',h+.15,.55*g,1.5)
put('tanah_retak',6.75,.6,1.3); put('api',7.6,.45,1.0)
# Upas
t=8.6; put('kibas',t-.16,.45,.5); put('desing',t+.8,.4,.8); put('gesekan',t+1.0,.35,.8); put('desing_berat',t+1.98,.6,.6); put('hantam',t+2.13,.7,.8); put('hisap',t+2.25,.5,1.1); put('hampa',t+2.6,.45,1.1); put('kilatan',t+4.05,.4,1.0); put('denting',t+4.15,.5,1.1); put('denting',t+4.75,.4,1.1); put('hisap',t+5.55,.5,.7); put('hampa',t+6.05,.8,1.3); put('desing',t+6.15,.5,.9)
# Bara
t=17.0; put('kibas',t-.16,.45,.5); put('api',t+.75,.55,1.2); put('hisap',t+1.35,.35,.6); put('kilatan',t+1.75,.4,.8); put('api',t+1.78,.5,1.0)
put('desing',t+2.62,.6,.5); put('bilah',t+2.72,.5,.6); put('desing',t+2.98,.6,.5); put('bilah',t+3.06,.5,.6); put('hisap',t+3.3,.4,.6); put('desing_berat',t+3.74,.7,.6); put('hantam_berat',t+3.86,1.0,1.3); put('tanah_retak',t+3.9,.8,1.4); put('hisap',t+4.5,.45,.7); put('api',t+4.95,.8,1.6); put('kilatan',t+4.97,.45,.8)
SRD=int(SR*D); 
p=np.abs(o).max(); o=np.tanh(o*1.15)/np.tanh(1.15*max(1,p))*.86; o=o[:SRD]; n=int(.4*SR); o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('uj/ev.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); print('puncak',np.abs(o).max(),'rms',20*np.log10(np.sqrt((o**2).mean())))
