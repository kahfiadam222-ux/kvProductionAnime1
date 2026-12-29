import json,math
d=json.load(open('serial_eps5.json'))
exec(open('dasar6.py').read().split("def layar")[1].join(["def layar",""]).split("def rapikan")[0])
for a in d['adegan']:
    q=a.get('drone')
    if not q: continue
    K=q['kamera']['kunci']; by={x['nama']:x for x in q['aktor']}; out=[]
    for j,k in enumerate(K):
        R=[]
        for x in q['aktor']:
            y=dict(x)
            if x.get('pindah'):
                m=0
                for p in x['pindah']:
                    if p[0]<=k['t']+.01: m=p[1]
                r=math.radians(x['arah']); y['di']=[x['di'][0]+m*math.sin(r),x['di'][1]+m*math.cos(r)]
            by[x['nama']]=y
        for y in by.values():
            z=layar(None,y,k,by)
            if z and z[1]>-1 and z[0]<1: R.append((y['nama'],*[round(v,2) for v in z]))
        for r in R:
            if r[1]<-1.02 or r[2]>1.02: out.append(f"{'AB'[j]} tepi {r[0]} {r[1]}..{r[2]} d{r[3]}")
        for i in range(len(R)):
            for h in range(i): 
                o=min(R[i][2],R[h][2])-max(R[i][1],R[h][1])
                if o>.12: out.append(f"{'AB'[j]} tumpuk {R[h][0]}/{R[i][0]} {o:.2f}")
    if out: print(q['nama'],'|',' ; '.join(out))
