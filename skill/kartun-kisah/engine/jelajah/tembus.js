/** Aturan mutlak: bangunan itu benda padat. Periksa apakah tokoh atau gerobak menembus permukaan tegak setinggi tembok.
 *  Dipanggil drone.mjs untuk tiap bidikan sebelum dirender. */
import * as T from '../lib/three.module.js';
const { min, max, hypot, ceil } = Math;

/** Segmen dinding (dilihat dari atas) di sekitar kotak jejak: segitiga tegak yang tingginya minimal 0.8 m. */
function dinding(akarAdegan, lewati, K) {
  const L = [], a = new T.Vector3(), b = new T.Vector3(), c = new T.Vector3(), n = new T.Vector3(), e = new T.Vector3(), M = new T.Matrix4(), bola = new T.Sphere();
  akarAdegan.updateMatrixWorld(true);
  const kena = (g, mw) => { if (!g.boundingSphere) g.computeBoundingSphere(); bola.copy(g.boundingSphere).applyMatrix4(mw); return K.distanceToPoint(bola.center) <= bola.radius; };
  const ambil = (g, mw) => { const P = g.attributes.position, I = g.index, N = I ? I.count : P.count; for (let i = 0; i + 2 < N; i += 3) { a.fromBufferAttribute(P, I ? I.getX(i) : i).applyMatrix4(mw); b.fromBufferAttribute(P, I ? I.getX(i + 1) : i + 1).applyMatrix4(mw); c.fromBufferAttribute(P, I ? I.getX(i + 2) : i + 2).applyMatrix4(mw);
    const lo = min(a.y, b.y, c.y), hi = max(a.y, b.y, c.y); if (hi - lo < .8 || hi < K.min.y || lo > K.max.y) continue; if (min(a.x, b.x, c.x) > K.max.x || max(a.x, b.x, c.x) < K.min.x || min(a.z, b.z, c.z) > K.max.z || max(a.z, b.z, c.z) < K.min.z) continue;
    n.subVectors(b, a).cross(e.subVectors(c, a)).normalize(); if (Math.abs(n.y) > .4) continue;
    const S = [[a, b], [b, c], [c, a]].map(([p, q]) => [p.x, p.z, q.x, q.z, hypot(q.x - p.x, q.z - p.z)]).sort((p, q) => q[4] - p[4])[0]; L.push([S[0], S[1], S[2], S[3], lo, hi]); } };
  const telusur = (o) => { if (!o.visible || lewati.has(o)) return; const m = o.material; if (o.isMesh && o.geometry?.attributes.position && !o.isSkinnedMesh && !(m && (m.transparent || m.alphaTest > 0))) {
      if (o.isInstancedMesh) { for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, M); M.premultiply(o.matrixWorld); if (kena(o.geometry, M)) ambil(o.geometry, M); } } else if (kena(o.geometry, o.matrixWorld)) ambil(o.geometry, o.matrixWorld); }
    for (const q of o.children) telusur(q); };
  telusur(akarAdegan); return L;
}

const jarakSegmen = (x, z, [x0, z0, x1, z1]) => { const dx = x1 - x0, dz = z1 - z0, k = max(0, min(1, ((x - x0) * dx + (z - z0) * dz) / (dx * dx + dz * dz || 1))); return hypot(x - x0 - dx * k, z - z0 - dz * k); };
const silang = (ax, az, bx, bz, [cx, cz, dx, dz]) => { const s = (px, pz, qx, qz, rx, rz) => Math.sign((qx - px) * (rz - pz) - (qz - pz) * (rx - px)); return s(ax, az, bx, bz, cx, cz) * s(ax, az, bx, bz, dx, dz) < 0 && s(cx, cz, dx, dz, ax, az) * s(cx, cz, dx, dz, bx, bz) < 0; };

/** adegan = THREE.Scene, W = tokoh, BD = benda bidikan. Mengembalikan daftar pelanggaran [{siapa, t, di}] (satu per tokoh). */
export function periksaTembus(adegan, W, BD, dur, radius = .2) {
  const langkah = .1, jejak = [];
  const waktu = [...Array(ceil(dur / langkah) + 1)].map((_, i) => min(dur, i * langkah));
  for (const w of W) { if (w.o.tembus) continue; const ada = (t) => !(t < (w.o.muncul ?? -1) || t > (w.o.hilang ?? 1e9)); jejak.push({ siapa: w.o.nama || w.o.tokoh, P: waktu.map((t) => { if (!ada(t)) return null; const [x, z] = w.letak(t); return [x, w.tinggi(t), z, t]; }) }); }
  for (const q of BD) { if (q.b.jenis !== 'gerobak' || q.b.tembus) continue; const P = waktu.map((t) => { q.atur(t); return q.G.visible ? [q.G.position.x, q.G.position.y, q.G.position.z, t] : null; }); jejak.push({ siapa: 'gerobak' + (q.b.ikut ? ' ' + q.b.ikut : ''), P, r: .5 }); }
  const K = new T.Box3(); for (const j of jejak) for (const p of j.P) if (p) K.expandByPoint(new T.Vector3(p[0], p[1] + .4, p[2])).expandByPoint(new T.Vector3(p[0], p[1] + 1.6, p[2]));
  if (K.isEmpty()) return [];
  K.expandByVector(new T.Vector3(1, 0, 1));
  const lewati = new Set([...W.map((w) => w.G), ...W.map((w) => w.sosok?.grup).filter(Boolean), ...BD.filter((q) => q.b.ikut || q.b.terbang || q.b.jenis === 'gerobak').map((q) => q.G)]);
  const D = dinding(adegan, lewati, K), hasil = [];
  for (const { siapa, P, r = radius } of jejak) {
    let lalu = null;
    for (const p of P) {
      if (!p) { lalu = null; continue; }
      const [x, y, z, t] = p, sama = D.filter((s) => s[5] > y + .6 && s[4] < y + 1.2);
      const kena = sama.find((s) => jarakSegmen(x, z, s) < r || (lalu && hypot(x - lalu[0], z - lalu[2]) < 2 && silang(lalu[0], lalu[2], x, z, s)));
      if (kena) { hasil.push({ siapa, t: +t.toFixed(2), di: [+x.toFixed(2), +z.toFixed(2)], dinding: kena.slice(0, 4).map((v) => +v.toFixed(2)) }); break; }
      lalu = p;
    }
  }
  return hasil;
}
