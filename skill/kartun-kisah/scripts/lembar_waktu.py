#!/usr/bin/env python3
"""Lembar waktu (timing chart) + onion skin sebelum render penuh.
  python3 lembar_waktu.py laga.json keluar/            cetak gambar/dtk dan lama tahan tiap bidikan, tulis keluar/onion.json
  node drone.mjs keluar/onion.json --lihat keluar/png --ukuran 270x480 --pekerja 4
  python3 lembar_waktu.py laga.json keluar/ --gabung   tumpuk siluet pose berurutan (kamera dikunci) jadi satu lembar"""
import json,sys,os,copy,glob
F=24; ep=json.load(open(sys.argv[1])); K=sys.argv[2]; os.makedirs(K,exist_ok=True); fl=lambda x:int(x+1e-4)
def henti(H,t):
    for a,h in sorted(H,reverse=True):
        h/=F; c=4/F
        if t<a-1e-4: continue
        if t<a+h-1e-4: return a,1,a
        if t<a+h+c: return a+(t-a-h)*(h+c)/c,0,a
        break
    return t,0,-1
def pas(t,n,I):
    a=0
    for m,b,k in I:
        if m-1e-4<=t<b-1e-4: a=m;n=k;break
        if t>=b-1e-4: a=max(a,b)
    return a+fl((t-a)*F/n)*n/F
def pose(S):
    H=S.get('henti') or [[g[0],4 if g[2]>=.08 else 3] for g in S.get('guncang',[]) if g[2]>=.06]; O=[]
    for i in range(round(S['dur']*F)):
        m,b,lo=henti(H,i/F); O.append(round(m if b else max(lo,pas(m,2,S.get('irama',[]))),4))
    return O
L=[]
for x in ep['adegan']:
    S=x['drone']; P=pose(S); g=[]; 
    for p in P:
        if g and g[-1][0]==p: g[-1][1]+=1
        else: g.append([p,1])
    mundur=[a for a,b in zip(P,P[1:]) if b<a-1e-6]
    print(f"{S['nama']:13s} {len(g):3d} gambar / {len(P):3d} = {len(g)/len(P)*F:4.1f} per dtk | "+' '.join(str(n) for _,n in g)+(f'  MUNDUR {mundur}' if mundur else ''))
    n=[]; i=0
    for p,c in g: n.append(i/F); i+=c
    kena=[t for t,_ in S.get('henti',[])]; pilih=[t for t in n if not kena or any(-.26<t-k<.13 for k in kena)][:12] or n[:6]
    q=copy.deepcopy(S); k=S['kamera']; q['lihat']=[round(t+.0004,4) for t in pilih]; q['fps']=60; q.pop('gambarBentur',None); q['guncang']=[]
    if kena:
        kk=k['kunci']; j=min(range(len(kk)),key=lambda a:abs(kk[a]['t']-kena[0])); q['kamera']={**k,'goyang':0,'kunci':[{**kk[j],'t':0},{**kk[j],'t':9}]}
        L.append(q)
if '--gabung' not in sys.argv: json.dump(dict(tokoh=ep['tokoh'],bidikan=L),open(K+'/onion.json','w'))
else:
    from PIL import Image,ImageChops
    G=[]
    for q in L:
        f=sorted(glob.glob(f"{K}/png/{q['nama']}_*.png")); a=None
        for i,p in enumerate(f):
            im=Image.open(p).convert('RGB'); im=Image.blend(im,Image.new('RGB',im.size,(255,255,255)),.62*(1-i/max(1,len(f)-1))); a=im if a is None else ImageChops.darker(a,im)
        G.append(a)
    w,h=G[0].size; o=Image.new('RGB',(w*len(G),h)); [o.paste(a,(i*w,0)) for i,a in enumerate(G)]; o.save(K+'/onion.jpg',quality=90)
