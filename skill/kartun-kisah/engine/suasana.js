import { daun3d, kupu3d, burung3d, tiang3d, tempel } from './suasana3d.js';
// Suasana hidup: api, lampu, obor, daun gugur, kupu-kupu, dan burung. Semua ditentukan oleh waktu, jadi hasil render selalu sama.
const { sin, cos, PI, abs, max, min, floor, round } = Math, TAU = PI * 2, acak = (n) => { const x = sin(n * 127.1 + 311.7) * 43758.5453; return x - floor(x); };
/** Api berlapis di sepanjang sumbu +x dari titik asal: lidah merah, jingga, kuning, inti putih, plus bara terbang. c = warna, g = pendar. */
export function api(c, g, t, P, L, benih = 0) {
  const lapis = [['rgba(196,34,8,', 1, 1], ['rgba(255,104,16,', .82, .76], ['rgba(255,178,36,', .62, .54], ['rgba(255,240,170,', .38, .34]];
  for (const [k, [w, pj, lb]] of lapis.entries()) for (const ctx of [c, g]) {
    if (ctx === g && k === 0) continue;
    ctx.save(); const p = P * pj, l = L * lb, kib = (u, f) => (sin(t * 11 * f + u * 7 + benih + k) + .6 * sin(t * 19 * f - u * 13 + benih * 3)) * l * .22 * u;
    const gr = ctx.createLinearGradient(0, 0, p, 0); gr.addColorStop(0, w + '.95)'); gr.addColorStop(.6, w + '.8)'); gr.addColorStop(1, w + '0)'); ctx.fillStyle = gr; ctx.globalAlpha = ctx === g ? .55 : 1;
    ctx.beginPath(); const N = 14, tepi = (s) => Array.from({ length: N + 1 }, (_, i) => { const u = i / N, r = l * sin(PI * (.18 + .82 * u)) * (1 - u * .35) * (1 + .24 * sin(t * 23 + i * 2.3 + k * 2 + s + benih)); return [u * p * (1 + .12 * sin(t * 8 + benih + k)), kib(u, 1) + s * r * (i === N ? 0 : 1)]; });
    ctx.moveTo(-L * .25, 0); for (const q of tepi(1)) ctx.lineTo(...q); for (const q of tepi(-1).reverse()) ctx.lineTo(...q); ctx.closePath(); ctx.fill(); ctx.restore(); }
  for (let i = 0; i < 6; i++) { const u = (t * (.9 + acak(i + benih)) + acak(i * 7 + benih)) % 1; for (const ctx of [c, g]) { ctx.fillStyle = `rgba(255,${150 + floor(80 * acak(i))},60,${1 - u})`; ctx.beginPath(); ctx.arc(P * (.5 + u * 1.1), sin(u * 9 + i * 2) * L * .8, L * .07 * (1 - u * .6), 0, TAU); ctx.fill(); } }
}
/** Pendar lembut di sekitar sumber cahaya. */
export function pendar(g, x, y, r, warna, a = .5) { const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, warna); q.addColorStop(1, 'rgba(0,0,0,0)'); g.save(); g.globalAlpha = a; g.fillStyle = q; g.fillRect(x - r, y - r, r * 2, r * 2); g.restore(); }
const genang = (c, warna) => { c.save(); c.scale(1, .2); pendar(c, 0, 0, .95, warna, .55); c.restore(); };
/** Lampu jalan atau obor berdiri. s = {x, z, warna?, obor?}. Satuan meter. */
export function sumber(c, g, s, t, i) {
  const T = s.tinggi ?? (s.obor ? 1.45 : 1.75), w = s.warna || '#ffb840';
  c.save(); g.save(); genang(c, s.obor ? '#ffb04a' : w); tempel(c, tiang3d(T, w, s.obor ? 1 : 0));
  if (s.obor) { for (const q of [c, g]) { q.save(); q.translate(0, T + .1); q.rotate(PI / 2); } api(c, g, t, .46 * (1 + .12 * angin(t)), .13, i * 4.7); c.restore(); g.restore(); pendar(g, 0, T + .28, .75, '#ff8a20', .38 + .08 * sin(t * 13 + i)); }
  else { g.fillStyle = w; g.fillRect(-.08, T + .06, .16, .22); pendar(g, 0, T + .17, .6, w, .42 + .04 * sin(t * 6 + i)); pendar(c, 0, T + .17, .42, w, .3); }
  c.restore(); g.restore();
}
/** Hembusan angin bersama (0..1): dipakai daun, api, dan pepohonan. */
export const angin = (t) => max(0, sin(t * .85) * .7 + sin(t * 2.3) * .3) ** 2;
/** Daun yang jatuh berputar. Mengembalikan posisi dunia. */
export function daunGugur(t, n = 26) { return Array.from({ length: n }, (_, i) => { const lama = 7 + 4 * acak(i), u = ((t / lama) + acak(i * 3)) % 1, jatuh = min(1, u / .72), hembus = angin(t + i * .11), y = max(.03, 4.6 * (1 - jatuh) + (jatuh >= 1 ? .09 * hembus : 0)), x = -3.4 + 6.8 * acak(i * 5) + .45 * sin(jatuh * 9 + i) + .55 * hembus; return { x, y, z: -3.6 + 4.9 * acak(i * 9), f: jatuh < 1 ? floor(t * 14 + i * 5) % 24 : (i * 5 + floor(hembus * 3)) % 24, warna: ['#8fb03c', '#d8b02c', '#e0742a', '#5f9a34'][i % 4] }; }); }
export const gambarDaun = (c, d) => tempel(c, daun3d(d.warna, d.f));
/** Kupu-kupu terbang berpasangan mengitari titik menarik (tokoh atau bunga). pusat = [{x, z}]. */
export function kupuKupu(t, pusat = [], n = 4) { return Array.from({ length: n }, (_, i) => { const p = pusat.length ? pusat[i % pusat.length] : { x: (i % 2 ? 1 : -1) * 1.1, z: -.6 }, a = t * (.8 + .5 * acak(i)) * (i % 2 ? 1 : -1) + i * 2.1, r = .55 + .5 * acak(i * 11); return { x: p.x + r * cos(a) + .12 * sin(t * 3.1 + i), y: 1.15 + 1.15 * acak(i * 13) + .22 * sin(t * 2.3 + i), z: p.z + r * .7 * sin(a), f: round(abs(sin(t * 14 + i * 1.7)) * 9), warna: ['#ffc21a', '#2fb4ff', '#ff5c9a', '#f4f0ff', '#ff7a1a'][i % 5] }; }); }
export const gambarKupu = (c, k) => tempel(c, kupu3d(k.warna, k.f));
/** Kawanan burung melintas di langit (koordinat layar relatif 0..1). */
export function burungLewat(c, W, H, t) { const u = ((t + 3) % 9) / 6.5; if (u > 1) return; for (let i = 0; i < 7; i++) { const x = W * (-.15 + 1.35 * u - .055 * abs(i - 3) - .02 * (i > 3) - .012 * acak(i)), y = H * (.062 + .008 * abs(i - 3) + .007 * sin(t * 2 + i) - .012 * u), r = W * (.027 + .008 * acak(i * 3)), sp = burung3d(floor(t * 14 + i * 3) % 10); c.drawImage(sp.cv, x - r, y - r * .6, r * 2, r * 1.2); } }
