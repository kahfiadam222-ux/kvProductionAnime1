import json
b=lambda t,ikut,ke,lebar,**k:dict(t=t,ikut=ikut,ke=ke,lebar=lebar,**k)
KI,KA='kiri','kanan'
# (kiri, kanan, tempat evo 2, tempat evo 3, pemenang evo 2, pemenang evo 3, jurus)
DUEL=[("guntur","wira","tempa","halilintar@b",KA,KI),("tirta","bara","basal","arus",KA,KI),("bayu","salju","beku","layang",KA,KI),("upas","kawah","upas","kawah@b",KA,KI),
("mira","malam","kaca","gerhana",KA,KI),("surya","gema","gema","zenit",KA,KI),("rimba","dalang","suluh","tajuk",KA,KI),("liuk","baja","pita","panggung",KA,KI)]
HILANG={'guntur','mira','malam','bayu','surya','gema'}; GS={}
A=[];K=[];t=0
J=lambda t,s,j,**k: dict(t=t,siapa=s,jurus=j,**k); R=lambda t,s,r,**k: dict(t=t,siapa=s,reaksi=r,**k)
elak=['elakGuling','elakLompat','elakKayang','elakSamping']
for n,(p,q,l2,l3,m2,m3) in enumerate(DUEL):
    for nb,tp,m in ((2,l2,m2),(3,l3,m3)):
        id_={KI:p,KA:q}; k=KA if m==KI else KI; akhir=nb==3; o=.62
        L={s:{"id":id_[s],"x":(-3.6 if s==KI else 3.6)+GS.get(tp,0),"bentuk":nb,"y":3.2,"pose":"layang"} for s in (KI,KA)}; L["dampak"]=1
        U=[R(0,KI,'loncatMasuk'),R(0,KA,'loncatMasuk'),dict(t=.5,siapa=KI,bangkit=1),dict(t=.5,siapa=KA,bangkit=1)]
        jk=lambda s,lain: 'kelebat' if id_[s] in HILANG else lain
        if nb==2: U+=[J(o+.30,k,jk(k,'terobos'),balas=elak[n%4],dampak=False),J(o+1.75,m,'udara' if n%2 else 'alir',balas='kena')]; dur=o+3.75
        else: U+=[J(o+.35,k,['alir','terobos'][n%2],balas=elak[(n+2)%4],dampak=False),J(o+1.70,m,jk(m,'udara'),balas='kena')]; dur=o+4.75
        if not akhir: U+=[R(dur-.42,KI,'loncatKeluar',arah=1),R(dur-.42,KA,'loncatKeluar',arah=1)]
        L['urut']=U; sg=1 if (n+nb)%2 else -1; S=[x['t'] for x in U if 'jurus' in x]
        bid=[b(0,"dua","badan",[4.6,3.9],dy=[.9,.1],miring=[.06,-.02],pandang=-.15,pakai='cambuk'),
             b(round(S[0]-.12,3),"dua","badan",([3.7,3.4] if nb==2 else [3.8,3.5]),dy=[.15,.0],miring=[.05*sg,-.03*sg],pandang=.06,alir=.42,ayun=.7),
             b(round(S[1]-.12,3),"dua","badan",[3.9,3.7] if nb==2 else [4.4,4.6],dy=[.15,.1],miring=[-.04*sg,.03*sg],pandang=-.18,alir=.42,ayun=.7)]
        if akhir: bid.append(b(round(S[1]+1.05,3),"dua","badan",[4.9,5.4],dy=.25,miring=[.02*sg,.0],pandang=-.10,alir=.55))
        else: bid.append(b(dur-.34,"dua","badan",[4.6,5.0],dx=[.2,1.4],dy=[.4,1.6],miring=[0,-.08],pandang=-.1,alir=.3))
        A.append({"mulai":round(t,3),"latar":"dunia:"+tp,"wargaBawaan":0,"burung":0,"udara":"debu","fokus":4.5,"lakon":L,"bidik":bid,"kejar":.5,"_aksi":dur}); K.append([p,q,nb,tp]); t+=dur
json.dump({"A":A,"K":K},open('uj/laga8_mentah.json','w')); print(len(A),round(t,1))
