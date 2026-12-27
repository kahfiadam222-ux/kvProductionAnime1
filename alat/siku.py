f='kk/engine/tubuh3d.js'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("pilih = (tuju) => {","pilih = (tuju, XG, kx) => {")
r("m2.sub(n.clone().multiplyScalar(m2.dot(n))); if (m2.lengthSq() < .01) m2.set(-n.y, n.x, 0); m2.normalize(); return [W, S","m2.sub(n.clone().multiplyScalar(m2.dot(n))); if (m2.lengthSq() < .01) m2.set(-n.y, n.x, 0); m2.normalize(); if (XG) { // siku mengalah ke arah yang meluruskan pergelangan dengan senjata\n          const q = W.clone().addScaledVector(XG, -L).sub(S.clone().add(W).multiplyScalar(.5)); q.sub(n.clone().multiplyScalar(q.dot(n))); const kq = min(1, q.length() / 14) * kx; if (kq > .001) { q.normalize(); const sd = m2.dot(q); q.addScaledVector(m2, max(0, -.2 - sd) * 1.1); m2.lerp(q, kq).normalize(); } } return [W, S")
r("[W, E] = pilih(P); if (W.distanceTo(P) > .05) {","[W, E] = pilih(P, w > .05 ? F.X : null, .85 * w); if (W.distanceTo(P) > .05) {")
r("for (let k = 0; k < 2; k++) { const a = P.clone().sub(E).normalize(), F = arahBebas","for (let k = 0; k < (w > .05 ? 4 : 2); k++) { const a = P.clone().sub(E).normalize(), F = arahBebas")
open(f,'w').write(s)
import re
f='kk/engine/jurus.js'; s=open(f).read()
i=s.index("  mira: { nama: 'Tarian"); a=s.index("      /** Dua tusukan pancingan",i); b=s.index("    }, elak",a)
s=s[:a]+"""      /** Dua tebasan pancingan bergantian, lalu terjangan menyilang bersama dua bayangan cerminnya. */
      anggarCermin: ({ D }) => ({ lama: 1.6, pose: [[0, 'siagaKembar'], [.17, 'tebasKiri', 'cepat'], [.33, 'tebasKanan', 'cepat'], [.48, 'silangKembar', 'lembut'], [.60, 'bukaKembar', 'cepat'], [1.05, 'bukaKembar'], [1.6, 'siagaKembar', 'lembut']], x: [[0, 0], [.17, .28, 'cepat'], [.27, .24], [.33, .48, 'cepat'], [.48, .44], [.61, D - 1.10, 'cepat'], [1.05, D - 1.06], [1.5, D - 1.5, 'lembut']], tebas: [[.10, .19, .7], [.25, .34, .7], [.50, .64, 1.1]], efek: [{ j: 'kembar', t: .47, lama: .55, geser: [[-.55, .55, -.42], [.35, .95, -.72]] }, { j: 'garis', t: .58, nyala: .62, x: D, y: 1.0, a: .55, L: 1.6 }, { j: 'garis', t: .60, nyala: .66, x: D, y: 1.08, a: -.55, L: 1.6 }], kena: [[.17, 'tebas', .35, .08], [.32, 'tebas', .4, .10], [.61, 'tebas', 1.1, .5]] }),
      /** Menepis dengan bilah menyilang, lalu langsung membelah balik. */
      balas: ({ D }) => ({ lama: 1.0, pose: [[0, 'siagaKembar'], [.10, 'silangKembar', 'cepat', { hy: 76 }], [.20, 'silangKembar', 'lembut', { hy: 64, cd: .04 }], [.31, 'bukaKembar', 'cepat'], [.62, 'bukaKembar'], [1.0, 'siagaKembar', 'lembut']], x: [[0, 0], [.10, -.08, 'cepat'], [.31, D - 1.08, 'cepat'], [.95, D - 1.4, 'lembut']], tebas: [[.02, .12, .7], [.21, .34, 1]], efek: [{ j: 'garis', t: .29, nyala: .32, x: D, y: 1.05, a: .5, L: 1.5 }, { j: 'garis', t: .30, nyala: .34, x: D, y: 1.05, a: -.5, L: 1.5 }], kena: [[.31, 'tebas', .9, .4]] }),
"""+s[b:]
k="  silangKembar: P("; s=s.replace(k,"""  tebasKanan: P({ hx: 8, hy: 66, cd: .20, kp: -.08, kl: [-42, 0], kr: [36, 0], tl: [-20, 126], tr: [48, 92], zl: 24, zr: -4, thl: 2.3, th: -.35, miringL: .4, miringR: -.5, gulL: .5, gulR: .6, pd: .35, alis: .9, mulut: .4 }),
  tebasKiri: P({ hx: 6, hy: 68, cd: .16, kp: -.06, kl: [-42, 0], kr: [36, 0], tl: [48, 94], tr: [-8, 128], zl: -4, zr: 24, thl: -.35, th: 2.2, miringL: -.5, miringR: .4, gulL: .6, gulR: .5, pd: -.35, alis: .9, mulut: .4 }),
"""+k,1)
open(f,'w').write(s)
