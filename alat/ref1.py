import re
def rd(f): return open(f).read()
def wr(f,s): open(f,'w').write(s)
def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
# ===== TOKOH =====
s=rd('petarung.js'); L=s.split('\n')
baru={
'salju':"  salju: { gaya: 'pengembara', nama: 'Salju', unsur: 'es', senjata: 'tombak', mata: '#7d8ea3', rambut: { gaya: 'sanggulPoni', w: '#1a1e2c', t: '#4d5a80' }, badan: { jenis: 'silang', w: '#eceef5', w2: '#b08a4c', w3: '#8f8dab' }, ekor: { w: '#eceef5', d: '#a9a8c4', n: 6, p: 64 }, jubah: { w: '#e6e7f0', d: '#8f8dab', n: 6, p: 92 }, cewek: 1 },",
'liuk':"  liuk: { gaya: 'cheongsam', nama: 'Liuk', unsur: 'lentur', senjata: 'cambuk', mata: '#6d7168', rambut: { gaya: 'kuncirPoni', w: '#17161b', t: '#4a4856' }, badan: { jenis: 'silang', w: '#f4f4f7', w2: '#d4d4de', w3: '#b9b9c8' }, ekor: { w: '#f4f4f7', d: '#c9c9d6', n: 6, p: 78 }, cewek: 1 },",
'rimba':"  rimba: { gaya: 'akar', nama: 'Rimba', unsur: 'alam', senjata: 'tongkat', mata: '#5cff7c', rambut: { gaya: 'liarKepang', w: '#10140f', t: '#2f4a30' }, badan: { jenis: 'silang', w: '#14181a', w2: '#6bff84', w3: '#0b0e0f' }, ekor: { w: '#14181a', d: '#0b0e0f', n: 6, p: 66, robek: 1.2 }, daun: 1 },",
'malam':"  malam: { gaya: 'gotikPutih', nama: 'Malam', unsur: 'gelap', senjata: 'sabit', mata: '#c04dff', rambut: { gaya: 'gelombang', w: '#14101c', t: '#5a3a86' }, badan: { jenis: 'jubah', w: '#e4e9f6', w2: '#8a3dff', w3: '#14111c' }, ekor: { w: '#e4e9f6', d: '#9aa3cc', n: 7, p: 78 }, cewek: 1 },"}
for i,l in enumerate(L):
    for k in list(baru):
        if l.startswith('  %s: { gaya:'%k): L[i]=baru.pop(k); break
    if l.startswith('  upas: { gaya:'): L[i]=l.replace("gaya: 'gundul', w: '#2d1f3d', t: '#5b4180'","gaya: 'kuncirPanjang', w: '#17141d', t: '#4a3d63'")
assert not baru; s='\n'.join(L)
s=ganti(s,"if (g === 'panjang') K('rambut', 4, 7, 58","if (g === 'panjang' || g === 'gelombang') K('rambut', 4, 7, g === 'panjang' ? 58 : 66")
s=ganti(s,"if (g === 'kuncir') K('rambut', 1, 8, 52","if (/^kuncir|Kepang$/.test(g)) K('rambut', 1, 8, { kuncirPoni: 66, kuncirPanjang: 80, liarKepang: 62 }[g] || 52")
s=ganti(s,"d.rambut.gaya === 'kuncir' ? [[...dk(-14, 9), -1, .3]]","/^kuncir|Kepang$/.test(d.rambut.gaya) ? [[...dk(...({ kuncirPoni: [-14, 17], kuncirPanjang: [-14, 15], liarKepang: [-13, -5] }[d.rambut.gaya] || [-14, 9])), -1, .3]]")
s=ganti(s,"i === 'bekal' || i === 'sarung'","i === 'bekal' || i === 'simpan' || i === 'sarung'")
wr('petarung.js',s)
# ===== RAMBUT =====
s=rd('rambut3d.js')
s=ganti(s,"GAYA.kuncir = () => GAYA.ikatan(30);","""const TIRAI = (o = {}) => [1, -1].map((s) => ({ L: 4, r0: s > 0 ? 1 : -78, r1: s > 0 ? 78 : -1, asal: arahK(s * 6, 66), ujung: tab([[0, 34], [16, 22], [36, 2], [50, -30], [78, -44]]), juntai: tab([[30, 0], [46, 6], [58, 24], [78, 15]]), off0: 1.06, off1: 1.15, acak: .3, takik: .12, lancip: .8, mulai: .5, seed: s > 0 ? 4 : 9, m: 22, ...o }));
/** Rambut acuan: sanggul berponi belah, kuncir tinggi berponi rata, kuncir panjang berantakan, liar berkepang, dan ikal panjang. */
GAYA.sanggulPoni = () => [GAYA.ikatan(58)[0], ...TIRAI(), { L: 1, r0: -26, r1: -8, asal: arahK(-4, 66), ujung: () => -14, sapu: -16, off0: 1.08, off1: 1.17, acak: 0, seed: 2, lancip: .85 }];
GAYA.kuncirPoni = () => [GAYA.ikatan(52)[0], { L: 11, r0: -50, r1: 50, asal: arahK(0, 72), ujung: tab([[0, 6], [34, 4], [50, 0]]), off0: 1.06, off1: 1.13, acak: .22, takik: .10, lancip: .42, mulai: .62, seed: 4 }, ...[1, -1].map((s) => ({ L: 2, r0: s > 0 ? 50 : -78, r1: s > 0 ? 78 : -50, asal: arahK(s * 30, 64), ujung: () => -38, juntai: tab([[0, 12], [58, 18], [78, 6]]), off0: 1.05, off1: 1.11, acak: .2, seed: 5 + s, m: 22, lancip: .6, mulai: .66 }))];
GAYA.kuncirPanjang = () => [GAYA.ikatan(46)[0], { L: 9, r0: -66, r1: 66, asal: arahK(0, 66), ujung: tab([[0, -2], [20, 8], [40, -6], [66, -34]]), juntai: tab([[42, 0], [60, 14]]), off0: 1.06, off1: 1.20, acak: .8, takik: .2, lancip: .86, sapu: 8, seed: 14, m: 20 }, { L: 5, asal: arahK(180, 60), ujung: () => 40, off0: 1.05, off1: 1.18, naik: 2, acak: .9, seed: 21, lancip: .9 }];
GAYA.liarKepang = () => [DASAR(), { L: 13, asal: arahK(180, 66), ujung: tab([[0, 12], [40, 6], [58, -26], [88, -38], [180, -58]]), off1: 1.26, acak: .8, sapu: 8, tebal: 2.4, lancip: .9 }, { L: 12, asal: arahK(20, 74), ujung: tab([[0, 26], [60, 2], [180, -20]]), off0: 1.07, off1: 1.46, naik: 2, acak: .9, seed: 6, tebal: 3, sapu: 14, lancip: .92 }, { L: 9, asal: arahK(0, 60), ujung: tab([[0, 58], [90, 30], [180, 12]]), off0: 1.10, off1: 1.52, naik: 5, acak: .9, seed: 9, tebal: 3.4, sapu: -16, takik: .2, lancip: .92 }];
GAYA.gelombang = () => [DASAR({ ujung: tab([[50, -36], [180, -40]]), juntai: tab([[50, 20], [90, 42], [180, 50]]), off1: 1.12, m: 26 }), { L: 15, asal: arahK(180, 66), ujung: tab([[0, 6], [38, 2], [52, -36], [180, -40]]), juntai: tab([[42, 0], [56, 34], [90, 48], [180, 58]]), off1: 1.20, lekuk: 2.4, ombak: 2.6, acak: .5, takik: .14, lancip: .8, mulai: .6, m: 30 }, { L: 10, asal: arahK(180, 66), ujung: tab([[0, 12], [50, -12], [180, -34]]), juntai: tab([[48, 0], [80, 26], [180, 36]]), off0: 1.06, off1: 1.28, ombak: 3, seed: 6, acak: .7, mulai: .55, lancip: .85, m: 26 }];
GAYA.kuncir = () => GAYA.ikatan(30);""")
s=ganti(s,"const q = (col * m + y); P[q * 3] = p.x;","if (jt && o.ombak) { const b = o.ombak * sin(jt * .30 + i * 2.1) * min(1, jt / 12), l = hypot(d.x, d.z) || 1; p.x += -d.z / l * b + d.x / l * b * .4; p.z += d.x / l * b + d.z / l * b * .4; } const q = (col * m + y); P[q * 3] = p.x;")
s=ganti(s,"const up = { cepak: 6, belakang: 8, kuncir: 8, sanggul: 8 }[gaya] ?? 0","const up = { cepak: 6, belakang: 8, kuncir: 8, sanggul: 8, sanggulPoni: 2, kuncirPoni: 2, kuncirPanjang: 4 }[gaya] ?? 0")
s=ganti(s,"if (gaya === 'sanggul' && d.topi","if (/^sanggul/.test(gaya) && d.topi")
s=ganti(s,"b.position.set(-9.5, 18.5, 0); b.rotation.z = .5; G.add(b);","b.position.set(-9.5, 18.5, 0); b.rotation.z = .5; const Sg = new T.Group(); if (gaya === 'sanggulPoni') Sg.position.set(-1, 6.5, 0); G.add(Sg); Sg.add(b);")
for a in ['G.add(tk)','G.add(mt)','G.add(pt)']: s=ganti(s,a,'Sg.'+a[2:])
s=ganti(s,"if (gaya === 'kuncir' && d.topi !== 'tudung')","if (/^kuncir|Kepang$/.test(gaya) && d.topi !== 'tudung')")
s=ganti(s,"q.position.set(-15.4, 9.6, 0); q.rotation.y = PI / 2; q.rotation.x = .3; G.add(q);","const kp = { kuncirPoni: [-12.4, 15.6, 1.1], kuncirPanjang: [-13, 13.8, .9], liarKepang: [-15.6, -5, -.2] }[gaya]; q.position.set(-15.4, 9.6, 0); q.rotation.y = PI / 2; q.rotation.x = .3; if (kp) { q.position.set(kp[0], kp[1], 0); q.rotation.set(0, PI / 2, 0); q.rotation.order = 'ZYX'; q.rotation.z = -kp[2]; if (gaya === 'liarKepang') q.scale.setScalar(.8); } G.add(q);")
wr('rambut3d.js',s)
# ===== TUBUH =====
s=rd('tubuh3d.js')
s=ganti(s,"q = a + tw * (1 - h) * .8; return [","q = a + tw * (1 - h) * .8; const E = (m, l) => Math.exp(-(((h - m) / l) ** 2)), ot = this.otot ?? (this.otot = /^w\\d/.test(this.id) ? .35 : 1), bx = 1 + ot * (-.115 * E(.34, .17) + .05 * E(.74, .14) * (.6 + .4 * cos(2 * a))), bz = 1 + ot * (-.15 * E(.34, .18) + .085 * E(.80, .15)); return [")
s=ganti(s,"cos(q) * k * .86 +","cos(q) * k * .86 * bx +"); s=ganti(s,"h, -sin(q) * k * 1.12]","h, -sin(q) * k * 1.12 * bz]")
s=ganti(s,"C.badan(k, P, G); const r =","C.badan(k, P, G, (L, w, o) => { q.globalAlpha = o ?? 1; q.fillStyle = w; jalur(q, L, 1); q.fill(); q.globalAlpha = 1; }); if (!C.npc && C.otot !== 0) ototBadan(k, X, Y, C.otot ?? .6); const r =")
s=ganti(s,"function lukisGaya(d, nb, C) {","""/** Bayangan otot yang lembut: dada, perut enam kotak, rusuk samping, dan tulang belikat. */
function ototBadan(k, X, Y, f) { const g = (L, lb, w, a) => { k.save(); k.filter = `blur(${lb * .42}px)`; k.globalAlpha = a * f; k.strokeStyle = w; k.lineWidth = lb; k.lineCap = k.lineJoin = 'round'; k.beginPath(); L.forEach((p, i) => (i ? (p.length > 2 ? k.quadraticCurveTo(X(p[0]), Y(p[1]), X(p[2]), Y(p[3])) : k.lineTo(X(p[0]), Y(p[1]))) : k.moveTo(X(p[0]), Y(p[1])))); k.stroke(); k.restore(); }, gl = '#3a1c1c', tr = '#ffffff'; g([[0, .90], [0, .62]], 9, gl, .5); g([[0, .58], [0, .12]], 9, gl, .62);
  for (const s of [1, -1]) { g([[s * 3, .625], [s * 26, .575, s * 50, .66], [s * 64, .74, s * 66, .86]], 13, gl, .72); g([[s * 12, .80], [s * 30, .72, s * 46, .80]], 26, tr, .34); for (const y of [.50, .39, .28]) { g([[s * 2, y], [s * 12, y - .02, s * 21, y + .012]], 8, gl, .62); g([[s * 7, y - .055], [s * 15, y - .055]], 17, tr, .30); } g([[s * 24, .56], [s * 27, .38, s * 21, .20], [s * 16, .10, s * 9, .02]], 11, gl, .52); for (const y of [.52, .44, .36]) g([[s * 34, y], [s * 46, y + .05]], 8, gl, .30); g([[s * 176, .92], [s * 176, .10]], 9, gl, .36); g([[s * 150, .90], [s * 128, .74, s * 150, .60]], 13, gl, .42); g([[s * 158, .30], [s * 166, .24]], 24, tr, .16); } }
function lukisGaya(d, nb, C) {""")
s=ganti(s,"pegangK = s1 && !/^(tinju","pegangK = s1 && !(st.simpan > .5) && !/^(tinju")
s=ganti(s,"arahS = (th, kiri) => { const m = (kiri ? -1 : 1) * (st.miring3","arahS = (th, kiri) => { const m = (kiri ? -1 : 1) * ((kiri ? st.miringL : st.miringR) ?? st.miring3")
s=ganti(s,"(i ? -1 : 1) * (st.miring3","(i ? -1 : 1) * ((i ? st.miringL : st.miringR) ?? st.miring3")
s=ganti(s,"A.punggung.grup.position.z = -10 + 22 * (st.sarungD || 0); } }","A.punggung.grup.position.z = -10 + 22 * (st.sarungD || 0); } const tp = !(st.simpan > .5); for (const q of A.alat || []) q.grup.visible = tp; if (A.bidang) A.bidang.grup.visible = tp; }")
s=ganti(s,"d.rambut.gaya === 'panjang' && rj ?","/^(panjang|gelombang)$/.test(d.rambut.gaya) && rj ?")
s=ganti(s,"(u) => (3.0 + 3.6 * sin(min(1, u * 1.9) * PI / 2) * (1 - .4 * u)) * (1 - halus(.55, 1, u) * .93)); }","d.rambut.gaya === 'liarKepang' ? (u) => 2.5 * (.62 + .5 * abs(sin(u * PI * 9))) * (1 - .45 * u) : (u) => (3.0 + (d.rambut.gaya === 'kuncir' ? 3.6 : 4.6) * sin(min(1, u * 1.9) * PI / 2) * (1 - .4 * u)) * (1 - halus(.55, 1, u) * .93)); }")
s=ganti(s,"const u=","const u=",0) if False else s
s=ganti(s,"bk = bahan(kl, { kasar: .5, kilap: .15, vc: 1 })","bk = bahan(C?.sarungTangan || kl, { kasar: .5, kilap: .15, vc: 1 })")
s=ganti(s,"const kk = /^w\\d/.test(this.id) ? null","const kk = /^w\\d/.test(this.id) || C?.sarungTangan ? null")
wr('tubuh3d.js',s)
# kepang butuh ruas lebih rapat
s=rd('rambut3d.js'); s=ganti(s,"kuncir = new Tabung(16, 14,","kuncir = new Tabung(gaya === 'liarKepang' ? 40 : 16, gaya === 'liarKepang' ? 9 : 14,"); wr('rambut3d.js',s)
s=rd('tubuh3d.js'); s=ganti(s,"A.kuncir.atur([...Array(16)].map((_, k) => { const x = k / 15 * (n - 1)","const nk = A.kuncir.n; A.kuncir.atur([...Array(nk)].map((_, k0) => { const k = k0 * 15 / (nk - 1), x = k / 15 * (n - 1)"); wr('tubuh3d.js',s)
# ===== BUSANA =====
s=rd('busana3d.js')
s=ganti(s,"return tekstur(c); }, kl = (map)","if (o.iris) { k.globalCompositeOperation = 'destination-out'; for (const [u, lb, v0] of o.iris) { k.beginPath(); k.moveTo(u * W, v0 * H); k.lineTo((u + lb) * W, H + 4); k.lineTo((u - lb) * W, H + 4); k.fill(); } k.globalCompositeOperation = 'source-over'; } return tekstur(c); }, kl = (map)")
s=ganti(s,"{ robek: r.robek, licin: r.daun }), { ...op, at: r.robek || r.daun ? .5 : 0 }","{ robek: r.robek, licin: r.daun, iris: r.iris }), { ...op, at: r.robek || r.daun || r.iris ? .5 : 0 }")
s=ganti(s,"this.rokB = r.buka; akar(this.rok.mesh); }","this.rokB = r.buka; akar(this.rok.mesh); } if (C.dalam) { this.dalam = new Lembar(rg ? 25 : 73, rg ? 7 : 13, kain(peta(1024, 512, C.dalam.f, 0, {}), op), 1); akar(this.dalam.mesh); }")
s=ganti(s,"if (hi && !rg && r.p > 55)","if (hi && !rg && r.p > 55 && !r.polos)")
s=ganti(s,"dorong: (Y, z) =>","mo: momen(st), simpan: st.simpan > .5, dorong: (Y, z) =>")
s=ganti(s,"import { hiasan, lipatan, Perlengkapan }","import { hiasan, lipatan, Perlengkapan, momen }")
# otot anggota badan
s=ganti(s,"export class Busana {","""/** Lekuk otot: bahu, bisep, lengan bawah; paha dan betis. Kain longgar menyembunyikannya. */
const OTOT = { lengan: [[.10, .09, .16], [.29, .11, .20], [.50, .05, -.08], [.64, .11, .16], [.93, .07, -.05]], kaki: [[.20, .16, .15], [.50, .05, -.05], [.67, .11, .22], [.92, .08, -.08]] };
const otot = (pada, s, r, k = 1) => { let f = 0; for (const [m, l, a] of OTOT[pada]) f += a * exp(-(((s - m) / l) ** 2)); return r * (1 + f * k * (1 - jepit((r - (pada === 'kaki' ? 6.2 : 5.4)) / 3))); };
export class Busana {""")
s=ganti(s,"r = (antara(P.r, v) + kr) * pt","r = (otot('lengan', s, antara(P.r, v), tb.C ? (this.rg ? .4 : 1) : 0) + kr) * pt")
s=ganti(s,"u * TAU, campur(3.7, 3.2, v)))","u * TAU, otot('lengan', .16 + v * .82, campur(3.9, 3.3, v))))")
s=ganti(s,"u * TAU, antara([4.6, 4.5, 4.1, 4.2, 4.1, 3.7, 3.6], v)))","u * TAU, otot('kaki', .05 + v * .95, antara([5.0, 4.9, 4.5, 4.4, 4.3, 3.8, 3.6], v))))")
s=ganti(s,"campur(g.a, g.b, v), a, antara(g.r, v));","campur(g.a, g.b, v), a, otot(g.pada === 'kaki' ? 'kaki' : 'lengan', campur(g.a, g.b, v), antara(g.r, v)));")
s=ganti(s,"r0 = antara(pc.r, v), lg","r0 = otot('kaki', s, antara(pc.r, v), this.rg ? .4 : 1), lg")
wr('busana3d.js',s)
s=rd('hiasan.js')
s=ganti(s,"atur({ t, badan, lenganT, kakiT, ay, dorong }) {","atur({ t, badan, lenganT, kakiT, ay, dorong, mo = 0, simpan }) {")
s=ganti(s,"const { luar, g } = o; if (o.putar)","const { luar, g } = o; if (o.simpan) luar.visible = !!simpan; if (o.momen) { luar.visible = mo > .02; g.scale.setScalar(max(.01, mo * (1 + .05 * sin(t * 5 + n)))); g.rotation.y = t * .8 * (o.sisi || 1); } if (o.putar)")
wr('hiasan.js',s)
