import json
b=lambda t,ikut,ke,lebar,**k:dict(t=t,ikut=ikut,ke=ke,lebar=lebar,**k)
# (bintang, lawan, jurus, waktu kena, latar, pasif)
D=[("guntur","bara","tigaTaring",.60,"halilintar",0),("bara","salju","seretApi",.56,"basal",0),("bayu","wira","gandaKibas",.76,"layang",0),("tirta","kawah","pasang",.83,"arus",0),
("rimba","guntur","akarNaik",.58,"tajuk",0),("upas","baja","gigitUlar",1.10,"upas",0),("mira","bara","seretApi",.56,"kaca",1),("liuk","rimba","akarNaik",.58,"panggung",1),
("wira","surya","sapuPalu",.73,"tempa",0),("salju","bayu","barisEs",.56,"beku",0),("surya","malam","satuPanah",.58,"zenit",0),("malam","surya","sabitGelap",.68,"gerhana",0),
("kawah","upas","belah",.56,"kawah",0),("dalang","tirta","tigaIsyarat",1.32,"suluh",0),("baja","dalang","empat",.79,"pita",0),("gema","guntur","tiru",.81,"gema",0)]
A=[]; K=[]; t=0
for bintang,lawan,j,tk,latar,pasif in D:
    for lv in (1,3):
        dur=round(.2+tk+(1.55 if lv==1 else 2.0),2); h=.2+tk
        kiri,kanan=(lawan,bintang) if pasif else (bintang,lawan)
        L={"kiri":{"id":kiri,"x":-1.4,"bentuk":1 if pasif else lv},"kanan":{"id":kanan,"x":1.4,"bentuk":lv if pasif else 1},"urut":[{"t":.2,"siapa":"kiri","jurus":j}],"dampak":1}
        lb=[3.2,3.0] if lv==1 else [4.1,3.9]
        bid=[b(0,"dua","badan",[x+.4 for x in lb],dy=.2,miring=[.03,-.02],pandang=-.15),b(h-.05,"dua","badan",lb,dy=.25 if lv==3 else .1,miring=[-.05,.03],pandang=-.12,alir=.3)]
        A.append({"mulai":round(t,3),"latar":"dunia:"+latar,"wargaBawaan":0,"burung":0,"udara":"debu","fokus":4.5,"lakon":L,"bidik":bid,"kejar":.45})
        K.append([round(t,3),round(t+dur,3),bintang,lv,lawan]); t+=dur
json.dump({"gaya":"sinema","nama":"dampak_kekuatan","fps":24,"naskah":[],"durasi":round(t,2),"tanpaSubtitle":1,"modern":1,"hidup":1,"kaburGerak":1,"lebur":0.15,"musik":{"bpm":140,"fase":[[0,.4],[1.4,.9],[round(t-1.2,2),.3]]},"musikDb":-21,"sfxDb":-1,"mantap":1,"adegan":A},open('laga6.json','w'))
json.dump(K,open('laga6_label.json','w')); print(len(A),'adegan',round(t,2),'dtk')
