// Aset kecil suasana sebagai model three.js mengilap. Tiap bentuk dirender sekali menjadi sprite (cepat dan selalu sama).
import * as T from './lib/three.module.js';
const { sin, cos, PI, round, abs } = Math;
let R = null; const simpan = new Map();
/** Render objek three.js ke kanvas. kotak = [x0, y0, lebar, tinggi] meter, ppm = piksel per meter. */
function sprite(kunci, kotak, ppm, buat) {
  let s = simpan.get(kunci); if (s) return s;
  const [x0, y0, w, h] = kotak, pw = round(w * ppm), ph = round(h * ppm);
  if (!R) { R = new T.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true }); R.setClearColor(0, 0); R.outputColorSpace = T.SRGBColorSpace; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .78; }
  R.setSize(pw, ph, false);
  const S = new T.Scene(), cam = new T.OrthographicCamera(x0, x0 + w, y0 + h, y0, .1, 40); cam.position.z = 10;
  S.add(new T.HemisphereLight('#dfeeff', '#8a5a34', 1.5));
  for (const [warna, kuat, x, y, z] of [['#fff2d8', 2.6, -3, 5, 4], ['#9fd0ff', 1.6, 4, 2, 1], ['#ffffff', 1.1, 1, 1, 6]]) { const l = new T.DirectionalLight(warna, kuat); l.position.set(x, y, z); S.add(l); }
  S.add(buat()); R.render(S, cam);
  const cv = document.createElement('canvas'); cv.width = pw; cv.height = ph; cv.getContext('2d').drawImage(R.domElement, 0, 0);
  S.traverse((q) => { q.geometry?.dispose(); q.material?.dispose?.(); }); s = { cv, x0, y0, w, h }; simpan.set(kunci, s); return s;
}
/** Tempel sprite di konteks bersumbu y ke atas (satuan meter). */
export const tempel = (c, s) => { c.save(); c.translate(s.x0, s.y0 + s.h); c.scale(1, -1); c.drawImage(s.cv, 0, 0, s.w, s.h); c.restore(); };
const fisik = (color, o = {}) => new T.MeshPhysicalMaterial({ color, roughness: .32, metalness: 0, clearcoat: 1, clearcoatRoughness: .18, side: T.DoubleSide, ...o });
const M = (g, m, x = 0, y = 0, z = 0, rz = 0) => { const q = new T.Mesh(g, m); q.position.set(x, y, z); q.rotation.z = rz; return q; };

export function daun3d(warna, f) {
  return sprite('daun' + warna + f, [-.11, -.11, .22, .22], 620, () => {
    const s = new T.Shape(); s.moveTo(-.09, 0); s.bezierCurveTo(-.045, .068, .045, .06, .095, 0); s.bezierCurveTo(.045, -.06, -.045, -.068, -.09, 0);
    const g = new T.ShapeGeometry(s, 24), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, abs(P.getY(i)) * .45 + P.getX(i) ** 2 * 1.6); g.computeVertexNormals();
    const G = new T.Group(); G.add(M(g, fisik(warna, { roughness: .28 })));
    const urat = fisik('#6a5a20'); G.add(M(new T.CylinderGeometry(.0022, .0035, .2, 6), urat, -.005, 0, .012, PI / 2));
    for (let i = -2; i <= 2; i++) for (const k of [1, -1]) G.add(M(new T.CylinderGeometry(.0012, .0018, .045, 5), urat, i * .028 + .012, k * .016, .016, PI / 2 - k * .85));
    const a = f / 24 * PI * 2; G.rotation.set(a * 2 % (PI * 2), a, a + .4); return G; });
}
export function kupu3d(warna, f) {
  return sprite('kupu' + warna + f, [-.13, -.12, .26, .24], 560, () => {
    const G = new T.Group(), buka = .15 + 1.15 * (f / 9), w1 = fisik(warna, { roughness: .2, emissive: warna, emissiveIntensity: .12 }), tepi = fisik('#221820'), titik = fisik('#fff6e0', { emissive: '#fff6e0', emissiveIntensity: .3 });
    for (const k of [1, -1]) { const sayap = new T.Group();
      for (const [x, y, rx, ry, a] of [[.058, .03, .062, .042, .55], [.043, -.032, .04, .033, -.55]]) for (const [skala, m, z] of [[1.13, tepi, -.001], [1, w1, 0]]) { const e = M(new T.CircleGeometry(1, 32), m, k * x, y, z, k * a); e.scale.set(rx * skala, ry * skala, 1); sayap.add(e); }
      sayap.add(M(new T.SphereGeometry(.008, 10, 8), titik, k * .082, .045, .003)); sayap.add(M(new T.SphereGeometry(.006, 10, 8), titik, k * .055, -.04, .003));
      sayap.rotation.y = -k * (PI / 2 - buka * PI / 2.6) * .92; G.add(sayap); }
    const badan = M(new T.CapsuleGeometry(.009, .07, 6, 12), fisik('#2a1c22', { metalness: .4 })); G.add(badan); G.add(M(new T.SphereGeometry(.013, 14, 10), tepi, 0, .05));
    for (const k of [1, -1]) { G.add(M(new T.CylinderGeometry(.0015, .0015, .045, 5), tepi, k * .012, .078, 0, -k * .45)); G.add(M(new T.SphereGeometry(.0042, 8, 6), tepi, k * .023, .098)); }
    G.rotation.x = -.5; return G; });
}
export function burung3d(f) {
  return sprite('burung' + f, [-.5, -.3, 1, .6], 180, () => {
    const G = new T.Group(), bulu = fisik('#3a3848', { roughness: .45 }), k = sin(f / 10 * PI * 2);
    const b = M(new T.SphereGeometry(.05, 20, 14), bulu); b.scale.set(.9, .8, 1.8); G.add(b); G.add(M(new T.SphereGeometry(.032, 16, 12), bulu, .01, .035, .06)); const pr = M(new T.ConeGeometry(.011, .04, 8), fisik('#e8a030'), .02, .03, .1); pr.rotation.x = PI / 2; G.add(pr);
    // tiap sayap dua ruas: pangkal naik-turun, ujung menyusul, jadi melengkung seperti burung sungguhan
    for (const s of [1, -1]) { const a = .30 + .50 * k, e = a - .55 - .35 * k, P0 = [s * .02, .015], P1 = [s * (.02 + .2 * cos(a)), .015 + .2 * sin(a)], P2 = [P1[0] + s * .24 * cos(e), P1[1] + .24 * sin(e)], w = new T.Shape(); w.moveTo(P0[0], P0[1] + .022); w.quadraticCurveTo(P1[0], P1[1] + .035, P2[0], P2[1]); w.quadraticCurveTo(P1[0], P1[1] - .04, P0[0], P0[1] - .03); G.add(M(new T.ShapeGeometry(w, 18), bulu)); }
    return G; });
}
/** Tiang lampu atau obor: besi gelap mengilap, kuningan, kaca, dan inti menyala. */
export function tiang3d(T_, warna, obor) {
  return sprite('tiang' + T_ + warna + obor, [-.34, -.08, .68, T_ + .66], 300, () => {
    const G = new T.Group(), besi = fisik('#2b2e36', { metalness: .85, roughness: .28 }), emas = fisik('#c99a48', { metalness: .9, roughness: .22 });
    const sil = (r1, r2, h, m, y, n = 24) => G.add(M(new T.CylinderGeometry(r1, r2, h, n), m, 0, y));
    sil(.1, .14, .07, besi, .035); sil(.055, .08, .07, emas, .1); sil(.024, .034, T_ - .14, besi, T_ / 2 + .06); for (const y of [.3, T_ * .55, T_ - .14]) sil(.042, .042, .03, emas, y);
    if (obor) { G.add(M(new T.LatheGeometry([[.03, -.1], [.055, -.05], [.12, .06], [.135, .1], [.11, .11], [.02, .09]].map((p) => new T.Vector2(...p)), 32), emas, 0, T_)); const bara = fisik('#ff6a20', { emissive: '#ff5a10', emissiveIntensity: 1.6 }); for (let i = 0; i < 7; i++) G.add(M(new T.DodecahedronGeometry(.032), bara, cos(i * 2.4) * .07, T_ + .1, sin(i * 2.4) * .07)); }
    else { sil(.15, .1, .05, emas, T_); const kaca = fisik(warna, { transparent: true, opacity: .55, roughness: .06, emissive: warna, emissiveIntensity: .55, side: T.FrontSide }); const k = M(new T.CylinderGeometry(.14, .11, .3, 6), kaca, 0, T_ + .17); k.rotation.y = .3; G.add(k);
      G.add(M(new T.SphereGeometry(.055, 20, 14), new T.MeshBasicMaterial({ color: '#fff4cc' }), 0, T_ + .16));
      for (let i = 0; i < 6; i++) { const a = i / 6 * PI * 2 + .3, b = M(new T.CylinderGeometry(.008, .008, .31, 8), besi, sin(a) * .128, T_ + .17, cos(a) * .128); G.add(b); }
      G.add(M(new T.ConeGeometry(.21, .14, 6), besi, 0, T_ + .39)); G.add(M(new T.SphereGeometry(.03, 14, 10), emas, 0, T_ + .49)); }
    return G; });
}
