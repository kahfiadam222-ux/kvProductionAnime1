"""Pohon Poly Haven -> GLB ringan. python3 pohon.py nama:node:keluar ...  Menghasilkan <keluar>_0 (dekat), _1 (sedang), _2 (jauh)."""
import json,sys,io,struct,numpy as np,fast_simplification as fs
from PIL import Image
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
sys.path.insert(0,'../gabung/skill/kartun-kisah/scripts'); from polyhaven import matriks
TP={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32}; N={"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4}
def baca(nama,node):
    D=f'asli/{nama}/'; g=json.load(open(D+nama+'.gltf')); B=[np.memmap(D+b['uri'],np.uint8,'r') for b in g['buffers']]
    def data(i):
        a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; t=np.dtype(TP[a['componentType']]); n=N[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride',t.itemsize*n); return np.array(np.ndarray((a['count'],n),t,B[v['buffer']],o,(s,t.itemsize)))
    q=next(n for n in g['nodes'] if 'mesh' in n and node in n['name']); M=matriks(q); R=[]
    for p in g['meshes'][q['mesh']]['primitives']:
        m=g['materials'][p['material']]; im=g['images'][g['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]['uri']
        nm=g['images'][g['textures'][m['normalTexture']['index']]['source']]['uri']
        R.append(dict(nama=m['name'],P=data(p['attributes']['POSITION'])@M[:3,:3].T+M[:3,3],uv=data(p['attributes']['TEXCOORD_0']).astype(float),I=data(p['indices']).reshape(-1,3).astype(np.int64),im=D+im,nm=D+nm))
    return R
def pulau(I,n,P):
    # titik yang sama letaknya disatukan supaya satu daun = satu pulau
    k=np.round(P/2e-4).astype(np.int64); h=k[:,0]*73856093^k[:,1]*19349663^k[:,2]*83492791; _,w=np.unique(h,return_inverse=True); J=w[I]; m=w.max()+1
    c=coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),shape=(m,m)); _,l=connected_components(c,False); return l[J[:,0]]
def rapat(P,uv,I): u,b=np.unique(I,return_inverse=True); return P[u],uv[u],b.reshape(-1,3)
def daun(p,target,rng,kartu):
    """Tiap daun/ranting diganti satu kartu (4 titik) seukuran pulau aslinya; sebagian saja, dibesarkan supaya tajuk tetap penuh."""
    P,uv,I=p['P'],p['uv'],p['I']; l=pulau(I,len(P),P); o=np.argsort(l,kind='stable'); l,I=l[o],I[o]; mulai=np.r_[0,np.flatnonzero(np.diff(l))+1,len(l)]; n=len(mulai)-1; luas=np.diff(mulai); print('   ',p['nama'],'pulau',n,'segi/pulau',np.median(luas))
    k=min(n,target//kartu); pil=rng.permutation(n)[:k]; f=(n/k)**.5; f=min(f,p.get('maks',3.2)); OP,OU,OI=[],[],[]; c=0
    for i in pil:
        J=I[mulai[i]:mulai[i+1]]; a,b=np.unique(J,return_inverse=True); X=P[a]; U=uv[a]; ce=X.mean(0)
        if len(J)>kartu and len(a)>=4:   # bidang utama uv -> letak (kuadrat terkecil), lalu kartu persegi di uv
            A=np.c_[U,np.ones(len(U))]; S,*_=np.linalg.lstsq(A,X,rcond=None); a0,a1=U.min(0),U.max(0)
            if kartu==2: Q=np.array([[a0[0],a0[1]],[a1[0],a0[1]],[a1[0],a1[1]],[a0[0],a1[1]]]); T=np.array([[0,1,2],[0,2,3]])
            else:
                g=np.linspace(0,1,kartu//2+1); L=(a1-a0)[0]>(a1-a0)[1]; Q=np.array([[a0[0]+(a1-a0)[0]*(s if L else e),a0[1]+(a1-a0)[1]*(e if L else s)] for s in g for e in(0,1)]); T=np.array([q for j in range(kartu//2) for q in([2*j,2*j+1,2*j+3],[2*j,2*j+3,2*j+2])])
            Y=np.c_[Q,np.ones(len(Q))]@S
            if kartu>2: # lengkungkan mengikuti titik asli terdekat
                d=((Q[:,None]-U[None])**2).sum(2); w=1/(d+1e-5)**2; Y+=.8*((w[...,None]*(X-A@S)[None]).sum(1)/w.sum(1)[:,None])
            X,U,b=Y,Q,T
        else: b=b.reshape(-1,3)
        OP.append(ce+(X-ce)*f); OU.append(U); OI.append(b+c); c+=len(X)
    return np.concatenate(OP),np.concatenate(OU),np.concatenate(OI)
def batang(p,target,ambang=0):
    P,uv,I=p['P'],p['uv'],p['I']
    if ambang: # buang ranting kecil lebih dulu
        l=pulau(I,len(P),P); L=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1); s=np.bincount(l,L); besar=np.argsort(-s)[:ambang]; I=I[np.isin(l,besar)]
    P,uv,I=rapat(P,uv,I)
    if len(I)<=target: return P,uv,I
    # satukan titik kembar agar tidak robek, uv diambil dari titik asli terdekat
    k=np.round(P/1e-4).astype(np.int64); _,a,w=np.unique(k,axis=0,return_index=True,return_inverse=True); V,F=fs.simplify(P[a].astype(np.float32),w.ravel()[I].astype(np.int32),target_count=int(target),agg=5)
    sel=.0015
    while len(F)>target*1.35 and sel<.06:
        kk=np.round(V/sel).astype(np.int64); _,a2,w2=np.unique(kk,axis=0,return_index=True,return_inverse=True); G=w2.ravel()[F]; G=G[(G[:,0]!=G[:,1])&(G[:,1]!=G[:,2])&(G[:,0]!=G[:,2])]; G=np.unique(np.sort(G,1),axis=0,return_index=True)[1] if 0 else G; V=V[a2]; F=G; sel*=1.6
        if len(F)>target: V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_count=int(target),agg=7)
    from scipy.spatial import cKDTree; T=cKDTree(P); 
    # uv per segi: ambil dari segi asli terdekat supaya sambungan kulit tidak melar
    C=P[I].mean(1); tf=cKDTree(C); _,j=tf.query(V[F].mean(1)); X=V[F]; O=P[I[j]]; Uo=uv[I[j]]; e1,e2=O[:,1]-O[:,0],O[:,2]-O[:,0]; d11=(e1*e1).sum(1); d12=(e1*e2).sum(1); d22=(e2*e2).sum(1); dt=d11*d22-d12**2+1e-14; U=np.empty(X.shape[:2]+(2,))
    for q in range(3): r=X[:,q]-O[:,0]; a1=(r*e1).sum(1); a2=(r*e2).sum(1); s=np.clip((d22*a1-d12*a2)/dt,-6,6); t=np.clip((d11*a2-d12*a1)/dt,-6,6); U[:,q]=Uo[:,0]+s[:,None]*(Uo[:,1]-Uo[:,0])+t[:,None]*(Uo[:,2]-Uo[:,0])
    return X.reshape(-1,3),U.reshape(-1,2),np.arange(len(F)*3).reshape(-1,3)
def normal(P,I):
    k=np.round(P/1e-4).astype(np.int64); _,w=np.unique(k,axis=0,return_inverse=True); w=w.ravel(); n=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); A=np.zeros((w.max()+1,3))
    for q in range(3): np.add.at(A,w[I[:,q]],n)
    A=A[w]; return A/(np.linalg.norm(A,axis=1,keepdims=True)+1e-12)
def tulis(f,bag,px):
    bv,ac,im,tx,mt,ms,nd,b=[],[],[],[],[],[],[],bytearray()
    def t(x):
        while len(b)%4: b.append(0)
        bv.append(dict(buffer=0,byteOffset=len(b),byteLength=len(x))); b.extend(x); return len(bv)-1
    def gb(i,alfa):
        o=io.BytesIO(); (i.quantize(256,method=2,dither=0) if alfa else i).save(o,'PNG' if alfa else 'JPEG',**({} if alfa else dict(quality=88))); im.append(dict(bufferView=t(o.getvalue()),mimeType='image/png' if alfa else 'image/jpeg')); tx.append(dict(source=len(im)-1)); return dict(index=len(tx)-1)
    for nm,P,Nn,U,I,g,gn,alfa in bag:
        ix=[]
        for a,tp,ct in((P.astype(np.float32),'VEC3',5126),(Nn.astype(np.float32),'VEC3',5126),(U.astype(np.float32),'VEC2',5126),(I.ravel().astype(np.uint32),'SCALAR',5125)):
            q=dict(bufferView=t(a.tobytes()),componentType=ct,count=len(a),type=tp)
            if not ix: q|=dict(min=a.min(0).tolist(),max=a.max(0).tolist())
            ac.append(q); ix.append(len(ac)-1)
        m=dict(name=nm,pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=.9,baseColorTexture=gb(g,alfa)))
        if gn: m['normalTexture']=gb(gn,False)
        if alfa: m|=dict(alphaMode='MASK',alphaCutoff=.4)
        mt.append(m); ms.append(dict(primitives=[dict(attributes=dict(POSITION=ix[0],NORMAL=ix[1],TEXCOORD_0=ix[2]),indices=ix[3],material=len(mt)-1)])); nd.append(dict(mesh=len(ms)-1,name='daun' if alfa else 'batang'))
    while len(b)%4: b.append(0)
    j=json.dumps(dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(nd))))],nodes=nd,meshes=ms,materials=mt,textures=tx,images=im,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(b))])).encode(); j+=b' '*(-len(j)%4)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+bytes(b)); print(f,sum(len(q[4]) for q in bag),'segi',(28+len(j)+len(b))//1024,'KB')
