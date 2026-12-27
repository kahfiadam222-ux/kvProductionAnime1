// Peliharaan: serigala kecil yang ikut berevolusi. n = 1 anak serigala perak, 2 remaja berkalung emas, 3 besar bersurai emas. Menghadap +x, telapak di y = 0.
import * as T from './lib/three.module.js';
export function serigalaKecil(bahan, n = 1) {
  const { sin, cos, PI, max } = Math, akar = new T.Group(), isi = new T.Group(); akar.add(isi);
  const bulu = bahan(['#c9ced9', '#e4e7ee', '#fbf6e8'][n - 1], { kasar: .8 }), muda = bahan('#ffffff', { kasar: .85 }), tua = bahan(['#7d8598', '#8d93a6', '#d9a32c'][n - 1], { kasar: .7 }), hitam = bahan('#181820', { kasar: .3 }), mata = bahan(n === 3 ? '#ffd040' : '#3fc8d8', { kasar: .1, nyala: n === 3 ? '#ffd040' : '#3fc8d8', kNyala: .6 }), emas = bahan('#eab53c', { kasar: .22, logam: .8 });
  const bola = (x, y, z, sx, sy, sz, b, p = isi) => { const m = new T.Mesh(new T.SphereGeometry(1, 22, 16).scale(sx, sy, sz), b); m.position.set(x, y, z); p.add(m); return m; };
  const kerucut = (x, y, z, r, t, b, p = isi, rx = 0, rz = 0) => { const m = new T.Mesh(new T.ConeGeometry(r, t, 14), b); m.position.set(x, y, z); m.rotation.set(rx, 0, rz); p.add(m); return m; };
  // badan, dada, kaki
  bola(-3, 20, 0, 15, 10.5, 9.5, bulu); bola(6, 19, 0, 8, 10, 8.4, muda);
  for (const x of [-12, 8]) for (const s of [1, -1]) { const k = new T.Mesh(new T.CylinderGeometry(3, 2.4, 15, 12), bulu); k.position.set(x, 9, s * 5.4); isi.add(k); bola(x + 1.4, 2.2, s * 5.4, 4, 2.4, 3.2, muda); }
  // kepala
  const kp = new T.Group(); kp.position.set(12, 33, 0); isi.add(kp);
  bola(0, 0, 0, 10, 9.6, 10.4, bulu, kp); bola(8.6, -2.6, 0, 6.6, 4, 5, muda, kp); bola(14.8, -1.6, 0, 1.7, 1.5, 2, hitam, kp);
  for (const s of [1, -1]) { bola(8.6, 2, s * 4.6, 1.5, 2.2, 1.9, mata, kp); bola(9.9, 2, s * 4.8, .6, 1.5, .8, hitam, kp); const t = kerucut(-2, 11.6, s * 6.4, 4.4, 11, bulu, kp, s * .3, .12); t.scale.z = .75; kerucut(-.6, 10.8, s * 6.4, 2.6, 7.4, tua, kp, s * .3, .12); kerucut(-1, -3, s * 9.6, 3.4, 8, muda, kp, s * 2.1); }
  // ekor tebal
  const ek = new T.Group(); ek.position.set(-16, 23, 0); isi.add(ek);
  [[-3, 2, 5], [-7.5, 6, 6.4], [-11, 11.5, 6.8], [-12, 18, 5.6], [-10.5, 23, 3.6]].forEach(([x, y, r], i) => bola(x, y, 0, r, r, r, i > 2 ? muda : bulu, ek));
  if (n >= 2) { const k = new T.Mesh(new T.TorusGeometry(8.2, 1.3, 8, 30), emas); k.position.set(9, 26, 0); k.rotation.set(PI / 2, -.7, 0); k.rotation.order = 'YXZ'; isi.add(k); bola(16, 23, 0, 2.2, 2.8, 2.2, mata); }
  if (n >= 3) { for (let i = 0; i < 16; i++) { const a = i / 16 * PI * 2, m = kerucut(6 - 2.5 * max(0, cos(a)), 28 + cos(a) * 9.4, sin(a) * 9.6, 3.4, 13, i % 2 ? tua : muda); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(-.85, cos(a), sin(a)).normalize()); } for (let i = 0; i < 4; i++) kerucut(-4 - i * 4.4, 31 - i * .8, 0, 2.6, 10 - i, tua, isi, 0, .7); }
  isi.scale.setScalar([.66, .96, 1.38][n - 1]);
  return { grup: akar, atur(t, H, lantai = 0, tampil = true) { akar.visible = tampil; akar.position.set(H.x - 2 - n * 6, lantai, 36 + n * 11); ek.rotation.x = .32 * sin(t * 4.2); ek.rotation.z = .08 * sin(t * 2.1); kp.rotation.y = -.35 + .14 * sin(t * .9); kp.rotation.z = .06 * sin(t * 1.7); isi.position.y = .5 * sin(t * 2.6); } };
}
