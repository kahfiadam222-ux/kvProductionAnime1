import re
src=open('pamer_audio.py').read(); exec(src.split("o=np.zeros")[0]); D=254/24
o=np.zeros((int(SR*D)+SR*2,2),np.float32)
exec(src[src.index('def put'):src.index("T=['guntur'")])
put('kibas',.2,.35,.6); put('hisap',2.0,.45,.5); put('desing',2.38,.75,.7); put('pecah' if 'pecah' in globals().get('T',{}) else 'denting',2.42,.5,1.0); put('hampa',2.42,.55,1.0)
put('desing',3.33,.7,.6); put('kibas',3.36,.5,.6); put('desing',3.70,.8,.6); put('kibas',3.73,.6,.6); put('denting',3.8,.35,1.0)
put('hisap',4.95,.45,.5); put('desing_berat',5.32,.85,.7); put('kilatan',5.34,.4,.7); put('hampa',5.40,.7,1.1); put('gemuruh',5.45,.3,1.0)
put('hisap',7.3,.5,.5); put('gelegar',7.74,.45,1.5); put('desing',7.86,.75,.7); put('hampa',7.80,.6,1.3); put('denting',8.0,.45,1.2)
SRD=int(SR*D); p=np.abs(o).max(); o=np.tanh(o*1.15)/np.tanh(1.15*max(1,p))*.86; o=o[:SRD]; n=int(.4*SR); o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open('uj/kenshin.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); print('puncak',np.abs(o).max(),'rms',20*np.log10(np.sqrt((o**2).mean())))
