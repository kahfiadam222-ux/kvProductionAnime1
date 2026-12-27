import sys; sys.path.insert(0,'/home/user/kartun-kisah/scripts')
import suara,bunyi,numpy as np
A='/home/user/aset-kartun-kisah/4_audio/'
for n,f in bunyi.SFX.items(): suara.tulis(f'{A}sfx/{n}.wav',f())
q=60/108*32
for n,k in [('musik_jenaka_loop',{}),('musik_cepat_loop',dict(bpm=126,seed=8)),('musik_santai_loop',dict(bpm=88,seed=5))]: suara.tulis(f'{A}musik/{n}.wav',bunyi.musik(60/k.get('bpm',108)*32,**k)*.8)
w={}
for v in 'M1 M2 M3 M4 M5 F1 F2 F3 F4 F5'.split():
    x,_=suara.tts([{"teks":"Tinggal satu yang belum ada. Ceritanya!"}],v); suara.tulis(f'{A}contoh_suara_AI/suara_{v}.wav',x); w[v]=' '.join(a for a,_,_ in suara.whisper(x))
print(w)
