// Senjata GLB di tangan, mulut, dan pinggang tokoh. Satuan: 100 = 1 m. Bilah sepanjang +x, pusat genggaman di titik asal.
import * as T from '../lib/three.module.js'; import { MODEL, model } from './muat.js';
const PI = Math.PI;
/** Katana Zoro berlisensi tanpa turunan: bentuk, warna, dan teksturnya dibiarkan persis; tanpa garis tepi. */
const ASLI = new Set(['katana_zoro', 'katana_zoro_sarung']);
const buat = (nama, garis, tebal = .22, nyala = 1.5) => { if (!MODEL[nama]) return null; const asli = ASLI.has(nama), G = model(nama, { ubah: (b) => { if (asli) return; b.metalness = Math.min(b.metalness, .55); if (b.emissiveMap) { b.emissiveIntensity = nyala; b.userData.petaNyala = b.emissiveMap; } } }); if (!asli && garis) for (const m of [...G.children]) { const k = new T.Mesh(m.geometry, garis(tebal)); k.userData.garis = 1; m.add(k); } return G; };
const ganti = (q, G, s = 1, x = 0, cahaya = 1) => { if (!q || !G) return; q.mesh.visible = false; if (!cahaya) q.grup.remove(q.cahaya); G.scale.setScalar(s); G.position.x = x; q.grup.add(G); q.model = G; };
export const kenshin = (d) => d.unsur === 'petir' && /katana/i.test(d.rupa || d.senjata || '');
/** Pasang model menggantikan senjata relief. nb = tahap evolusi 0..3. */
export function pasangSenjata(A, d, nb, garis) {
  if (!A.alat) return;
  if (kenshin(d)) { const s = /^w_/.test(d.senjata) && !d.rupa ? 1 : 1.24; ganti(A.alat[0], buat('katana_ungu', garis), s); ganti(A.alat[1], buat('katana_putih', garis), s); ganti(A.gigit, buat('katana_zoro', garis), s); }
  else if (d.unsur === 'magma' && d.senjata === 'kapak') { // Carmen: normal kapak gelap, evolusi 1 kapak lama (relief), evolusi 2 kapak iblis, evolusi 3 trisula iblis
    if (!nb) ganti(A.alat[0], buat('kapak_magma', garis, .3, 2.2), 1.3, 14, 0);
    else if (nb === 2) ganti(A.alat[0], buat('kapak_hitam', garis, .3, 3.2), 1.3, 22, 0);
  }
}
/** Pinggang Kenshin: dua katana bersarung (putih, Zoro) dan satu sarung kosong milik katana ungu yang sedang digenggam. */
export function sabukModel(d, garis) {
  if (d.unsur !== 'petir' || !MODEL.katana_putih || !MODEL.katana_zoro) return null; const G = new T.Group();
  [['katana_putih', 6.6], ['katana_zoro', 6.2], ['katana_ungu', 5.8]].forEach(([n, geser], i) => { const g = new T.Group(); g.add(buat(n + '_sarung', garis)); if (geser) { const p = buat(n, garis); p.rotation.y = PI; p.position.x = geser; p.userData.gagangPinggang = 1; g.add(p); if (n === 'katana_ungu') { p.visible = !d.senjata; G.userData.ungu = { p, x0: geser }; } } g.scale.setScalar(.94 - i * .03); g.position.set(-3 - i * 2.5, 1.5 - i * 4.4, -(16.5 + i * 1.6)); g.rotation.set(0, -.20 - i * .07, .30 + i * .15); G.add(g); });
  return G;
}
