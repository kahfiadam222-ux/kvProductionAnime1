import json
e=json.load(open('/tmp/claude-0/s/171780634141/scratchpad/kk/contoh/serial_eps2_kai.json')); kai=dict(e['tokoh']['kai'],senjata=None)
M='dunia:dlaga_merah'
def warga(xs,z=-4.5): return [{"kerja":"protes","x":x,"z":z-(i%2),"arah":1 if x<0 else -1,"siluet":1,"sempit":1,"laju":.5} for i,x in enumerate(xs)]
BG=warga([-3.2,-2.3,-1.4,1.5,2.4,3.3]); A=[]
def ad(m,**k): A.append({"mulai":m,"latar":M,"wargaBawaan":0,"burung":0,"udara":"bara","fokus":4.5,**k})
K=lambda x,**k:{"id":"kai","x":x,**k}
S=lambda id,x,**k:{"id":id,"x":x,"siluet":1,**k}
b=lambda t,ikut,ke,lebar,**k:dict(t=t,ikut=ikut,ke=ke,lebar=lebar,**k)
# 1. hening, mata, jaga
ad(0,warga=BG,lakon={"kiri":K(-1.4,pose="kTenang"),"kanan":S("bara",2.2),"urut":[{"t":2.55,"siapa":"kiri","reaksi":"balik"},{"t":2.75,"siapa":"kanan","jurus":"rantai","balas":["elakLiuk","elakLenting","saltoTinggi"]},{"t":4.62,"siapa":"kiri","jurus":"rentet","balas":["goyah","goyah","goyah","terpentalJauh"]}],"lambat":[[3.62,3.80,.45]]},
 bidik=[b(0,"dua","badan",[6.4,5.6],dy=.4),b(1.0,"kiri","mata",[1.0,.82],miring=[.03,.06],ayun=.3,pandang=.02),b(1.75,"kanan","kepala",[1.7,1.35],miring=[-.10,-.05],pandang=-.12),b(2.5,"kiri","badan",[3.0,2.7],dx=[.5,.6],miring=[.05,.0]),b(3.02,"dua","badan",3.4,miring=[-.12,-.04],pakai="cambuk"),b(3.55,"kiri","dada",[2.3,2.9],miring=[.16,.05],pandang=.3),b(4.25,"dua","badan",[3.6,3.2],miring=[-.06,.02]),b(4.86,"kiri","dada",[2.5,2.1],dx=.45,miring=[.10,.02],pakai="cambuk"),b(5.12,"kanan","kepala",[1.9,1.7],dx=-.35,miring=[-.12,-.16]),b(5.34,"dua","badan",3.0,miring=[.08,.14],pandang=-.2),b(5.47,"kanan","badan",[3.6,4.4],dx=.3,miring=[.14,.02])])
json_ep={"gaya":"sinema","nama":"laga_uji","fps":24,"naskah":[],"durasi":7.0,"tanpaSubtitle":1,"modern":1,"hidup":1,"musik":{"bpm":140,"fase":[[0,.25],[2.6,1]]},"musikDb":-19,"sfxDb":-6,"tokoh":{"kai":kai},"adegan":A}
json.dump(json_ep,open('/tmp/claude-0/s/171780634141/scratchpad/laga1.json','w'))
