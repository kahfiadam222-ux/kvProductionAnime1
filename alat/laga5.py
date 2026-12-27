import json
A=[]; D=[]; t=0
b=lambda t,ikut,ke,lebar,**k:dict(t=t,ikut=ikut,ke=ke,lebar=lebar,**k)
u=lambda t,siapa,j=None,**k:{"t":t,"siapa":siapa,**({"jurus":j} if j else {}),**k}
P=lambda id,x,n,**k:{"id":id,"x":x,"bentuk":n,**k}
def sc(dur,latar,urut,bidik,ki,ka,grade=None,udara="debu",**k):
    global t; L={"kiri":ki,"kanan":ka,"urut":urut,**k.pop('lakon',{})}
    A.append({"mulai":round(t,3),"latar":latar,"wargaBawaan":0,"burung":0,"udara":udara,"fokus":4.5,"lakon":L,"bidik":bidik,**({"grade":grade} if grade else {}),**k}); t+=dur
import sys; exec(open('laga5_isi.py').read())
json.dump({"gaya":"sinema","nama":"laga_evolusi","fps":24,"naskah":[],"durasi":round(t,2),"tanpaSubtitle":1,"modern":1,"hidup":1,"kaburGerak":1,"lebur":0.21,"musik":{"bpm":140,"fase":[[0,.4],[1.4,1],[t-1.2,.3]]},"musikDb":-20,"sfxDb":-1,"mantap":1,"adegan":A},open('laga5.json','w')); print('durasi',t)
