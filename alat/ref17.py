def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]); return s.replace(a,b)
E='kk/engine/'
s=open(E+'tubuh3d.js').read()
s=ganti(s,"bx = nb === 3 ||","bx = this.d.senjata === 'kapak' ? [-215, -62, 215, 296] : nb === 3 ||"); open(E+'tubuh3d.js','w').write(s)
s=open(E+'magma.js').read()
s=ganti(s,"bagian = 'belakang' }) {","bagian = 'belakang', dy = 0 }) {")
s=ganti(s,"W = (6.5 + 4.2 * k) * buka","W = (8 + 6.2 * k) * buka")
s=ganti(s,"y: (r() - .5) * 7 + 3.4 * sin(v * 9 + seed), w: (.45 + .8 * r()) * (1 - v ** 3) * min(1, v * 7 + .35)","y: dy * v + (r() - .5) * 7 + 3.4 * sin(v * 9 + seed), w: (.45 + .8 * r()) * (1 - v ** 4) * min(1, v * 7 + .35) * (1 - dy * .02 * v)")
s=ganti(s,"(sg > 0 ? 1 : .62), y =","(sg > 0 ? 1 : .42), y =")
a=s.index("    const N = floor(120 + 50 * k)"); b=s.index("    // asap abu dan bara melayang")
s=s[:a]+r"""    // pancuran menyambung: tiap urat lahar adalah satu aliran balistik yang meruncing dan mendingin ke ujung
    const v0 = Math.sqrt(2 * G * H), J = 7 + Math.round(3.2 * k), umur = min(q, 2 * v0 / G + .05), U = []; for (let j = 0; j < J; j++) { const sd = ((j + .5) / J - .5) * .52 + (b() - .5) * .14, kr = 1 - 1.5 * abs(sd) - .22 * b(), fz = b() * TAU, lb = (2.6 + 3.0 * b()) * (.7 + .22 * k) * (1 - .8 * abs(sd)), P = []; for (let i = 0; i <= 30; i++) { const pt = umur * i / 30, ts = q - pt; if (ts > lama * .92) continue; const pg = kr * (.84 + .16 * sin(ts * 9 + fz)) * (1 - .4 * max(0, ts) / lama), vy = v0 * pg, vx = v0 * (sd + .045 * sin(ts * 14 + fz)) * kr, y = vy * pt - G / 2 * pt * pt; if (i > 2 && y < -2) break; P.push([X + (j / J - .5) * 8 + vx * pt, Y + y, pt]); } if (P.length > 2) U.push({ P, lb, sj: P[0][2] > .02 ? 1 : 0, T0: 2 * v0 * kr / G }); }
    const pita = (z, P, f, w) => { const L = [], R = []; P.forEach((p, i) => { const a = P[max(0, i - 1)], d = P[min(P.length - 1, i + 1)], l = hypot(d[0] - a[0], d[1] - a[1]) + 1e-3, h = f(i / (P.length - 1)); L.push([p[0] - (d[1] - a[1]) / l * h, p[1] + (d[0] - a[0]) / l * h]); R.push([p[0] + (d[1] - a[1]) / l * h, p[1] - (d[0] - a[0]) / l * h]); }); pol(z, L, R, w); };
    for (const [z, fk, sh, al] of [[c, 1.45, -.42, 1], [c, 1, -.12, 1], [g, 1.05, -.16, .85], [c, .55, .14, 1], [g, .5, .10, .9]]) for (const { P, lb, sj, T0 } of U) { const y0 = P.reduce((v, p) => min(v, p[1]), 1e9), y1 = P.reduce((v, p) => max(v, p[1]), -1e9), e = P[P.length - 1], gr = z.createLinearGradient(P[0][0], P[0][1], e[0], e[1] + (abs(e[1] - P[0][1]) < 12 ? y1 - y0 : 0)); for (const u of [0, .35, .7, 1]) gr.addColorStop(u, rgba(suhu((1.02 - .62 * u * min(1.2, e[2] / T0 + .2) + sh) * panas), al)); pita(z, P, (v) => lb * fk * (sj ? min(1, v * 6 + .1) : .75 + .5 * min(1, v * 5)) * (1 - v) ** .55 * (1 + .22 * sin(v * 17 - q * 22 + lb * 5)) + .25, gr); }
    const N = floor(70 + 36 * k), B = []; for (let i = 0; i < N; i++) { const ts = b() * lama * .92, kr = .62 + .48 * b(), sd = (b() + b() + b() - 1.5) * .46, z = (.7 + 2.2 * b() ** 2.4) * (.75 + .2 * k), f = b(), pt = q - ts; const pg = (.80 + .20 * sin(ts * 11 + m * 2)) * (1 - .4 * ts / lama), vy = v0 * kr * pg, vx = v0 * sd * pg; if (pt < 0) continue; const y = vy * pt - G / 2 * pt * pt; if (y < -3 && vy - G * pt < 0) continue; const VY = vy - G * pt, ln = min(2.2, 1 + hypot(vx, VY) / 260); B.push([X + (f - .5) * 6 + vx * pt, Y + y, atan2(VY, vx), z, ln, 1.0 - pt * (.95 - .3 * kr) - .12 * f]); }
    for (const [x, y, a, z, ln, p] of B) { c.save(); c.translate(x, y); c.rotate(a); c.fillStyle = rgba(suhu(p * .78 * panas), 1); c.beginPath(); c.ellipse(0, 0, z * ln, z * .8, 0, 0, TAU); c.fill(); c.restore(); if (p > .2) { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = rgba(suhu(p * panas), min(1, p)); g.beginPath(); g.ellipse(0, 0, z * ln * .75, z * .5, 0, 0, TAU); g.fill(); g.restore(); } }
"""+s[b:]
s=ganti(s,"hypot, atan2 } = Math","hypot, atan2, abs } = Math")
s=ganti(s,"H = (52 + 46 * k)","H = (54 + 52 * k)")
open(E+'magma.js','w').write(s)
s=open('evolusi.html').read()
s=ganti(s,"tanahT: [[2.47, 1.0, 62, 150, 1.6], [4.41, 1.9, 58, 172, 1.7], [6.53, 3.0, 56, 200, 2.6], [6.62, 2.2, -46, -125, 2.5]]","tanahT: [[2.47, .9, 58, 146, 1.55, -14], [4.41, 1.7, 54, 168, 1.65, -24], [6.53, 2.7, 50, 196, 2.6, -34], [6.62, 2.0, -52, -140, 2.5, 6]]")
s=ganti(s,"for (const [i, [h, k, a, b, l]] of","for (const [i, [h, k, a, b, l, dy]] of"); s=ganti(s,"seed: 3 + i * 4, lama: l, bagian }","seed: 3 + i * 4, lama: l, bagian, dy }")
# pohon
s=ganti(s,"- jt * jt * 70,","- jt * jt * 210,"); s=ganti(s,"if (Y < 0) continue; const h = sehat;","const h = sehat;"); s=ganti(s,"Y = y0 + (i - 1.5) * 3 -","Y = max(1.2 + e * 2.4, y0 + (i - 1.5) * 3 -"); s=ganti(s,"- e * .9), Y = max(1.2 + e * 2.4, y0 + (i - 1.5) * 3 - jt * jt * 210,","- e * .9), Y = max(1.2 + e * 2.4, y0 + (i - 1.5) * 3 - jt * jt * 210),")
s=ganti(s,"6.4 + 2 * b, e * 6","3.4 + 1.5 * b, e * 6"); s=ganti(s,"z = 4.2 * min(1,","z = 3.2 * min(1,"); s=ganti(s,"PI / 2 + .04, 46, 8.5, 0)","PI / 2 + .04, 36, 7, 0)"); s=ganti(s,"(e - .5) * 13 + jt * 12","(e - .5) * 13 + jt * 9")
s=ganti(s,"pohon(c, g, 160,","pohon(c, g, 128,"); s=s.replace("x: 1.6, R: .62","x: 1.28, R: .56").replace("x: 1.6, R: .60","x: 1.28, R: .54"); s=ganti(s,"campur(Hx, 176, u), ty = campur(Hy, 74, u)","campur(Hx, 128, u), ty = campur(Hy, 40, u)")
s=ganti(s,"[2.0, 4.3, 330], [5.5, 4.3, 330]","[2.0, 4.6, 320], [5.5, 4.6, 320]")
# bilah masuk tanah
s=ganti(s,"st, t + .3); };","st, t + .3); if (s.id === 'kawah' && t > 2.2 && t < 7.9) for (const q of [c, g]) { q.save(); q.globalCompositeOperation = q === g ? 'source-over' : 'destination-out'; q.fillStyle = '#000'; q.beginPath(); q.moveTo(48, -75); q.lineTo(48, -1); for (let i = 0; i <= 14; i++) q.lineTo(48 + i * 9, -4 + 3 * sin(i * 2.4) - i * .9); q.lineTo(175, -75); q.fill(); q.restore(); } };")
open('evolusi.html','w').write(s)
