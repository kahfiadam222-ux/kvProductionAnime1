import * as T from '../kk_set/engine/lib/three.module.js'; const V=(...a)=>new T.Vector3(...a), k=(...L)=>new T.CatmullRomCurve3(L.map(q=>V(...q)));
const W0=[44,80,0], c0=k(W0,[56,66,2.5],[64,46,5],[72,12,14],[72,-30,16]), c1=k(W0,[34,56,-2],[20,30,-4],[6,4,-2],[8,-34,4]);
for (const u of [0,.3,.6,1]) console.log(u,[0,.25,.5,.75,1].map(v=>{const lk=1-.41*(4*v*(1-v))**.8*u*u; const p=c0.getPoint(u*lk).lerp(c1.getPoint(u*lk),v); return p.toArray().map(x=>+x.toFixed(0)).join(',')}).join(' | '));
