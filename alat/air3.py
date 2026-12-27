E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(E+f,'w').write(s)
ed('rohair.js',[
 ("const bahanAir = (pj) =>","const bahanAir = (pj, tr = 0) =>"),
 ("pj: { value: pj }, q:","pj: { value: pj }, tr: { value: tr }, q:"),
 ("uniform float t, pj, q;","uniform float t, pj, q, tr;"),
 ("+ N.z * .10 - .06;","+ N.z * .10 - .06 + tr;"),
 ("vec3(.045, .15, .40), vec3(.10, .37, .72)","vec3(.012, .045, .17), vec3(.030, .135, .36)"),
 ("vec3(.31, .67, .89)","vec3(.12, .40, .62)"),("vec3(.70, .90, .97)","vec3(.46, .74, .84)"),
 ("vec3(.95, .99, 1.), bu * .95","vec3(.90, .96, .98), bu * .92"),
 ("c * 1.18 + .05, q * .5","c * 1.10 + .012, q * .5"),("kNyala: .20, garis","kNyala: .05, garis"),
 ("this.mK = bahanAir(3.2);","this.mK = bahanAir(3.2, .10); this.mC = bahanAir(1.6, .06);"),
 ("    const bt = bahan('#4fb2ea'","    this.cip = [...Array(15)].map((_, i) => { const q = lancip(17 + (i * 7) % 11, 2.5 + (i % 3) * .5, this.mC, (i % 2 ? 1 : -1) * 9); G.add(q); return q; });\n    const bt = bahan('#4fb2ea'"),
 ("[this.mA, this.mB, this.mK]) {","[this.mA, this.mB, this.mK, this.mC]) {"),
 ("V(x0 + 46, y0 + 58, -44), V(x0 + 84 + g(2, 1.2), y0 + 96, -26), V(x0 + 82 + g(3, 1.1, 1), y0 + 140 + g(3, 1.5), -4), V(x0 + 92 + g(3, 1.1, 1), y0 + 160 + g(3, 1.5), 12)","V(x0 + 46, y0 + 58, -52), V(x0 + 82 + g(2, 1.2), y0 + 96, -56), V(x0 + 78 + g(3, 1.1, 1), y0 + 142 + g(3, 1.5), -60), V(x0 + 90 + g(3, 1.1, 1), y0 + 164 + g(3, 1.5), -56)"),
 ("this.P = P; }","this.P = P; }\n    // cipratan: lidah air yang terlempar dari sisi luar badan roh, bergeser mengikuti arus\n    this.cip.forEach((q, i) => { const u = (i / 15 + t * .11 + .13 * (i % 2)) % 1, k = roh > .05 && this.P ? hal(.10, .26, u) * (1 - hal(.84, .97, u)) * roh * (.7 + .3 * sin(t * 3 + i * 2)) : 0; q.visible = k > .02; if (!q.visible) return; const n = min(B.n - 2, Math.floor(u * B.n)), p = this.P[n], d = this.P[n + 2].clone().sub(this.P[max(0, n - 1)]).normalize(), a = i * 2.1, X = V(cos(a), sin(a), sin(a * 1.3)); X.addScaledVector(d, -X.dot(d)).normalize(); const ke = d.clone().multiplyScalar(-1).addScaledVector(X, .55).normalize(), Y = X.clone().addScaledVector(ke, -X.dot(ke)).normalize(), Zc = ke.clone().negate().cross(Y); q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(ke.clone().negate(), Y, Zc)); q.position.copy(p).addScaledVector(X, 6.2); q.scale.setScalar(k); });"),
])
ed('hiasan.js',[("air: { w: ['#0a3a9a', '#2f94ea', '#c4f0ff'], jilat: 13, rapat: 12, kerut: .024, laju: .5, tajam: .7 }","air: { w: ['#0b2f78', '#2478c8', '#8fd4f2'], jilat: 9, rapat: 11, kerut: .022, laju: .42, tajam: .55 }")])
ed('gaya.js',[("Q.position.set(-1, 7.2, 0); Q.rotation.set(.03, 0, -.08);","Q.position.set(-1, 8.6, 0); Q.rotation.set(.03, 0, -.10);"),
 ("[14.6, 16.4], [16.2, 9], [17.6, 1.6], [18.4, .2]","[14.8, 16.4], [17.2, 9], [19.4, 1.6], [20.2, .2]"),
 ("T.CylinderGeometry(17.0, 18.0, 2.4,","T.CylinderGeometry(18.9, 19.7, 2.4,"),
 ("lengan: { r: [5.6, 6.2, 7.6, 9.6, 11.6, 12.6], s: .88, kendur: 6","lengan: { r: [5.6, 6.2, 7.2, 8.6, 10.6, 12.2], s: .88, kendur: 5"),
 ("bahan('#fff', { map: tekstur(c), kasar: .6, kain: 1, dua: 1 })); G.add(q); const pb","bahan('#fff', { map: tekstur(c), kasar: .6, kain: 1, dua: 1, nyala: '#cfe6f8', kNyala: .22 })); G.add(q); const pb")])
s=open(E+'tubuh3d.js').read(); a="if (nb > 1) { const n = d.wj.W[3], b = new T.Mesh(new T.OctahedronGeometry"; assert s.count(a)==1; s=s.replace(a,a.replace("nb > 1","nb > 1 && !d.wj.tanpaBahu")); open(E+'tubuh3d.js','w').write(s)
ed('petarung.js',[("kuncirPanjang: 80,","kuncirPanjang: d.gaya === 'pendekarAir' ? 124 : 80,")])
