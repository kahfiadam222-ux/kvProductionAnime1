import re
E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for a,b,*n in L:
        n=n[0] if n else 1
        assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
    open(E+f,'w').write(s)
open(E+'proporsi.js','w').write('''// Proporsi tubuh tiap tokoh. t tinggi seluruh badan, kp ukuran kepala, l lebar bahu, d tebal badan, lg tebal lengan, kk tebal kaki,
// pg pinggang (kurang dari 0 ramping, lebih dari 0 berisi), dd bidang dada, ot lekuk otot, sp bayangan otot pada baju/kulit, tg ukuran tangan.
const B = { t: 1, kp: 1, l: 1, d: 1, lg: 1, kk: 1, pg: 0, dd: 0, ot: 1, sp: 1, tg: 1 };
export const PROPORSI = {
  // tinggi kurus
  dalang: { t: 1.08, kp: .85, l: .90, d: .86, lg: .84, kk: .86, pg: -.02, ot: .5 },
  upas: { t: 1.07, kp: .86, l: .92, d: .88, lg: .87, kk: .88, pg: -.02, ot: .6 },
  liuk: { t: 1.05, kp: .86, l: .90, d: .92, lg: .84, kk: .92, pg: -.05, ot: .8 },
  // sangat sixpack
  rimba: { t: 1.04, kp: .86, l: 1.10, d: 1.03, lg: 1.12, kk: 1.05, pg: -.07, dd: .09, ot: 1.5, sp: 1.6 },
  baja: { t: 1.05, kp: .86, l: 1.13, d: 1.06, lg: 1.15, kk: 1.07, pg: -.05, dd: .09, ot: 1.5, sp: 1.6 },
  bara: { t: 1.01, kp: .88, l: 1.06, d: 1, lg: 1.06, kk: 1.02, pg: -.07, dd: .06, ot: 1.4, sp: 1.5 },
  // bodygoals: bahu dan pinggul seimbang, pinggang ramping
  guntur: { t: 1.02, kp: .87, l: 1.05, d: .97, lg: 1.0, kk: 1, pg: -.07, dd: .05, ot: 1.2, sp: 1.2 },
  salju: { t: 1, kp: .88, l: .94, d: .98, lg: .88, kk: 1.03, pg: -.10, dd: .02, ot: 1.1 },
  surya: { t: 1.02, kp: .87, l: .97, d: .98, lg: .92, kk: 1.04, pg: -.10, dd: .03, ot: 1.2 },
  kawah: { t: 1.03, kp: .87, l: 1.03, d: 1, lg: 1.0, kk: 1.08, pg: -.09, dd: .04, ot: 1.4, sp: 1.4 },
  // sedikit berisi, tetap kencang
  wira: { t: 1.08, kp: .88, l: 1.12, d: 1.13, lg: 1.14, kk: 1.12, pg: .10, dd: .03, ot: .8 },
  tirta: { t: .99, kp: .91, l: 1.04, d: 1.07, lg: 1.05, kk: 1.07, pg: .08, dd: .01, ot: .6 },
  // agak pendek
  bayu: { t: .94, kp: .93, l: .98, d: .97, lg: .96, kk: 1, pg: -.03, ot: 1.2 },
  malam: { t: .93, kp: .94, l: .90, d: .93, lg: .84, kk: .94, pg: -.06, ot: .7 },
  mira: { t: .94, kp: .93, l: .92, d: .96, lg: .88, kk: 1, pg: -.07, ot: .9 },
  gema: { t: .98, kp: .89, l: .92, d: .92, lg: .86, kk: .94, pg: -.07, ot: .9 },
};
export const proporsi = (id, d) => ({ ...B, ...(d?.proporsi || PROPORSI[id]) });
''')
s=open(E+'petarung.js').read()
m=re.search(r"export const TOKOH = \{.*?\n\};\n",s,re.S); assert m
blok=m.group(0).replace("besar: 1.08,","").replace(", besar: 1.08","")
assert 'besar' not in blok,blok[blok.index('besar')-40:][:80]
s=s.replace(m.group(0),blok+"for (const i in PROPORSI) if (TOKOH[i]) { TOKOH[i].besar = PROPORSI[i].t; TOKOH[i].proporsi = PROPORSI[i]; }\n")
i=s.index("import "); s=s[:i]+"import { PROPORSI } from './proporsi.js';\n"+s[i:]
open(E+'petarung.js','w').write(s)
ed('tubuh3d.js',[
 ("import { BenangJari } from './benangjari.js';","import { BenangJari } from './benangjari.js';\nimport { proporsi } from './proporsi.js';"),
 ("super(id, d); this.C = C;","super(id, d); this.C = C; this.pp = proporsi(id, d0);"),
 ("ototBadan(k, X, Y, C.otot ?? .6, C.ototTerang)","ototBadan(k, X, Y, min(1.3, (C.otot ?? .6) * (d.proporsi?.sp ?? 1)), C.ototTerang)"),
 ("ot = this.otot ?? (this.otot = /^w\\d/.test(this.id) ? .35 : 1), bx = 1 + ot * (","pp = this.pp, bk = pp.pg * E(.30, .20) * (pp.pg > 0 ? 1.15 : 1), ot = this.otot ?? (this.otot = /^w\\d/.test(this.id) ? .35 : 1), bx = 1 + bk * (pp.pg > 0 ? .5 + .7 * max(0, cos(a)) : .7) + pp.dd * E(.76, .15) * (.5 + .5 * cos(a)) + ot * ("),
 ("bz = 1 + ot * (-.15","bz = 1 + bk + pp.dd * E(.80, .16) + ot * (-.15"),
 ("A.badan.rotation.x = mr; A.badan.updateMatrix();","A.badan.rotation.x = mr; A.badan.scale.set(this.pp.d, 1, this.pp.l); A.badan.updateMatrix();"),
 ("zT = (d.tangan || 1.2) * (1 +","zT = (d.tangan || 1.03) * this.pp.tg * (1 +"),
 ("(u) => 2.9 - .35 * u); TG","(u) => (2.9 - .35 * u) * this.pp.lg); TG"),
 ("(u) => 3.2 - .2 * u); const q = A.sepatu","(u) => (3.2 - .2 * u) * this.pp.kk); const q = A.sepatu"),
 ("A.kepala.G.position.set(R.kep[0], R.kep[1], 0); if (mr)","{ const kp = this.pp.kp, e = RK * (1 - kp) * .92; A.kepala.G.scale.setScalar(kp); A.kepala.G.position.set(R.kep[0] - e * R.up[0], R.kep[1] - e * R.up[1], 0); } if (mr)"),
])
s=open(E+'busana3d.js').read()
a="const otot = (pada, s, r, k = 1) => {"; assert s.count(a)==1
s=s.replace(a,"let PP = { lg: 1, kk: 1, ot: 1 };\nconst otot = (pada, s, r, k = 1) => { k *= PP.ot; r *= PP[pada === 'kaki' ? 'kk' : 'lg'];")
m=re.search(r"\n  atur\(\{[^)]*\}\) \{",s); assert m,'atur'
s=s.replace(m.group(0),m.group(0)+" PP = this.tb0.pp || PP;",1)
a="constructor(tb, A) {"; assert s.count(a)==1; s=s.replace(a,a+" this.tb0 = tb;")
open(E+'busana3d.js','w').write(s)
# tangan ramping dan sederhana
ed('tangan3d.js',[
 ("tabung(P, R, V(sin(min(c1","tabung(P, R.map((v) => v * .80), V(sin(min(c1"),
 ("tabung(P, R, b.clone()","tabung(P, R.map((v) => v * .82), b.clone()"),
 ("hy = campur(2.15, 3.30, halus(0, .62, u))","hy = campur(1.85, 2.98, halus(0, .62, u))"),
 ("hz = campur(1.75, 1.42, u)","hz = campur(1.38, 1.02, u)"),
 ("z -= bj * (1.0 + .5 * sl); z -= bk * .5;","z -= bj * (.55 + .4 * sl); z -= bk * .22;"),
 ("y += bj * .75 *","y += bj * .45 *"),
 ("1 - .22 * w","1 - .08 * w"),("1 - .46 * w","1 - .17 * w"),("1 - .50 * w","1 - .19 * w"),
 ("m.scale.set(k ? .62 : .74, k ? .50 : .62, .16)","m.scale.set(k ? .50 : .60, k ? .38 : .48, .12)"),
])
ed('jurus.js',[("besarL: 1.45","besarL: .38")]); ed('benangjari.js',[("1.65 * z * dn","1.15 * z * dn"),("3.1 * z * dn","2.1 * z * dn")])
