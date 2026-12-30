"""Pisahkan rumpun tanaman Poly Haven (satu berkas berisi beberapa rumpun) dan ringankan tunggul. Hasil: jadi/<nama>_<i>.glb"""
import os; from pohon import *; from scipy.ndimage import label
D=os.environ['MODEL']+'/'
def glb(n):
    b=open(D+n+'.glb','rb').read(); k=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+k]); o=28+k
    def a(i,t,m): q=g['accessors'][i]; v=g['bufferViews'][q['bufferView']]; return np.frombuffer(b,t,q['count']*m,o+v['byteOffset']).reshape(-1,m)
    def im(i): v=g['bufferViews'][g['images'][g['textures'][i]['source']]['bufferView']]; return Image.open(io.BytesIO(b[o+v['byteOffset']:o+v['byteOffset']+v['byteLength']]))
    p=g['meshes'][g['nodes'][0]['mesh']]['primitives'][0]; m=g['materials'][p['material']]; A=p['attributes']; return a(A['POSITION'],np.float32,3).astype(float),a(A['NORMAL'],np.float32,3).astype(float),a(A['TEXCOORD_0'],np.float32,2).astype(float),a(p['indices'],np.uint32,1).reshape(-1,3).astype(np.int64),im(m['pbrMetallicRoughness']['baseColorTexture']['index']),im(m['normalTexture']['index']).convert('RGB')
for n,k,h in(('fern_02','pakis',.02),('flower_empodium','bunga',.015),('shrub_sorrel_01','semanggi',.008),('weed_plant_02','rumputliar',.03)):
    P,N_,U,I,g,gn=glb(n); lo=P.min(0); q=np.floor((P-lo)/h).astype(int); G=np.zeros((q[:,0].max()+1,q[:,2].max()+1),bool); 
    for c in(P[I].mean(1),P[I[:,0]]*.5+P[I[:,1]]*.5,P[I[:,1]]*.5+P[I[:,2]]*.5): w=np.floor((c-lo)/h).astype(int); G[w[:,0],w[:,2]]=1
    G[q[:,0],q[:,2]]=1; L,m=label(G,np.ones((3,3))); t=np.floor((P[I].mean(1)-lo)/h).astype(int); l=L[t[:,0],t[:,2]]; besar=[i for i in np.argsort(-np.bincount(l,minlength=m+1)) if i and (l==i).sum()>60][:4]; print(n,m,[int((l==i).sum()) for i in besar])
    for j,i in enumerate(besar):
        J=I[l==i]; u,b=np.unique(J,return_inverse=True); X=P[u]; c=(X.min(0)+X.max(0))/2; X=X-[c[0],X[:,1].min(),c[2]]; H=X[:,1].max(); tulis(f'jadi/{k}_{j}.glb',[(k,X,N_[u]*.5+np.array([0,.6,0]),U[u],b.reshape(-1,3),g,None,True)],0)
P,N_,U,I,g,gn=glb('tree_stump_01'); X,V,J=batang(dict(P=P,uv=U,I=I),2600); tulis('jadi/tunggul_0.glb',[('tunggul',X,normal(X,J),V,J,g.convert('RGB'),gn,False)],0)
