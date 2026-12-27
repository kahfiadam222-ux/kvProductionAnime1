import re
E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:110]); s=s.replace(a,b)
    open(E+f,'w').write(s)
# tombak: warna dari baju
s=open(E+'senjata2d.js').read(); i=s.index("  // Tombak arus"); j=s.index("  bokken: bungkus(",i); w=s[i:j]
w=w.replace("logam hitam bersegi","logam bersegi sewarna jubah pemakainya").replace("HT = '#1a1d27', H2 = '#2c3140', br = '#19b4f5'","B = S.d.badan, HT = '#7f9ab8', H2 = '#dfe8f3', br = '#19b4f5'").replace("[[0, '#0d0f16'], [.5, '#3a4154'], [1, '#161923']]","[[0, '#8ea6c4'], [.45, B.w], [.62, B.w3 || '#c4d6ea'], [1, '#ffffff']]").replace("batang(S, -46, 24, 1.35, H2, '#0c0e14');","{ const h = batang(S, -46, 24, 1.35, H2, '#8ba3c0'); lilit(c, h, -14, 12, 1.5, '#f4f8fd', B.w2, 9); }").replace("'#7fe3ff'","B.w2")
s=s[:i]+w+s[j:]; open(E+'senjata2d.js','w').write(s)
ed('petarung.js',[
("siapkan(keadaan, t0, t1, angin = () => [-60, 0], tempat = null) { this.rek = [];","siapkan(keadaan, t0, t1, angin = () => [-60, 0], tempat = null, hadap = null) { this.rek = []; const SU = SUSUL.map(([, w, z]) => ({ w, z, p: null }));"),
("q = tempat ? tempat(tt) : null; this.kain.forEach(","q = tempat ? tempat(tt) : null; langkahSusul(SU, R, q, hadap ? hadap(tt) : st.hadap ?? 0, angin(R.kep[0], R.kep[1], t), dt); this.kain.forEach("),
("this.rek.push([t, this.kain.map((k) => k.s.potret())]); } }","this.rek.push([t, this.kain.map((k) => k.s.potret()), SU.map((k) => k.d)]); } }\n  /** Simpangan benda yang tertinggal di belakang gerak tubuh: [x, y, putar] untuk titik ke-i (lihat SUSUL), pada waktu t. */\n  susul(t, i) { const r = this.rek; if (!r?.length || !r[0][2]) return [0, 0, 0]; const x = Math.max(0, Math.min(r.length - 1.001, (t - r[0][0]) * 48)), e = Math.floor(x), f = x - e, a = r[e][2][i], b = (r[e + 1] || r[e])[2][i]; return [campur(a[0], b[0], f), campur(a[1], b[1], f), campur(a[2], b[2], f)]; }"),
("export class Petarung {","""/** Titik gantung: nama, kelenturan (makin kecil makin malas), redaman. Tiap titik punya pengikut berpegas yang tertinggal, menyusul, lalu berayun lewat. */
export const SUSUL = [['kepala', 13, .26], ['kepala', 8.5, .24], ['pinggang', 11, .20], ['pinggang', 7.5, .18], ['bahu', 12, .24]];
function langkahSusul(SU, R, q, hd, w, dt) { SU.forEach((k, i) => { const s = SUSUL[i][0], p0 = s === 'kepala' ? R.kep : s === 'bahu' ? R.B : R.H, ar = q ? q[2] : 1, x = ar * p0[0] + (q ? q[0] : 0), y = p0[1] + (q ? q[1] : 0), h = hd * Math.PI / 180; if (!k.p || Math.hypot(x - k.a[0], y - k.a[1]) > 45) { k.p = [x, y, h, 0, 0, 0]; k.a = [x, y]; } const p = k.p, w2 = k.w * k.w, r = 2 * k.z * k.w; k.a = [x, y];
    p[3] += (w2 * (x - p[0]) - r * (p[3] - (w?.[0] || 0) * .12)) * dt; p[4] += (w2 * (y - p[1]) - r * p[4]) * dt; p[5] += (w2 * (h - p[2]) - r * p[5]) * dt; for (let n = 0; n < 3; n++) p[n] += p[n + 3] * dt; const lunak = (v, m) => m * Math.tanh(v / m); k.d = [lunak((p[0] - x) * ar, 15), lunak(p[1] - y, 13), lunak(p[2] - h, 1.25)]; }); }
export class Petarung {""")])
ed('rambut3d.js',[("ayun(g, t, rantai) { const P = this.P,","ayun(G, t, rantai, pt = [0, 0, 0, 0, 0]) { const P = this.P,"),
("f = .55 * sin(t * 2.6 + c * 1.9) * k; let x = g.x * k + f, y = g.y * k, z = g.z * k + f * .8; if (h && rantai) { const r = rantai(h); x = r.x + f; y = r.y; z = r.z + f; }","f = (.45 + .55 * k) * sin(t * 2.7 + c * 1.9 - k * 2.4) * k, u = min(3.999, 4 * min(1, k * (.72 + .28 * sin(c * 2.3 + 1)))), e = floor(u), r1 = u - e, g0 = G[e], g1 = G[e + 1]; let x = campur(g0.x, g1.x, r1) * k + f, y = campur(g0.y, g1.y, r1) * k, z = campur(g0.z, g1.z, r1) * k + f * .8; if (h && rantai) { const r = rantai(h); x = r.x + f; y = r.y; z = r.z + f; } // tiap gumpal menyusul dengan jeda sendiri, ujung paling akhir\n      { const a = campur(pt[e], pt[e + 1], r1) * min(1, k + h * .02), X = P[q * 3], Z = P[q * 3 + 2]; if (a > .002 || a < -.002) { const ca = Math.cos(a), sa = sin(a); x += X * ca + Z * sa - X; z += -X * sa + Z * ca - Z; } }")])
s=open(E+'tubuh3d.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]); s=s.replace(a,b)
r("ayun(t, g, rantai) { for (const q of LR) q.ayun(g, t, rantai); }","ayun(t, g, rantai, pt) { for (const q of LR) q.ayun(g, t, rantai, pt); }")
r("const rj = ambil('rambut'), n = rj?.[0]?.length; A.kepala.ayun(t, g,","const gz = g.clone(), PT = [], GG = [0, 1, 2, 3, 4].map((i) => { const a = this.susul(t - i * .028, 0), b = this.susul(t - i * .028, 1), m = i / 4; PT.push(campur(a[2], b[2], m)); return gz.clone().add(V(campur(a[0], b[0], m) * .62, campur(a[1], b[1], m) * .55, 0).applyQuaternion(qi)); }); { const a = this.susul(t - .03, 0), b = this.susul(t - .09, 1); A.kepala.G.traverse((m) => { const u = m.userData.lentur; if (!u) return; u.q0 ||= m.rotation.clone(); m.rotation.set(u.q0.x + u.k * (.09 * sin(t * 2.3 + (u.f || 0)) + .8 * b[2]), u.q0.y, u.q0.z + u.k * (.07 * sin(t * 2.9 + 1 + (u.f || 0)) + .055 * a[0] - .03 * a[1])); }); } const rj = ambil('rambut'), n = rj?.[0]?.length; A.kepala.ayun(t, GG,")
r("return u.applyQuaternion(qi); } : null); }","return u.applyQuaternion(qi); } : null, PT); }")
# kuncir, helai, pita: ikut tertinggal saat badan berputar
r("    const pita = (q, r, z0,","    const sy = this.susul(t - .05, 1)[2], lingk = (v, u) => { const a = sy * min(1, u * 1.1), X = v.x - R.kep[0], Z = v.z, ca = cos(a), sa = sin(a); v.x += X * ca + Z * sa - X; v.z = -X * sa + Z * ca; return v; }; const pita = (q, r, z0,")
r("return V(campur(r[e][0], r[e + 1][0], f), campur(r[e][1], r[e + 1][1], f), z0 + fz * (i / n) + 4 * sin(i * .55 - t * 4 + z0) * (i / n)); })","return lingk(V(campur(r[e][0], r[e + 1][0], f), campur(r[e][1], r[e + 1][1], f), z0 + fz * (i / n) + 4 * sin(i * .55 - t * 4 + z0) * (i / n)), i / n); })")
r("s * (15.5 + 13 * sin(min(1, u * 1.6) * PI / 2) + 3 * sin(u * 7 - t * 2.6 + i) * u)); })","s * (15.5 + 13 * sin(min(1, u * 1.6) * PI / 2) + 3 * sin(u * 7 - t * 2.6 + i) * u)); }).map((v, k) => lingk(v, k / q.n))")
r("return V(x + px * o + (bx2 - ax) / ld * l, y + py * o + (by2 - ay) / ld * l, 14 * sin(s * 2.3 + 1) * u + 3 * sin(u * 5 - t * 2.4 + s * 3) * u + ga); })","return lingk(V(x + px * o + (bx2 - ax) / ld * l, y + py * o + (by2 - ay) / ld * l, 14 * sin(s * 2.3 + 1) * u + 3 * sin(u * 5 - t * 2.4 + s * 3) * u + ga), u); })")
r("1.6 * sin(k * .5 - t * 3) * k / 15); })","1.6 * sin(k * .5 - t * 3) * k / 15); }).map((v, k) => lingk(v, k / nk))")
r("kakiP: this.kakiP, ambil });","kakiP: this.kakiP, ambil, susul: (d, i) => this.susul(t - d, i) });")
open(E+'tubuh3d.js','w').write(s)
s=open(E+'busana3d.js').read(); s=s.replace("kakiT, kakiP, ambil }) {","kakiT, kakiP, ambil, susul }) {",1)
n=len(re.findall(r"mo: ",s)); i=s.index(".atur({ t, badan"); s=s[:i]+s[i:].replace(".atur({ t, badan",".atur({ susul, t, badan",1); open(E+'busana3d.js','w').write(s)
ed('hiasan.js',[("atur({ t, badan, lenganT, kakiT, ay, dorong, mo = 0, simpan }) {","atur({ t, badan, lenganT, kakiT, ay, dorong, mo = 0, simpan, susul }) {"),
("if (o.ayun) g.rotation.z = o.ayun * (.10 * sin(t * 2.4 + n) + .35 * ay);","if (o.ayun) { const s = susul ? susul(.02 + .015 * (n % 4), 4) : [0, 0, 0]; g.rotation.z = o.ayun * (.10 * sin(t * 2.4 + n) + .35 * ay + .055 * s[0] + s[2] * o.z * .035); g.rotation.x = o.ayun * (.05 * sin(t * 1.9 + n) + s[2] * o.x * .035); }"),
("const tegak = new T.Quaternion().setFromEuler(e.set(.05 * sin(t * 2.1 + n * 2), 0, .06 * sin(t * 2.7 + n * 1.7) + .55 * ay + maju))","const s = susul ? susul(.015 * (n % 5), 2 + n % 2) : [0, 0, 0], batas = (v, m) => m * Math.tanh(v / m), gz = batas((s[0] * .075 + s[2] * P.z * .05) * min(1, o.ayun * 1.2), .85), gx = batas(s[2] * luar.position.x * .06 * min(1, o.ayun * 1.2), .6), lompat = 1 + .05 * sin(t * 9 + n) * min(1, abs(s[1]) / 6);\n        const tegak = new T.Quaternion().setFromEuler(e.set((.05 * sin(t * 2.1 + n * 2) + gx) * lompat, 0, .06 * sin(t * 2.7 + n * 1.7) + .55 * ay + max(maju, c > .1 ? maju + gz * .5 : 0) + (c > .1 ? max(0, gz * .5) : gz)))")])
# hadap ke simulasi
s=open(E+'sinema.js').read(); print(re.findall(r"p\.siapkan\([^;]{0,30}",s)); open(E+'sinema.js','w').write(s)
# kucing: selalu menghadap penonton, kaca lebih bening
ed('rohkaca.js',[("K.rotation.y = -hd + PI / 2 - PI / 2 + max(-.5, min(.5, v.x * .1));","K.rotation.y = hd - PI / 2 + max(-.45, min(.45, v.x * .1));"),
("vec3 c = mix(vec3(.50, .62, .82), vec3(.83, .90, .99), smoothstep(-.7, .7, N.y));","vec3 c = mix(vec3(.26, .36, .58), vec3(.62, .74, .92), smoothstep(-.7, .8, N.y));")])
