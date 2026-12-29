import wave,numpy as np,glob,sys
def b(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
def sp(x):
    X=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/44100);t=X.sum()+1e-12
    return ' '.join(f'{100*X[(f>=a)&(f<z)].sum()/t:4.0f}' for a,z in((20,60),(60,120),(120,250),(250,600),(600,2000),(2000,5000),(5000,16000)))
if __name__=='__main__':
    print('%-26s'%'pita Hz','20 60 120 250 600 2k 5k | lama, waktu ke puncak ms, crest dB')
    for f in sorted(glob.glob('wav/11*/*.wav'))+sorted(glob.glob('../kk/aset/sfx/hantam*.wav'))+sorted(glob.glob('../kk/aset/sfx/ge[lm]*.wav'))+sorted(glob.glob('../kk/aset/sfx/tanah*.wav')):
        x=b(f);print('%-26s'%f.split('/')[-1][:-4],sp(x[:int(1.2*44100)]),'|',round(len(x)/44100,2),round(np.abs(x).argmax()/44.1),round(20*np.log10(np.abs(x).max()/np.sqrt((x**2).mean())),1))
