from pohon import *
for keluar,node in(('menara','tower_round'),('dinding','wall_thin_straight_02'),('gerbang','wall_thin_gate_01')):
    B=baca('modular_fort_01',node); A=np.concatenate([p['P'] for p in B]); lo,hi=A.min(0),A.max(0); g=np.array([(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2]); print(keluar,(hi-lo).round(2))
    bag=[]
    for p in B: P,U,I=rapat(p['P']-g,p['uv'],p['I']); n=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); X=P[I].reshape(-1,3); N3=np.repeat(n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12),3,0); bag.append((p['nama'],X,N3,U[I].reshape(-1,2),np.arange(len(X)).reshape(-1,3),Image.open(p['im']).convert('RGB').resize((768,768)),Image.open(p['nm']).convert('RGB').resize((768,768)),False))
    tulis(f'jadi/benteng_{keluar}.glb',bag,768)
