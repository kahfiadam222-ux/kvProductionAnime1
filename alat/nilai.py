import json,sys,glob,numpy as np
from collections import defaultdict
f=sys.argv[1]; D=[]
for g in sorted(glob.glob(f.replace('.json','_lengan*.json'))): D+=json.load(open(g))
RK=float(sys.argv[2]); r=defaultdict(lambda:[0,0,0,0]); ct=defaultdict(list); pv={}
seg=lambda p,a,b:(lambda u:np.linalg.norm(p-(a+(b-a)*u)))(np.clip(np.dot(p-a,b-a)/(np.dot(b-a,b-a)+1e-9),0,1))
for T,i,s,SK,TG,kep,H,cd in D:
    k=np.array([*kep,0.]); h=np.array([*H,0.]); up=np.array([-np.sin(cd),np.cos(cd),0]); 
    for j in(0,1):
        e,t=np.array(SK[j]),np.array(TG[j]); q=r[(i,s)]; q[3]+=1
        if seg(k,e,t)<RK-1.5: q[0]+=1; ct[(i,s,'kepala')].append(T)
        b=min(seg(h+up*v,e,t) for v in(6,14,22,30,38)); 
        if b<6.0: q[1]+=1; ct[(i,s,'badan')].append(T)
        o=pv.get((i,j))
        if o and 0<T-o[0]<.14 and np.linalg.norm(t-o[2])<14 and np.linalg.norm(e-o[1])>22: q[2]+=1; ct[(i,s,'siku loncat')].append(T)
        pv[(i,j)]=(T,e,t)
print(f,'total [tembus kepala, tembus badan, siku loncat, sampel]',np.sum(list(r.values()),0))
for k,v in sorted(ct.items(),key=lambda q:-len(q[1])): print(k,len(v),sorted(set(round(x,1) for x in v))[:22])
