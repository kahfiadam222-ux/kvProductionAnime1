import json
exec(open('laga1.py').read().split('# 1. hening')[0].replace("kai=dict(","kai=dict("))
BG=[{"kerja":"protes","x":x,"z":z,"arah":1 if x<0 else -1,"siluet":1,"sempit":1,"laju":.5} for x,z in ((-4.2,-7),(-2.6,-8),(-1,-7.4),(.8,-8.2),(2.4,-7.2),(4,-7.8))]
D=[]; t=0
def sc(dur,urut,bidik,ki,ka=None,**k):
    global t; L={"urut":urut,**k.pop('lakon',{})}
    if ki: L["kiri"]=ki
    if ka: L["kanan"]=ka
    ad(round(t,3),warga=BG,lakon=L,bidik=bidik,**k); t+=dur
u=lambda t,siapa,j=None,**k:{"t":t,"siapa":siapa,**({"jurus":j} if j else {}),**k}
# 1 api: elak tiga bacokan, balas empat pukulan
sc(6.75,[u(2.55,"kiri",reaksi="balik"),u(2.70,"kanan","rantai",balas=["elakLiuk","elakLenting","saltoTinggi"]),u(4.42,"kiri","rentet",balas=["goyah","goyah","goyah","terpentalJauh"],jauh=.75)],
 [b(0,"dua","badan",[4.9,4.5],dy=.2),b(.95,"kiri","mata",[.74,.62],miring=[.03,.07],ayun=.3,pandang=.02),b(1.65,"kanan","kepala",[1.35,1.1],miring=[-.12,-.06],pandang=-.12),b(2.35,"kiri","badan",[2.5,2.2],dx=[.35,.45],miring=[.05,.0]),b(2.97,"dua","badan",2.4,miring=[-.12,-.02],pakai="cambuk"),b(3.40,"kiri","dada",[1.9,2.4],miring=[.18,.04],pandang=.35),b(4.12,"dua","badan",[3.0,2.7],miring=[-.06,.02]),b(4.60,"kiri","dada",[2.1,1.9],dx=.45,miring=[.10,.02],pakai="cambuk"),b(4.90,"kanan","dada",[1.8,1.6],dx=-.40,miring=[-.12,-.17]),b(5.12,"dua","badan",[2.3,2.5],miring=[.08,.14],pandang=-.2),b(5.30,"kanan","badan",[2.9,3.7],dx=.2,miring=[.16,.02])],
 K(-1.4,pose="kTenang"),S("bara",2.1),sorot=[{"t0":5.18,"t1":5.44,"masuk":0.03,"w":"#ff5a1e","k":.88,"garis":.7}],lakon={"lambat":[[3.55,3.78,.5]]})
# 2 petir: melompati kilatan, menjejak dada
sc(4.35,[u(.10,"kiri","sekali",balas=[None]),u(.42,"kanan",reaksi="saltoTinggi",arah=1),u(1.75,"kanan","pijakDada",balas=["terpentalJauh"],jauh=.42)],
 [b(0,"kiri","kepala",[1.3,1.05],miring=[.10,.14],pandang=-.1),b(.38,"kanan","kaki",[1.7,2.0],miring=[-.08,-.02],pandang=-.25),b(.62,"dua","badan",[3.3,2.9],miring=[.12,.20],pandang=.25,pakai="cambuk"),b(1.42,"kanan","dada",[1.6,1.4],miring=[-.05,.0]),b(1.76,"kanan","badan",[2.6,2.2],dx=.5,miring=[.08,.02]),b(2.20,"dua","badan",[2.3,2.5],miring=[-.14,-.18],pandang=-.2),b(2.36,"kanan","badan",[2.5,2.8],miring=[-.10,.10],pandang=.2),b(2.85,"kiri","badan",[3.0,3.6],dx=-.4)],
 S("guntur",-2.7),K(.8),sorot=[{"t0":2.25,"t1":2.52,"masuk":0.03,"w":"#3aa0ff","k":.88,"garis":.7}],lakon={"lambat":[[.62,.80,.42]]})
# 3 bayangan: muncul di belakang, disambut tendangan putar
sc(4.30,[u(.0,"kanan","dariBayangan",balas=[None]),u(.98,"kiri",reaksi="elakLiuk"),u(1.34,"kiri","tepisBalas",balas=["goyah","goyah"],jauh=.4),u(1.98,"kiri","dollyoChagi",balas=["goyah"],jauh=.3),u(2.46,"kiri","dolkeChagi",balas=["terbangPutar"],jauh=.8)],
 [b(0,"kiri","badan",[2.8,2.4],dx=[.3,.0]),b(.62,"kiri","mata",[.8,.66],miring=[.05,-.03],pandang=0),b(.96,"dua","badan",[2.4,2.2],miring=[-.16,-.08],pakai="cambuk"),b(1.34,"kiri","dada",[1.8,1.6],dx=-.3,miring=[.10,.14]),b(1.96,"dua","badan",[2.4,2.3],miring=[.04,.08],pandang=.1),b(2.44,"dua","badan",[2.75,2.35],dy=.12,miring=[.04,-.12],pandang=-.2),b(3.10,"kanan","badan",[2.6,3.4],miring=[-.18,.04],pandang=.15)],
 K(.7),S("malam",3.0),lakon={"lambat":[[2.70,2.99,.55]]},sorot=[{"t0":3.01,"t1":3.27,"masuk":0.03,"w":"#8a4dff","k":.88,"garis":.7}])
# 4 bumi: pilar batu, meluncur di bawah palu, tumit dari langit
sc(7.0,[u(.0,"kanan","pilar",balas=[None]),u(.90,"kiri",reaksi="elakTangan"),u(2.05,"kanan","sapuPalu",balas=[None,None],diam=1),u(2.04,"kiri","gelincir",balas=["goyah"],jauh=.25),u(3.40,"kiri","terbangTumit",balas=["dihantam"])],
 [b(0,"kanan","badan",[2.7,2.5],dx=-.2,miring=[-.05,-.09],pandang=-.25),b(.50,"kanan","badan",[3.0,2.7],dx=-.55,miring=[-.10,-.02],pandang=-.20,alir=.26),b(.99,"dua","kaki",[3.3,3.7],miring=[.06,.12],alir=.22),b(1.22,"kiri","badan",[2.6,2.4],miring=[-.14,.05],pandang=.2),b(1.95,"dua","badan",[3.4,3.0],miring=[.04,-.04]),b(2.44,"kiri","kaki",[1.9,1.7],dx=.2,miring=[.12,.08],pandang=.2),b(2.90,"dua","badan",[2.4,2.2],miring=[-.12,-.18]),b(3.34,"kiri","badan",[2.1,2.6],miring=[.05,.12],pandang=-.3),b(3.78,"kiri","dada",[2.4,2.0],miring=[.10,-.16],pandang=.4),b(4.34,"dua","badan",[2.7,2.4],dy=.1,miring=[-.10,-.14]),b(4.62,"dua","badan",[2.6,4.2],miring=[-.06,.0],gerak="cepat")],
 K(-1.5),S("wira",2.0),sorot=[{"t0":4.48,"t1":4.78,"masuk":0.03,"w":"#ffb02e","k":.88,"garis":.7}],lakon={"lambat":[[.815,.90,.30],[3.98,4.30,.40]]})
# 5 usai
sc(3.2,[u(.0,"kiri","usai")],[b(0,"kiri","badan",[2.6,2.2],miring=[.06,.02]),b(1.02,"kiri","mata",[.95,.66],miring=[.0,.05],ayun=.3,pandang=.02),b(2.1,"kiri","badan",[3.4,4.6],dy=.2,gerak="cepat")],K(0),keluar=.45)
json.dump({"gaya":"sinema","nama":"laga_kai","fps":24,"naskah":[],"durasi":round(t,2),"tanpaSubtitle":1,"modern":1,"hidup":1,"kaburGerak":1,"lebur":0.21,"musik":{"bpm":140,"fase":[[0,.25],[2.4,.9],[18.25,1],[22.35,.25]]},"musikDb":-20,"sfxDb":-1,"mantap":1,"tokoh":{"kai":kai},"adegan":A},open('laga2.json','w')); print('durasi',t)
