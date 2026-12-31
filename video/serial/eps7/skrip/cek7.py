"cek tembus benda: tiap tokoh disampel sepanjang bidikan terhadap dinding gedung dan properti atap"
import json,math
K=json.load(open('eps7.json'))
def lerp(L,t):
    if not L: return 0
    if t<=L[0][0]: return L[0][1]
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*((t-a[0])/max(1e-6,b[0]-a[0]))
    return L[-1][1]
for sh in K['bidikan']:
    G=[b for b in sh['benda'] if b['jenis']=='gedungLaga']; kena={}
    for o in sh['aktor']:
        for k in range(int(sh['dur']*10)+1):
            t=k/10
            if 'jalur' in o:
                J=o['jalur']; d=lerp(o.get('tempuh',[]),t); x,z=J[-1]
                for p,q in zip(J,J[1:]):
                    l=math.dist(p,q)
                    if d<=l: x,z=p[0]+(q[0]-p[0])*d/max(l,1e-6),p[1]+(q[1]-p[1])*d/max(l,1e-6); break
                    d-=l
            else:
                d=lerp(o.get('pindah',[]),t); a=math.radians(o['arah']); x,z=o['di'][0]+math.sin(a)*d,o['di'][1]+math.cos(a)*d
            y=o.get('y',0)+lerp(o.get('lompat',[]),t)
            for b in G:
                gx,gz=b['di']; q=b['isi']; w,d_,h=q['w'],q['d'],q['h']
                if abs(x-gx)<w/2+.15 and abs(z-gz)<d_/2+.15 and y<h-.7: kena.setdefault((o['nama'],'dinding'),round(t,1))
                for px,pz,r,tg in ((gx+w*.36,gz-d_*.34,.65,.8),(gx-w*.42,gz+d_*.3,.4,2.2)):
                    if math.hypot(x-px,z-pz)<r and h-.2<=y<h+tg: kena.setdefault((o['nama'],'properti'),round(t,1))
    if kena: print(sh['nama'],kena)
