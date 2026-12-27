import re
def ed(f,R):
    s=open(f).read()
    for a,b in R:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
E='kk/engine/'
ed(E+'asap.js',[("i / N < .45 + .55 * mo","i / N < .14 + .86 * mo")])
ed(E+'hiasan.js',[("vec3 w = mix(w0, w1, smoothstep(.05, .55, a));","if (s.y > 0.) a = 0.; if (bn > 0.) a *= .25; vec3 w = mix(w0, w1, smoothstep(.05, .55, a));"),
 ("w = mix(w, w2, clamp(r, 0., 1.)); al = max(al, r); }\n  if (s.z","r = 0.; w = mix(w, w2, clamp(r, 0., 1.)); al = max(al, r); }\n  if (s.z")])
ed(E+'tubuh3d.js',[("import { Partikel, Aura, pakaiAura, momen } from './hiasan.js';","import { Partikel, Aura, pakaiAura, momen } from './hiasan.js'; import { AuraNyata, adaNyata } from './asap.js';"),
 ("if (pakaiAura(d.unsur)) {","if (adaNyata(d.unsur)) { A.nyata = new AuraNyata(d.unsur, nb); A.akar.add(A.nyata.grup); } if (/^(petir|manipulasi|cahaya)$/.test(d.unsur) || (pakaiAura(d.unsur) && !adaNyata(d.unsur))) {"),
 ("} else { A.partikel = new Partikel(d.unsur, nb);","} else if (!adaNyata(d.unsur)) { A.partikel = new Partikel(d.unsur, nb);"),
 ("if (A.aura) { A.aura.mesh.visible = !K.siluet && st.aura !== 0; if (A.aura.mesh.visible) {","if (A.aura || A.nyata) { const ada = !K.siluet && st.aura !== 0; if (A.aura) A.aura.mesh.visible = ada; if (A.nyata) A.nyata.grup.visible = ada; if (ada) {"),
 ("A.aura.atur(t, L, (st.hadap ?? K.hadap ?? this.hadap ?? 40) * PI / 180, mo);","const hr = (st.hadap ?? K.hadap ?? this.hadap ?? 40) * PI / 180; A.aura?.atur(t, L, hr, mo); A.nyata?.atur(t, L, hr, mo, (u) => this.susul(t - u, 1));"),
 ("st.aura === 0 ? 0 : st.hewan ?? 1); if (A.baur)","st.aura === 0 ? 0 : st.hewan ?? 1, (st.hadap ?? K.hadap ?? this.hadap ?? 40) * PI / 180); if (A.baur)"),
 ("momen(st), K.siluet ? 0 : st.baur ?? 1);","momen(st), K.siluet ? 0 : st.baur ?? 1, (st.hadap ?? K.hadap ?? this.hadap ?? 40) * PI / 180);")])
# ---- roh
s=open(E+'roh.js').read()
s=s.replace("import * as T from './lib/three.module.js';","import * as T from './lib/three.module.js'; import { Kepul, warnaA, ac } from './asap.js';",1)
a=s.index("  float v = L * .86 + (al - .5) * .26;"); b=s.index("#if CORAK == 1\n",a)
s=s[:a]+"""  float v = L * .80 + (al - .5) * .62 + .06; vec3 c = mix(w0 * .45, w0, smoothstep(.10, .38, v)); c = mix(c, w1, smoothstep(.32, .66, v)); c = mix(c, w2, smoothstep(.62, 1.02, v));
"""+s[b:]
R=[
# loreng: dipakai sama oleh gumpalan asap
("lo = sin(p.x * .17 + p.y * .26 + z * .10 + 4.2 * ns(p * .06)) + .55 * (ns(p * .11) - .5), st = smoothstep(.36, .46, lo)","lo = sin(p.x * .17 + p.y * .26 + z * .10 + 1.5 * sin(p.y * .071 + p.x * .04) + 1.1 * sin(z * .13 - p.x * .09)) + .5 * (ns(p * .16) - .5), st = smoothstep(.15, .60, lo)"),
("c = mix(c, vec3(1.), ur * (.55 + .4 * q));","c = mix(c, vec3(.93, .90, 1.), ur * (.35 + .6 * q)); c = mix(c, w2, smoothstep(.09, .0, abs(fb(s * 2.2 + vec3(t * .5, -t * 1.3, floor(t * 12.) * 1.7)) - .5)) * .18 * (.3 + q));"),
("c = mix(c, w2, smoothstep(.55, .72, bu) * .62); c = mix(c, w0, smoothstep(-.70, -.86, bu) * .55);","c = mix(c, w2, smoothstep(.0, 1., bu) * .30); c = mix(c, w0, smoothstep(.0, -1., bu) * .35);"),
("c = mix(c, vec3(1.), smoothstep(.72, .78, k) * (1. - smoothstep(.98, 1.04, k))); c = mix(c, w3, (1. - smoothstep(.0, .05, se)) * .7);","c = mix(c, vec3(1.), pow(max(0., dot(reflect(-E, N), normalize(vec3(-.45, .7, .55)))), 14.) * .8); c = mix(c, w3, smoothstep(.5, 1.1, k) * .25);"),
("c = mix(c, w3, smoothstep(.58, .86, f) * .85); c = mix(c, vec3(1.), smoothstep(.90, .99, f) * .35);","""float hd = smoothstep(4., 14., p.x) * smoothstep(-34., -20., p.y);
#if CORAK == 4 || CORAK == 0
  c += vec3(.75, .9, .7) * pow(max(0., dot(reflect(-E, N), normalize(vec3(-.45, .75, .5)))), 26.) * .55; c = mix(c, w3, pow(f, 3.) * .55);
#else
  c = mix(c, w2, pow(f, 2.2) * .35);
#endif"""),
("c = mix(w3, c, smoothstep(.02, .20, bl - bw * .94 + .10)); float A = k2 * a * mix(.93, .78, bw);","""float A = k2 * a * mix(.93, .78, bw);
#if CORAK > 0 && CORAK < 4
  // badan roh = asap: pekat di tengah, sisi larut menurut derau; wajah tetap jelas
  A *= mix(smoothstep(.02, .62, nv + (al - .5) * 1.1), smoothstep(.0, .30, nv + (al - .5) * .3), hd);
#endif
"""),
("const bl = 0;",""),
]
for a,b in R[:-1]:
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# warna alam
for a,b in [("W: ['#2a1f66', '#6f5ad0', '#b9a8f6', '#d8ccff']","W: ['#1d1a33', '#5a5486', '#c3bfe2', '#e6e0ff']"),("W: ['#0f4a4a', '#3a9c92', '#b4f0de', '#c8ffee']","W: ['#2c403f', '#7f9d99', '#e2efec', '#f2fffb']"),("W: ['#34497c', '#7f9dd2', '#cfe0fa', '#f4f9ff']","W: ['#566482', '#a3b3cf', '#eef4ff', '#ffffff']")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
# RohHewan: surai lidah -> gumpalan asap di seluruh permukaan
a=s.index("    // surai dan asap unsur dari tengkuk"); b=s.index("/** Ular racun raksasa")
s=s[:a]+"""    // bulu asap: gumpalan simulasi menempel di permukaan pahatan, terlepas ke belakang, warnanya mengikuti loreng
    const g = geoBuas(jenis), P = g.attributes.position, Nn = g.attributes.normal; this.tt = []; for (let i = 0, k = 0; this.tt.length < 330 && k < 9000; k++) { const j = floor(ac(k * 1.7 + 2) * P.count), p = V(P.getX(j), P.getY(j), P.getZ(j)); if (p.x > 9 && p.y > -30) continue; if (p.y < -104 && ac(k) > .15) continue; const z = abs(p.z), kep = p.y > -14 ? 1 : 0, lo = sin(p.x * .17 + p.y * .26 + z * .10 + 1.5 * sin(p.y * .071 + p.x * .04) + 1.1 * sin(z * .13 - p.x * .09)); this.tt.push({ p, n: V(Nn.getX(j), Nn.getY(j), Nn.getZ(j)), g: J.corak === 1 && lo > .32 ? 1 : 0, kep, i: i++ }); } this.kp = new Kepul(460, 'asap', .12); B.add(this.kp.mesh); const w = J.W.map(warnaA), rt = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k); this.cT = [w[2], rt(w[0], w[1], .55)]; this.cG = [rt(w[0], w[1], .25), w[0].map((v) => v * .35)]; }
  /** H pinggul; mo momen; k = 0..1 seberapa jauh roh muncul. */
  atur(t, H, mo, k = 1, hd = 0) { const B = this.B; this.grup.visible = k > .02; if (!this.grup.visible) return; this.m.uniforms.t.value = t; this.m.uniforms.q.value = mo; this.m.uniforms.a.value = hal(.25, .95, k); const nf = sin(t * 1.7); B.position.set(H.x - 44 + 5 * mo, H.y + 111 + 2.2 * nf - 34 * (1 - k), 0); B.rotation.set(.03 * sin(t * .9), .10 * sin(t * .8), -.10 + .03 * sin(t * 1.3)); B.scale.setScalar((1.04 + .05 * mo + .012 * nf) * (.6 + .4 * k));
    const K = this.kp; K.mulai(); for (const { p, n, g, kep, i } of this.tt) { const Tp = 1.5 + 1.3 * ac(i + 9), x = t / Tp + ac(i * 2.9), u = x - floor(x), c = floor(x) % 91, e = 1 - (1 - u) ** 2, d = (kep ? 13 : 19) * e * (1 + .35 * mo) + 60 * (1 - k), q = p.clone().addScaledVector(n, 1 + d * .62); q.x -= (kep ? 13 : 15) * e * u; q.y += (kep ? 10 : 7) * u + 2 * sin(t * 2 + i); K.tambah(q, (kep ? 15 : 27) * (.65 + .6 * e) * (.8 + .4 * ac(i + c)), .06 + .90 * u, (i + c) % 6, (g ? .82 : .62) * hal(0, .16, u) * (1 - hal(.4, 1, u)) * min(1, k * 1.5), (ac(i + c * 3) - .5) * 1.1, g ? this.cG[0] : this.cT[0], g ? this.cG[1] : this.cT[1], g ? 0 : .04 + .10 * mo); }
    for (let i = 0; i < 120; i++) { const Tp = 1.2 + .8 * ac(i + 70), x = t / Tp + ac(i * 6.1), u = x - floor(x), c = floor(x) % 79; let p, z; if (i < 62) { const b = (ac(i + c) - .5) * 4.0; p = V(-13 - 5 * cos(b) - 48 * u, 2 + 16 * cos(b) + 17 * u + 4 * sin(u * 6 - t * 3 + i), 20 * sin(b) * (1 + .4 * u)); z = 17 + 20 * u; } else { const s = i % 2 ? 1 : -1, j = ac(i + c * 2); p = V(-46 + 12 * j - 42 * u, -66 - 40 * j + 8 * u, s * (24 + 18 * j) * (1 + .3 * u)); z = 26 + 24 * u; } K.tambah(p, z, .05 + .93 * u, (i + c) % 6, .55 * hal(0, .12, u) * (1 - hal(.35, 1, u)) * min(1, k * 1.5), (ac(i + c) - .5) * 1.2, this.cT[0], this.cT[1], .05 + .12 * mo); }
    K.selesai(hd); }
}
"""+s[b:]
# RohUlar
a=s.index("const Wd = ['#020503', '#0f2c12', '#5fd02c'];"); b=s.index("}\n  atur(t, H, mo, k = 1) { this.grup.visible",a)
s=s[:a]+"this.kp = new Kepul(420, 'asap', .10); G.add(this.kp.mesh); this.wA = [warnaA('#23301c'), warnaA('#020402')]; this.wB = [warnaA('#7cc43a'), warnaA('#0c1c0a')]; "+s[b:]
s=s.replace("atur(t, H, mo, k = 1) { this.grup.visible = k > .02; if (!this.grup.visible) return; const x0 = H.x,","atur(t, H, mo, k = 1, hd = 0) { this.grup.visible = k > .02; if (!this.grup.visible) return; const x0 = H.x,",1)
a=s.index("    this.as.forEach((q) => {"); b=s.index("}\nfunction bahanBadan",a)
s=s[:a]+"""    const S = this.kp; S.mulai(); for (let i = 0; i < 400; i++) { const Tp = 1.5 + 1.4 * ac(i + 3), x = t / Tp + ac(i * 3.3), u = x - floor(x), c = floor(x) % 97, s = i * 7.1 + c * 3.9, f = ac(s), p = P[floor((.03 + .95 * f) * this.badan.n)], a = ac(s + 1) * TAU, R = 6 + 11 * hal(0, .5, f), e = 1 - (1 - u) ** 2, h = i % 5 === 0, q = V(p.x + cos(a) * (R + 15 * e) - 10 * u, p.y + sin(a) * .5 * (R + 12 * e) + (26 + 18 * mo) * u, p.z + sin(a * 1.7) * (R + 15 * e)); S.tambah(q, (22 + 26 * e) * (.7 + .5 * ac(s + 2)), .05 + .92 * u, (i + c) % 6, (h ? .38 : .66) * hal(0, .16, u) * (1 - hal(.4, 1, u)) * min(1, k * 1.4), (ac(s + 4) - .5) * 1.1, h ? this.wB[0] : this.wA[0], h ? this.wB[1] : this.wA[1], h ? .10 + .15 * mo : 0); } S.selesai(hd); }
"""+s[b:]
# Baur: bahan lebih nyata + gumpalan
a=s.index("  api: { nya: .30"); b=s.index("  es: { nya: .14",a)
s=s[:a]+"""  api: { nya: .34, f: `float n1 = fb(vec3(vBr.x * .10, vBr.y * .07 - tB * 1.6, vBr.z * .10)), n2 = fb(vBr * .24 + vec3(0., -tB * .7, 0.)); float rt = smoothstep(.40, .62, n1 * .6 + n2 * .4); vec3 cb = mix(vec3(.16, .055, .03), vec3(.93, .24, .03), rt); cb = mix(cb, vec3(1., .66, .20), smoothstep(.60, .85, rt * n1 * 1.5)); float kk = rt;` },
"""+s[b:]
s=s.replace("float tp = 1. - smoothstep(.0, .09, sqrt(d2) - sqrt(d1));","float tp = 1. - smoothstep(.0, .035, sqrt(d2) - sqrt(d1));",1).replace("vec3 cb = mix(vec3(.10, .34, .62), vec3(.44, .78, .95), id1 * .6 + .4 * saturate(nB.y * .5 + .5)); cb = mix(cb, vec3(.95, 1., 1.), max(tp * .85, ki * .8));","float bk = fb(vBr * .16); vec3 cb = mix(vec3(.20, .40, .54), vec3(.66, .84, .92), id1 * .25 + .45 * saturate(nB.y * .5 + .5) + .55 * (bk - .3)); cb = mix(cb, vec3(.93, .98, 1.), max(tp * .55, ki * .28) + smoothstep(.55, .75, bk) * .4);",1)
a=s.index("  bayang: { nya: .22"); b=s.index("};\nconst CB",a)
s=s[:a]+"""  bayang: { nya: .10, f: `float n1 = fb(vec3(vBr.x * .05, vBr.y * .045 + tB * .5, vBr.z * .05)); vec3 cb = mix(vec3(.02, .013, .035), vec3(.17, .12, .27), smoothstep(.38, .78, n1));` },
"""+s[b:]
s=s.replace("outgoingLight = mix(outgoingLight, cb * 1.5 + .06, (1. - smoothstep(.0, .09, abs(mB - .48))) * .8);","outgoingLight = mix(outgoingLight, cb * 1.2, (1. - smoothstep(.0, .14, abs(mB - .48))) * .3);",1)
a=s.index("this.o = new T.Object3D(); } else { const W = jenis === 'api'"); b=s.index("A.akar.add(G); }",a)
s=s[:a]+"this.o = new T.Object3D(); } if (jenis === 'api') { this.f = new Kepul(90, 'api'); G.add(this.f.mesh); this.fw = warnaA('#ff5a10'); } this.kp = new Kepul(170, 'asap', .08); G.add(this.kp.mesh); this.kw = { api: ['#5f5652', '#1a1514'], es: ['#ffffff', '#a8c8dc'], bayang: ['#4f4070', '#040208'] }[jenis].map(warnaA); "+s[b:]
s=s.replace("atur(akar, t, L, kp, mo, k = 1) {","atur(akar, t, L, kp, mo, k = 1, hd = 0) {",1)
a=s.index("this.kr.instanceMatrix.needsUpdate = true; return; }")
s=s[:a]+"""this.kr.instanceMatrix.needsUpdate = true; }
    const S = this.kp, j = this.j, bay = j === 'bayang', N = { api: 40, es: 80, bayang: 165 }[j], [w, b] = this.kw; S.mulai(); for (let i = 0; i < N; i++) { const Tp = 1.2 + 1.1 * ac(i + 5), x = t / Tp + ac(i * 3.1), u = x - floor(x), c = floor(x) % 89, s = i * 5.7 + c * 4.3, n = bay ? 2 + i % 2 : i % 4, [p0, p1] = L[n], v = .15 + .95 * ac(s), a = ac(s + 1) * TAU, e = 1 - (1 - u) ** 2, R = bay ? 7 + 16 * e : 3 + 10 * e, p = p0.clone().lerp(p1, v).add(V(cos(a) * R - 6 * u, (j === 'es' ? -22 : j === 'api' ? 46 : bay ? 16 * ac(s + 3) - 6 : 0) * u, sin(a) * R)); p.y = max(4, p.y); S.tambah(p, (bay ? 25 : 17) * (.6 + .8 * e), .05 + .92 * u, (i + c) % 6, (bay ? .78 : j === 'es' ? .40 : .26) * k * hal(0, .15, u) * (1 - hal(.4, 1, u)), (ac(s + 2) - .5) * 1.1, w, b, 0); } S.selesai(hd);
    if (this.f) { const F = this.f; F.mulai(); for (let i = 0; i < 80; i++) { const Tp = .8 + .5 * ac(i + 5), x = t / Tp + ac(i * 3.1), u = x - floor(x), c = floor(x) % 83, s = i * 6.7 + c * 4.9; let p, z; if (i < 16) { const h = (ac(s) - .5) * 2; p = kp.clone().add(V(-4 - 3 * ac(s + 1), 4 - 6 * h * h, 13 * h)); z = 26 + 16 * ac(s + 2); } else { const n = i % 4, [p0, p1] = L[n], v = (n < 2 ? .28 : .42) + .75 * ac(s), a = ac(s + 1) * TAU; p = p0.clone().lerp(p1, v).add(V(cos(a) * 3, 0, sin(a) * 3)); z = (n < 2 ? 20 : 25) * (.7 + .7 * ac(s + 2)); } z *= 1 + .3 * mo; p.y = max(1, p.y - z * .12); F.tambah(p, z, (t * .92 + ac(i)) % 1, i % 8, .92 * k * hal(0, .2, u) * (1 - hal(.6, 1, u)), (ac(s + 4) - .5) * .35 + .10, this.fw, [.7, 0, 0], .95, .5); } F.selesai(hd); } }
}
"""
open(E+'roh.js','w').write(s)
