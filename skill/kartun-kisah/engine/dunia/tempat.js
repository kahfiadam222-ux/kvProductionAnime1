// Wadah satu tempat: grup lantai/utama/depan, instans tumbuhan dan batu, lampu, dan medan tanah yang kisi-kisinya mengikuti kamera.
import { Rupa, acak, TAU, jepit, campur, halus, fb, pg, bs, sel, hex, aduk } from './rupa.js';
export const DK = 7, HC = 1.25;
const { sin, cos, min, max, abs, hypot, PI, exp, sqrt, pow } = Math;
export class Tempat {
  constructor(benih = 1) { this.b = benih; this.r = acak(benih * 7919 + 5); this.kel = { lantai: [], utama: [], depan: [] }; this.lampu = []; this.asap = []; this.orang = []; this.kosong = null; }
  rupa(g = 'utama') { this.b = (this.b * 16807 + 11) % 2147483647; const R = new Rupa(this.b); this.kel[g].push([R, null]); return R; }
  bentuk(f) { this.b = (this.b * 16807 + 11) % 2147483647; const R = new Rupa(this.b); f(R); return R; }
  /** Banyak salinan satu bentuk: [{x, y, z, s, ry, rx, rz, w: [r, g, b] pengali, b: benih}] */
  /** Catat titik warga: kerja = nama gerak di warga.js. */
  warga(x, z, kerja, o = {}) { this.orang.push({ x, z, y: o.y ?? (this.h ? this.h(x, z) : 0), kerja, ...o }); return this; }
  instans(R, L, g = 'utama') { if (this.kosong) L = L.filter((p) => !this.kosong(p.x, p.z)); if (!L.length) return this; const F = new Float32Array(L.length * 16); L.forEach((q, i) => { const s = q.s ?? 1, [a, b, c] = Array.isArray(s) ? s : [s, s, s], X = q.rx || 0, Y = q.ry || 0, Z = q.rz || 0, cx = cos(X), sx = sin(X), cy = cos(Y), sy = sin(Y), cz = cos(Z), sz = sin(Z), w = q.w || [1, 1, 1]; F.set([(cy * cz + sy * sx * sz) * a, (-cy * sz + sy * sx * cz) * b, sy * cx * c, q.x, cx * sz * a, cx * cz * b, -sx * c, q.y || 0, (-sy * cz + cy * sx * sz) * a, (sy * sz + cy * sx * cz) * b, cy * cx * c, q.z || 0, w[0], w[1], w[2], q.b ?? this.r()], i * 16); }); this.kel[g].push([R, F]); return this; }
  cahaya(x, y, z, jari, warna, kuat) { this.lampu.push({ x, y, z, jari, warna, kuat }); return this; }
  /** Tanah. h(x, z) tinggi; w(x, z, y, ny) warna; k(x, z, y, ny) nomor pola. */
  medan({ h = () => 0, w, k, X = 13, Z0 = 2, Z1 = 900, nu = 260, nv = 300, warna = '#808080', kasar = .92, pola = 'tanah', nyala = 0, potong }) { if (this.rata) { const q = this.rata, h0 = h; q.y = h0(q.x, q.z); h = (x, z) => { const d = Math.hypot(x - q.x, z - q.z), k = min(1, max(0, (d - q.r) / (q.r * .8))), s = k * k * (3 - 2 * k); return s >= 1 ? h0(x, z) : q.y + (h0(x, z) - q.y) * (.12 + .88 * s); }; } const R = this.rupa('lantai').cat(warna, { pola, kasar, nyala, ragam: 0 }), H = this.h = h; R.permukaan(nu, nv, (u, v) => { const Z = Z0 * pow(Z1 / Z0, v), x = campur(-X, X, u) * Z / DK, z = DK - Z; return [x, H(x, z), z]; }, { uvf: (u, v, p) => [p[0], p[2]], w: w && ((u, v, p, n, c) => w(p[0], p[2], p[1], n[1], c)), k: k && ((p, n) => k(p[0], p[2], p[1], n[1])), potong }); return R; }
  /** Lembar air di ketinggian y; warnanya mengikuti dalamnya dasar. */
  air({ y = 0, dangkal = '#58c4b8', dalam = '#0e5a78', X = 13, Z0 = 2, Z1 = 500, alir = .3, jurang = 1.6, w } = {}) { const a = hex(dangkal), b = hex(dalam), R = this.rupa('lantai').cat(dangkal, { pola: 'air', kasar: .05, logam: alir, ragam: 0 }), H = this.h; R.permukaan(150, 170, (u, v) => { const Z = Z0 * pow(Z1 / Z0, v); return [campur(-X, X, u) * Z / DK, y, DK - Z]; }, { w: (u, v, p) => (w ? w(p[0], p[2]) : aduk(a, b, jepit((y - (H ? H(p[0], p[2]) : -jurang)) / jurang))) }); return R; }
  /** Sebar titik acak di area tampak: rentang jarak Z dan rentang x di bidang pelat; syarat(x, z) menyaring. */
  sebar(n, { Z = [6, 40], X = [-9, 9], syarat, jarak = 0 }) { const L = [], r = this.r; for (let i = 0, c = 0; i < n && c < n * 12; c++) { const q = Z[0] * pow(Z[1] / Z[0], sqrt(r())), x = campur(X[0], X[1], r()) * q / DK, z = DK - q; if ((syarat && !syarat(x, z)) || (this.kosong && this.kosong(x, z))) continue; if (jarak && L.some((p) => hypot(p.x - x, p.z - z) < jarak * (p.j || 1))) continue; L.push({ x, z, y: this.h ? this.h(x, z) : 0 }); i++; } return L; }
}
/** Daerah laga: 1 di sekitar bidang tokoh, 0 di luar, untuk meratakan tanah. */
export const laga = (x, z, r0 = 8, r1 = 15) => 1 - halus(r0, r1, hypot(x * .85, (z + 1) * 1.15));
