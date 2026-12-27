import json,glob
C='/home/user/kartun-kisah/contoh/'
def ubah(files,f):
    for p in files:
        e=json.load(open(p)); A=e['adegan']; f(A,e); json.dump(e,open(p,'w'),ensure_ascii=False,indent=1 if 'contoh' in p else None); print(p,len(A))
def v2(A,e):
    H={0:[[0,8],[1.6,40],[2.6,62]],8:[[0,70],[2.6,40]],9:[[0,80],[3,30]],10:62,11:62,12:[[0,78],[1.2,50]],13:20,14:[[0,20],[3,45]],15:[[0,20],[1.1,82],[2.7,76]],16:[[0,60],[1.9,20]],17:[[0,30],[1.5,70]],18:[[0,75],[2.2,45]],19:[[0,-100],[1.0,-100],[1.7,-150]],24:[[0,15],[1.5,70]],25:[[0,80],[1.4,30]],27:[[0,20],[2.6,72]],28:[[0,72],[1.4,86]],30:[[0,80],[3,88]]}
    for i,h in H.items():
        k=[w for w in A[i].get('warga',[]) if w.get('tokoh')=='kai']; assert k,i; k[0]['hadap']=h
    k=[w for w in A[6]['warga'] if w.get('tokoh')=='ayah'][0]; k['hadap']=[[0,20],[4,75]]
    k=[w for w in A[7]['warga'] if w.get('tokoh')=='ibu'][0]; k['hadap']=[[0,40],[3,85]]
ubah([C+'serial_2_kai_dari_dlaga.json','v2/o/video2_kai_dari_dlaga_siap.json'],v2)
def v3(A,e):
    for a in A:
        for t in a.get('tokoh',[]): t['hadap']=[[0,-60],[.9,20],[2.6,50]]
ubah([C+'transformasi.json','v3/o/transformasi_16_petarung_siap.json'],v3)
def v1(A,e):
    n=0
    for a in A:
        for t in a.get('tokoh',[]): t['hadap']=[[0,-70 if n%2 else 200],[.75,38 if n%2 else 62],[1.7,68]]; n+=1
    print(n)
ubah([C+'serial_1_asal_usul_dunia.json','v1/o/video1_asal_usul_dunia_siap.json'],v1)
