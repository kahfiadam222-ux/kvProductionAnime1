def ed(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(p,a[:80],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
T='kk/engine/tubuh3d.js'
ed(T,[("let [W, E] = pilih(B), P = W; for (let k = 0; k < 2; k++)","""let [W, E] = pilih(B), P = W;
      // lengan bebas tidak boleh menembus kepala atau badan: tangan digeser keluar secukupnya
      if (w < .5 && !R.r && !(i ? st.tembusR : st.tembusL)) for (let k = 0; k < 3; k++) { let g = 0; const jaga = (c, rad, zs) => { const u = B.clone().sub(E), l = jepit(c.clone().sub(E).dot(u) / (u.lengthSq() + 1e-6), 0, 1), q = E.clone().addScaledVector(u, l).sub(c); q.z += s * zs; const jr = q.length(); if (jr < rad) { B.addScaledVector(q.normalize(), (rad - jr) * (l > .5 ? 1 : 1.3)); g = 1; } }; jaga(V(R.kep[0], R.kep[1], 0), RK + 1.8, 1.5); for (const v of [8, 18, 28, 38]) jaga(H.clone().addScaledVector(up, v), 7.6, 1); if (!g) break; [W, E] = pilih(B); B.copy(W); P = W; }
      for (let k = 0; k < 2; k++)""")])
A='kk/engine/akting.js'; s=open(A).read()
import re
def pose(n,t):
    global s; s,k=re.subn(r"\n  "+n+r": P\(\{.*?\}\),", lambda m:"\n  "+n+": P({ "+t+" }),", s, count=1); assert k==1,n
pose('pinggang',"hy: 82, cd: -.04, kl: [-20, 0], kr: [20, 0], tl: [-3, 90], tr: [3, 90], zl: 15, zr: 15, el: [-.55, .12, 1, 1], er: [-.55, .12, 1, 1], jl: 'kepal', jr: 'kepal', alis: .1, mulut: .25")
pose('kacamata',"hy: 83, cd: .02, kp: -.06, kl: [-15, 0], kr: [15, 0], tl: [-16, 80], tr: [9, 147], zr: 27, er: [.1, -.7, 1, .9], jr: 'tunjuk', alis: .6")
pose('paham',"hy: 85, cd: -.08, kl: [-14, 0], kr: [14, 0], tl: [-22, 84], tr: [8, 160], zr: 35, er: [-.1, -.6, 1, .9], jr: 'tunjuk', kp: .10, alis: -.6, mulut: .8, mata: 1.15")
pose('karung',"hy: 78, cd: -.05, kl: [-18, 0], kr: [18, 0], tl: [38, 92], tr: [29, 90], zl: 8, zr: 13, jl: 'buka', jr: 'buka', alis: .2")
pose('karungAyun',"hy: 66, hx: -12, cd: .16, kl: [-36, 0], kr: [22, 0], tl: [12, 70], tr: [3, 68], zl: 8, zr: 13, pd: .35, jl: 'buka', jr: 'buka', alis: .7")
pose('lempar',"hy: 82, hx: 12, cd: .16, kl: [-38, 0], kr: [26, 0], tl: [58, 118], tr: [54, 113], zl: 10, zr: 13, pd: -.2, jl: 'buka', jr: 'buka', alis: .2, mulut: .7")
pose('siapTangkap',"hy: 76, cd: .06, kl: [-24, 0], kr: [22, 0], tl: [44, 106], tr: [40, 102], zl: 9, zr: 13, jl: 'buka', jr: 'buka', alis: -.3, mulut: .4")
pose('tangkap',"hy: 64, hx: -9, cd: -.06, kl: [-34, 0], kr: [22, 0], tl: [30, 84], tr: [22, 81], zl: 8, zr: 13, jl: 'buka', jr: 'buka', alis: -.3, mulut: .8")
s=s.replace("/** Benda yang benar-benar menempel","""/** Titik karung yang dipeluk: bertumpu di kedua telapak. Kembalikan [x, y, sudut] cm di ruang tokoh. */
export function peluk(st, R, hr) { const T = (n, z) => [R[n][0] * cos(hr) + (n === 'tl' ? 1 : -1) * z * sin(hr), R[n][1]], A = T('tl', st.zl ?? 12), B = T('tr', st.zr ?? 12); return [(A[0] + B[0]) / 2 + 1, (A[1] + B[1]) / 2 + 13, max(-.35, min(.35, (A[1] - B[1]) * .02 - (st.cd || 0) * .5))]; }
/** Lemparan: dari tangan pelempar ke tangan penangkap, melengkung karena gravitasi, berputar sekali dan tiba tepat di sudut tangkapan. */
function lintasan(b, t) { const [t0, t1] = b.lempar, a = b._a ||= b._dari(t0), z = b._z ||= b._ke(t1), u = min(1, max(0, (t - t0) / (t1 - t0))), h = (b.busur ?? 24); return [campur(a[0], z[0], u), campur(a[1], z[1], u) + 4 * h * u * (1 - u), campur(a[2], z[2] - 2 * PI * (b.putaran ?? 1), u)]; }
/** Benda yang benar-benar menempel""",1)
a="garis, elip) { const T ="; assert s.count(a)==1; s=s.replace(a,"garis, elip, lapis = 1) { const T =")
a="if (t < (b.dari ?? -1)"; assert s.count(a)==1
s=s.replace(a,"if ((b.jenis === 'karung' && !(b.lempar && t >= b.lempar[0]) ? 0 : 1) !== lapis) continue; if (b.lempar && t >= b.lempar[1]) continue; if (t < (b.dari ?? -1)",1)
a="    if (b.jenis === 'karung') S.di("; assert s.count(a)==1; s=s.replace(a,"    if (b.jenis === 'karung') [x, y, a] = b.lempar && t >= b.lempar[0] ? lintasan(b, t) : peluk(st, R, hr);\n"+a.replace("S.di(","S.di("))
s=s.replace("S.di([x, y - 2], a, () =>","S.di([x, y], a, () =>",1)
open(A,'w').write(s)
W='kk/engine/warga.js'
ed(W,[("import { telapak, siapLaku, gambarBarang }","import { telapak, siapLaku, gambarBarang, peluk }"),
("if (balik) muka(); for (const k of dua) k.save(); p.gambar(","if (balik) muka(); if (W.Q && W.o.barang) gambarBarang(S, W.o, R, st, t, hr, garis, elip, 0); for (const k of dua) k.save(); p.gambar("),
("/** Gambar satu warga di ruang","""/** Sambungkan pelempar dan penangkap: barang.ke = nama penangkap. Titik lepas dan titik tangkap diambil dari tangan yang sebenarnya. */
export function sambungLempar(L, hadap) { const titik = (w, t) => { const hr = (hadap(w.o, t) ?? 24) * PI / 180, st = w.st(t), [x, y, a] = peluk(st, w.p.rangka(st), hr), ar = w.o.arah || 1; return [w.x(t) * 100 + ar * x, y + (w.Q?.y(t) || 0) * 100, ar * a]; }; for (const w of L) for (const b of [].concat(w.o.barang || [])) if (b.lempar) { const k = L.find((q) => q.o.nama === b.ke); if (!k) throw new Error('Penangkap tidak ada: ' + b.ke); const ar = w.o.arah || 1, lokal = (q) => (t) => { const [x, y, a] = titik(q, t); return [(x - w.x(t) * 100) * ar, y, a * ar]; }; delete b._a; delete b._z; b._dari = lokal(w); b._ke = lokal(k); } }
/** Gambar satu warga di ruang""")])
S='kk/engine/sinema.js'
ed(S,[("import { buatWarga, gambarWarga, KERJA }","import { buatWarga, gambarWarga, sambungLempar, KERJA }"),
("A.warga.sort((a, b) => (a.o.z || 0) - (b.o.z || 0)); }","sambungLempar(A.warga, (o, t) => (o.hadap === undefined ? undefined : hadapPada({ a: o }, t))); A.warga.sort((a, b) => (a.o.z || 0) - (b.o.z || 0)); }"),
(".map((k) => [A.w.nyata(k.t), .75 * k.kuat]) : [])]; for (const [q, k] of GC) { const u = ln0 - q; if (u >= 0 && u < .5) { const a = k * .030 * C.lebar / 4 * (1 - u / .5) ** 2;",".map((k) => [A.w.nyata(k.t), .75 * k.kuat]) : []), ...(A.L ? A.L.efek.filter((e) => e.j === 'gelegar').map((e) => [A.w.nyata(e.t), 3.2, 1.0]) : [])]; for (const [q, k, lm = .5] of GC) { const u = ln0 - q; if (u >= 0 && u < lm) { const a = k * .030 * C.lebar / 4 * (1 - u / lm) ** 2;"),
("for (const k of A.L.kena) { if (!k.balas || /elak|salto/i.test(k.balas)) continue; const u = ln0 - A.w.nyata(k.t), b","for (const k of A.L.kena.concat(A.L.efek.filter((e) => e.j === 'gelegar').map((e) => ({ t: e.t, x: e.x, y: -1.1, kuat: 1.3, balas: 'tanah' })))) { if (!k.balas || /elak|salto/i.test(k.balas)) continue; const u = ln0 - A.w.nyata(k.t), b"),
("const n = px > 220 ? 11 : px > 95 ? 7 : px > 50 ? 5 : 4;","const sm = Math.min(px, 120), rana = .5 * sm / px, n = Math.max(3, Math.min(11, Math.ceil(sm / 11)));"),
("await renderAt(t + .5 / 24 * i / n)","await renderAt(t + rana / 24 * i / n)")])
ed('kk/engine/efek.js',[("  pilar(c, g, E, e, W) {","""  /** Hantaman yang meretakkan tanah: kawah retak besar, bongkahan muncrat, dua gulungan debu menyapu ke samping. */
  gelegar(c, g, E, e, W) { const u = E.t - e.t; if (u < 0 || u > 2.6) return; const R = e.R || 2, b = floor(e.t * 53), Q = { ...E, tc: E.t }, w = '132,108,82'; retakLantai(c, g, Q, { t0: e.t, x: e.x, benih: b + 3, R, n: 18, w: W[1] }); retakLantai(c, g, Q, { t0: e.t + .05, x: e.x, benih: b + 9, R: R * .6, n: 11, w: W[1] }); pecahan(c, g, Q, { t0: e.t, x: e.x, y: .05, n: 46, benih: b, v: [2.4, 7.4], ukur: [.015, .10], W: BUMI.tanah || BUMI.kuat, sebar: .55 }); for (const s of [-1, 1]) for (let i = 0; i < 3; i++) kepul(c, u - i * .05, { x: e.x + s * (.25 + .5 * i + 1.5 * (1 - Math.exp(-u * 3.2))), y: .06, n: 13, R: .34 + .07 * i, naik: .34, lebar: .5, w, a: .40, benih: b + i * 7 + s, lama: 1.3 }); kepul(c, u, { x: e.x, y: .1, n: 12, R: .42, naik: 1.1, lebar: .5, w, a: .32, benih: b + 40, lama: 1.2 }); },
  pilar(c, g, E, e, W) {"""),("for (const n of ['retak', ","for (const n of ['retak', 'gelegar', ")])
ed('kk/engine/jurus.js',[("efek: [{ j: 'retak', t: .81, x: 1.02, R: 1.2 }, { j: 'pilar', t: .83,","efek: [{ j: 'gelegar', t: .81, x: 1.02, R: 2.1 }, { j: 'pilar', t: .87,")])
ed('kk/scripts/laga.mjs',[("else if (e.j === 'lesat')","else if (e.j === 'gelegar') { tr(e.t - .42, 'hisap', .7); tr(e.t, 'gelegar', 1.25); tr(e.t + .10, 'tanah_retak', 1.0); } else if (e.j === 'pilar') for (let q = 0; q < 4; q++) tr(e.t + .05 + q * .055, 'tanah_retak', .5 - .06 * q); else if (e.j === 'lesat')")])
s=open('laga2.py').read(); a='''b(0,"kanan","badan",[2.6,2.2],dx=-.2,miring=[-.05,-.12],pandang=-.25),b(.72,"dua","kaki",[3.3,3.7],miring=[.10,.14],pakai="cambuk"),b(1.12,'''; assert s.count(a)==1
s=s.replace(a,'''b(0,"kanan","badan",[2.7,2.5],dx=-.2,miring=[-.05,-.09],pandang=-.25),b(.50,"kanan","badan",[3.0,2.7],dx=-.55,miring=[-.10,-.02],pandang=-.20,alir=.26),b(.99,"dua","kaki",[3.3,3.7],miring=[.06,.12],alir=.22),b(1.22,'''); a='lakon={"lambat":[[3.98,4.30,.40]]}'; assert s.count(a)==1; s=s.replace(a,'lakon={"lambat":[[.815,.90,.30],[3.98,4.30,.40]]}'); open('laga2.py','w').write(s)
s=open('eps2b.py').read()
a="barang=[{'jenis':'karung','sampai':1.24},{'jenis':'karung','dari':1.24,'terbang':[1.24,1.66,150,98],'asal':[50,124],'busur':30}]"; assert s.count(a)==1; s=s.replace(a,"barang={'jenis':'karung','lempar':[1.25,1.70],'ke':'penangkap','busur':26},x=-.62,z=.1")
a="barang={'jenis':'karung','dari':1.665},hadap=24); cari(3,ker='tegak')['x']=1.32"; assert s.count(a)==1; s=s.replace(a,"barang={'jenis':'karung','dari':1.70},hadap=24,nama='penangkap',x=1.05,z=.1,arah=-1)")
a="barang=[{'jenis':'karung','sampai':.78},{'jenis':'karung','dari':.78,'terbang':[.78,1.08,118,98],'asal':[50,124],'busur':16}]"; assert s.count(a)==1; s=s.replace(a,"barang={'jenis':'karung','lempar':[.80,1.16],'ke':'penangkap','busur':18},x=-.55,z=.1")
a="barang={'jenis':'karung','dari':1.085},hadap=24)"; assert s.count(a)==1; s=s.replace(a,"barang={'jenis':'karung','dari':1.16},hadap=24,nama='penangkap',z=.1)")
open('eps2b.py','w').write(s)
