import json,urllib.request,sys,os
from concurrent.futures import ThreadPoolExecutor as P
def g(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-client/1.0'}),timeout=300).read()
        except Exception as e: err=e
    raise err
def satu(a):
    p,u=a
    if not os.path.exists(p): os.makedirs(os.path.dirname(p),exist_ok=True); b=g(u); open(p+'.t','wb').write(b); os.rename(p+'.t',p)
J=[]
for n in sys.argv[1:]:
    d=json.loads(g('https://api.polyhaven.com/files/'+n))['gltf']['1k']['gltf']; J.append((f'asli/{n}/{n}.gltf',d['url'])); J+=[(f'asli/{n}/{k}',v['url']) for k,v in d['include'].items()]
list(P(6).map(satu,J)); print('selesai',len(J))
