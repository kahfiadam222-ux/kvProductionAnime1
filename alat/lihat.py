# lembar gerak semua jurus: lihat.py id[,id] [jurus] -> satu gambar per jurus
import json,subprocess,sys,os,re
S='/tmp/claude-0/s/171780634141/scratchpad'; K='/home/user/kartun-kisah'
D=json.loads(subprocess.run(['node','--input-type=module','-e',f"""
import {{GAYA}} from '{K}/engine/jurus.js'; const o={{}}; for(const [i,G] of Object.entries(GAYA)) for(const [j,f] of Object.entries(G.jurus)) {{ const g=f({{D:2.4,z:1}}); (o[i]??={{}})[j]={{lama:g.lama,kena:(g.kena||[]).map(q=>q[0])}}; }} console.log(JSON.stringify(o));"""],capture_output=True,text=True).stdout)
ids=sys.argv[1].split(','); pil=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else None
latar=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
lawan={'guntur':'bayu','bayu':'guntur','bara':'tirta','tirta':'bara','wira':'salju','salju':'wira','surya':'malam','malam':'surya','rimba':'kawah','kawah':'rimba','mira':'upas','upas':'mira','baja':'liuk','liuk':'baja','dalang':'baja','gema':'bara'}
lt={'guntur':'badai','bayu':'badai','bara':'gerbang','tirta':'gerbang','wira':'puncak','salju':'puncak','surya':'gerhana','malam':'gerhana','rimba':'rimba','kawah':'rimba','mira':'balairung','upas':'balairung','baja':'gelanggang','liuk':'gelanggang','dalang':'hampa','gema':'hampa'}
adg=[];T=[];t0=0;nm=[]
for i in ids:
    for j,q in D[i].items():
        if pil and j not in pil: continue
        a=.15; L=q['lama']+.5; u={'t':a,'siapa':'kiri','jurus':j}
        adg.append({'t0':round(t0,3),'latar':latar.get(i,lt[i]),'udara':'bersih','lakon':{'kiri':{'id':i,'x':-1.2},'kanan':{'id':lawan[i],'x':1.2},'urut':[u],'hentiOtomatis':False}})
        n=12; ks=[a+.02]+[a+k+d for k in q['kena'] for d in(-.045,.03)]; sisa=n-len(ks); ks+= [a+q['lama']*(m+.5)/max(1,sisa) for m in range(max(0,sisa))]; ks=sorted(set(round(x+t0,2) for x in ks))[:n]
        for k in ks: T.append(k)
        nm.append((i,j,len(ks))); t0+=L
json.dump({'gaya':'sinema','fps':24,'durasi':round(t0,2),'adegan':adg},open(f'{S}/lihat.json','w'))
from concurrent.futures import ThreadPoolExecutor
W=min(3,len(nm)); pot=[[] for _ in range(W)]; k=0
for x,(i,j,m) in enumerate(nm): pot[x%W]+=T[k:k+m]; k+=m
def jalan(q):
    if q[1]: r=subprocess.run(['node',K+'/scripts/render.mjs',S+'/lihat.json','--draft','--still',','.join(map(str,q[1])),'--out',f'{S}/lihat'],capture_output=True,text=True); print((r.stdout+r.stderr)[-600:])
subprocess.run(['rm','-rf',f'{S}/lihat'])
with ThreadPoolExecutor(W) as e: list(e.map(jalan,enumerate(pot)))
from PIL import Image
k=0; w,h=300,533; cut=(0,150,300,430)
for i,j,m in nm:
    im=Image.new('RGB',(6*w,((m+5)//6)*(cut[3]-cut[1])))
    for x,t in enumerate(T[k:k+m]):
        f=f'{S}/lihat/f_{t:.2f}.png'
        if os.path.exists(f): im.paste(Image.open(f).convert('RGB').resize((w,h)).crop(cut),(x%6*w,x//6*(cut[3]-cut[1])))
    im.save(f'{S}/l_{i}_{j}.jpg',quality=86); k+=m
print([f'{i}_{j}' for i,j,m in nm])
