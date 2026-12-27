// Set 3D prosedural. Tiap fungsi mengisi THREE.Group dan mengembalikan pengaturan cahaya. 1 satuan ~ 1 meter; tokoh dewasa ~1,7.
import * as THREE from './lib/three.module.js';
import { RoundedBoxGeometry } from './lib/RoundedBoxGeometry.js';

export function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

function tex(w, h, draw, rx = 1, ry = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 4; return t;
}
function noise(g, w, h, R, n, cols, smin, smax, a = 0.25) { g.globalAlpha = a; for (let i = 0; i < n; i++) { g.fillStyle = cols[(R() * cols.length) | 0]; const s = smin + R() * (smax - smin); g.beginPath(); g.ellipse(R() * w, R() * h, s, s * (0.4 + R() * 0.6), R() * 3, 0, 7); g.fill(); } g.globalAlpha = 1; }
const woodTex = (base, dark, rx, ry, seed = 1) => tex(512, 512, (g, w, h) => {
  const R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { g.globalAlpha = 0.08 + R() * 0.22; g.strokeStyle = dark; g.lineWidth = 1 + R() * 5; const y = R() * h, d = R() * 26 - 13; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * 0.3, y + d, w * 0.6, y - d, w, y); g.stroke(); }
  for (let i = 0; i < 4; i++) { const x = R() * w, y = R() * h; g.globalAlpha = 0.45; g.strokeStyle = dark; for (let k = 3; k < 16; k += 4) { g.beginPath(); g.ellipse(x, y, k * 1.9, k * 0.7, 0, 0, 7); g.lineWidth = 2; g.stroke(); } }
  g.globalAlpha = 1;
}, rx, ry);
const M = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.85, ...o });
const T = (map, o = {}) => new THREE.MeshStandardMaterial({ map, roughness: 0.85, ...o });

function kit(G) {
  const put = (geo, mat, x, y, z, rx = 0, ry = 0, rz = 0, par = G) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.castShadow = m.receiveShadow = true; par.add(m); return m; };
  const box = (w, h, d, mat, x, y, z, o = {}) => put(new RoundedBoxGeometry(w, h, d, 2, Math.min(w, h, d) * 0.18), mat, x, y, z, o.rx, o.ry, o.rz, o.par);
  const cyl = (r1, r2, h, mat, x, y, z, o = {}) => put(new THREE.CylinderGeometry(r1, r2, h, o.seg || 20), mat, x, y, z, o.rx, o.ry, o.rz, o.par);
  const ball = (r, mat, x, y, z, par) => put(new THREE.SphereGeometry(r, 18, 14), mat, x, y, z, 0, 0, 0, par);
  const grp = (x, y, z, ry = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; G.add(g); return g; };
  const leaf = (len, wid, col, x, y, z, ry, droop, par) => {
    const g = new THREE.PlaneGeometry(wid, len, 6, 10), p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { const v = (p.getY(i) + len / 2) / len, u = p.getX(i) / wid; const ww = Math.sin(Math.PI * Math.min(1, v * 0.93 + 0.05)) ** 0.6; const cut = Math.abs(u) > 0.4 ? 0.86 + 0.14 * Math.sin(v * 46) : 1; p.setXYZ(i, u * wid * ww * cut, Math.sin(v * droop) / droop * len, (1 - Math.cos(v * droop)) / droop * len + Math.abs(u) * wid * 0.35); }
    g.computeVertexNormals(); const m = put(g, new THREE.MeshStandardMaterial({ color: col, side: THREE.DoubleSide, roughness: 0.6, emissive: col, emissiveIntensity: 0.16 }), x, y, z, 0, ry, 0, par); return m;
  };
  const pisang = (x, z, s = 1, seed = 1) => { const R = rng(seed), g = grp(x, 0, z); g.scale.setScalar(s); cyl(0.09, 0.15, 1.5, M('#8ea343'), 0, 0.75, 0, { par: g }); for (let i = 0; i < 8; i++) leaf(1.4 + R() * 0.5, 0.46, ['#7fbf3a', '#9bd04a', '#5fa336'][i % 3], 0, 1.42, 0, i * 0.8 + R() * 0.4, 1.3 + R() * 1.1, g); return g; };
  const palem = (x, z, h = 4, seed = 1) => { const R = rng(seed), g = grp(x, 0, z); cyl(0.09, 0.17, h, M('#8d6a45'), 0, h / 2, 0, { par: g }); for (let i = 0; i < 11; i++) leaf(1.9, 0.34, i % 2 ? '#4f9a3c' : '#6bb044', 0, h, 0, i * 0.58 + R() * 0.3, 1.9 + R() * 0.7, g); for (let i = 0; i < 4; i++) ball(0.12, M('#b58a3a'), Math.cos(i * 1.6) * 0.16, h - 0.12, Math.sin(i * 1.6) * 0.16, g); return g; };
  const semak = (x, z, s = 1, seed = 1) => { const R = rng(seed); for (let i = 0; i < 9; i++) ball((0.16 + R() * 0.2) * s, M(['#4e8f3a', '#6aa840', '#86bd4c'][i % 3]), x + (R() - 0.5) * 0.8 * s, 0.12 + R() * 0.3 * s, z + (R() - 0.5) * 0.4 * s); };
  const kursi = (mat, x, z, ry, s = 1) => { const g = grp(x, 0, z, ry); g.scale.setScalar(s); box(0.5, 0.06, 0.48, mat, 0, 0.48, 0, { par: g }); for (const a of [-1, 1]) { box(0.06, 0.48, 0.06, mat, a * 0.21, 0.24, 0.2, { par: g }); box(0.06, 1.05, 0.06, mat, a * 0.21, 0.52, -0.2, { par: g, rx: -0.05 }); } for (let i = 0; i < 3; i++) box(0.42, 0.08, 0.035, mat, 0, 0.68 + i * 0.14, -0.215 - i * 0.008, { par: g }); box(0.42, 0.04, 0.04, mat, 0, 0.2, 0.2, { par: g }); return g; };
  return { put, box, cyl, ball, grp, leaf, pisang, palem, semak, kursi };
}
function langit(scene, atas, bawah, awan = true) {
  const t = tex(1024, 1024, (g, w, h) => { const a = g.createLinearGradient(0, 0, 0, h); a.addColorStop(0, atas); a.addColorStop(0.7, bawah); a.addColorStop(1, bawah); g.fillStyle = a; g.fillRect(0, 0, w, h); if (awan) { const R = rng(5); for (let k = 0; k < 9; k++) { const x = R() * w, y = h * (0.2 + R() * 0.35); for (let i = 0; i < 12; i++) { const r = 18 + R() * 40; const q = g.createRadialGradient(x + (R() - 0.5) * 200, y + (R() - 0.5) * 30, 0, x, y, r * 3); q.addColorStop(0, 'rgba(255,255,255,.1)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h); } } } });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(60, 34), new THREE.MeshBasicMaterial({ map: t, fog: false })); m.position.set(0, 9, -22); scene.add(m);
}
function gunung(scene, x, z, r, h, col, salju) { const g = new THREE.ConeGeometry(r, h, 48, 12, true), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const v = Math.min(1, Math.max(0, (p.getY(i) + h / 2) / h)); const l = Math.hypot(p.getX(i), p.getZ(i)) || 1, n = 1 + 0.06 * Math.sin(Math.atan2(p.getZ(i), p.getX(i)) * 9); const q = r * (1 - Math.pow(v, 0.55)) * n + r * 0.07; p.setX(i, p.getX(i) / l * q); p.setZ(i, p.getZ(i) / l * q); } g.computeVertexNormals(); const m = new THREE.Mesh(g, M(col, { roughness: 1, fog: false, emissive: col, emissiveIntensity: 0.25 })); m.position.set(x, h / 2 - 0.2, z); scene.add(m); }
const kainPola = (a, b, jenis, seed) => tex(256, 256, (g, w, h) => {
  g.fillStyle = a; g.fillRect(0, 0, w, h); g.fillStyle = g.strokeStyle = b; g.lineWidth = 9;
  if (jenis === 0) for (let i = -256; i < 512; i += 40) { g.beginPath(); g.moveTo(i, 0); for (let y = 0; y <= h; y += 16) g.lineTo(i + y * 0.6 + Math.sin(y / 16) * 9, y); g.stroke(); }
  else if (jenis === 1) for (let y = 16; y < h; y += 42) for (let x = ((y / 42) % 2) * 20; x < w; x += 42) { g.save(); g.translate(x, y); g.rotate(0.785); g.lineWidth = 5; g.strokeRect(-11, -11, 22, 22); g.fillRect(-4, -4, 8, 8); g.restore(); }
  else if (jenis === 2) { const R = rng(seed); for (let i = 0; i < 15; i++) { const x = R() * w, y = R() * h; for (let k = 0; k < 6; k++) { g.beginPath(); g.ellipse(x + Math.cos(k * 1.05) * 13, y + Math.sin(k * 1.05) * 13, 9, 6, k * 1.05, 0, 7); g.fill(); } } }
  else for (let y = 0; y < h; y += 34) g.fillRect(0, y, w, 14);
  g.fillRect(0, h - 22, w, 22); g.fillRect(0, 0, w, 10);
});

export const SETS = {
  // ---- Pasar kampung terbuka: tenda belang, buah, rempah, kain gantung, gunung ----
  pasar(G) {
    const k = kit(G), R = rng(7); langit(G, '#2f9ad8', '#a9e0ee'); gunung(G, 3.4, -18, 8, 6.4, '#6c9db0'); gunung(G, -6, -19, 7, 4.2, '#84b0b8');
    const tanah = tex(1024, 1024, (g, w, h) => { const r = rng(3); g.fillStyle = '#cf9a5c'; g.fillRect(0, 0, w, h); let y = 0, b = 0; while (y < h) { const hh = 64; let x = -((b++ % 2) * 56) - 10; while (x < w) { const ww = 104 + r() * 10; g.fillStyle = ['#e0ae6e', '#d79f5f', '#e7b97c', '#cd9455'][(r() * 4) | 0]; g.beginPath(); g.roundRect(x + 4, y + 4, ww - 8, hh - 8, 12); g.fill(); x += ww; } y += hh; } noise(g, w, h, r, 500, ['#8d5c30', '#f6d6a0'], 1, 7, 0.22); }, 5, 5);
    k.put(new THREE.PlaneGeometry(16, 24), T(tanah, { roughness: 0.6 }), 0, 0, -4, -Math.PI / 2);
    const kayu = T(woodTex('#b97a40', '#6a3c18', 1, 1)), kayu2 = T(woodTex('#8e5a30', '#4d2b12', 1, 1, 4));
    const rumah = (x, z, w, h, col, ry) => { const g = k.grp(x, 0, z, ry); k.box(w, h, 2.4, M(col), 0, h / 2, 0, { par: g }); const at = T(atap(3, 2)); for (const s of [-1, 1]) k.box(w + 0.6, 0.1, 1.9, at, 0, h + 0.5, s * 0.72, { par: g, rx: s * 0.62 }); k.box(0.8, 1.6, 0.1, kayu2, -w * 0.22, 0.8, 1.22, { par: g }); k.box(0.86, 0.8, 0.1, M('#3f7f78'), w * 0.24, 1.35, 1.22, { par: g }); };
    rumah(-3.6, -9.5, 3.2, 2.5, '#f0dfba', 0.35); rumah(3.9, -10, 3.4, 2.6, '#e9c9a0', -0.3); rumah(0.1, -13.5, 3.4, 2.4, '#f3e6cb', 0);
    k.palem(-2.2, -11.5, 5, 2); k.palem(2.5, -12.5, 5.6, 5); k.palem(-5, -7.4, 4.8, 8); k.semak(-1.6, -12, 1.4, 3); k.semak(1.7, -11.7, 1.5, 4); k.pisang(5, -7.5, 1.3, 6);
    const warna = [['#d8432f', '#fff3dc'], ['#1f8f86', '#fff3dc'], ['#eaa22b', '#fff3dc'], ['#c23b6c', '#fff3dc'], ['#2d5fa3', '#fff3dc'], ['#d8432f', '#fff3dc']];
    let n = 0; for (const s of [-1, 1]) for (let i = 0; i < 3; i++, n++) {
      const g = k.grp(s * 2.35, 0, -0.9 - i * 2.35, s > 0 ? -0.08 : 0.08), W = 1.9;
      k.box(1.15, 0.09, W, kayu, 0, 0.86, 0, { par: g }); for (const a of [-1, 1]) for (const b of [-1, 1]) k.box(0.08, 0.86, 0.08, kayu2, a * 0.48, 0.43, b * 0.85, { par: g });
      k.box(0.05, 0.42, W - 0.1, kayu, -s * 0.55, 0.62, 0, { par: g });
      for (const b of [-1, 1]) { k.cyl(0.035, 0.035, 2.5, kayu2, -s * 0.6, 1.25, b * 0.92, { par: g }); k.cyl(0.035, 0.035, 2.95, kayu2, s * 0.6, 1.47, b * 0.92, { par: g }); }
      const [a, b] = warna[n], str = tex(256, 64, (c, w, h) => { for (let q = 0; q < 8; q++) { c.fillStyle = q % 2 ? b : a; c.fillRect(q * 32, 0, 32, h); } });
      const geo = new THREE.PlaneGeometry(W + 0.35, 1.75, 16, 8), p = geo.attributes.position; for (let q = 0; q < p.count; q++) p.setZ(q, -0.09 * Math.cos(p.getY(q) * 1.7) + 0.02 * Math.sin(p.getX(q) * 12)); geo.computeVertexNormals();
      const t = new THREE.Mesh(geo, T(str, { side: THREE.DoubleSide, emissive: '#ffffff', emissiveMap: str, emissiveIntensity: 0.18 })); t.castShadow = true; const hold = new THREE.Group(); hold.rotation.y = -s * Math.PI / 2; hold.position.set(-s * 0.1, 2.68, 0); t.rotation.x = -Math.PI / 2 + 0.34; hold.add(t); g.add(hold);
      const sk = tex(256, 64, (c, w, h) => { c.clearRect(0, 0, w, h); for (let q = 0; q < 8; q++) { c.fillStyle = q % 2 ? b : a; c.fillRect(q * 32, 0, 32, 34); c.beginPath(); c.arc(q * 32 + 16, 34, 16, 0, 7); c.fill(); } });
      const v = new THREE.Mesh(new THREE.PlaneGeometry(W + 0.35, 0.34), T(sk, { alphaTest: 0.5, side: THREE.DoubleSide })); v.position.set(-s * 0.93, 2.24, 0); v.rotation.y = -s * Math.PI / 2; v.castShadow = true; g.add(v);
      for (let q = 0; q < 3; q++) { // isi lapak
        const z = -0.6 + q * 0.6, jenis = (n + q) % 4;
        if (jenis === 3) for (let l = 0; l < 5; l++) k.box(0.5, 0.075, 0.44, T(kainPola(['#c23b6c', '#1f8f86', '#eaa22b', '#2d5fa3', '#a5304a'][l], '#ffe9b8', l % 4, l)), 0, 0.95 + l * 0.078, z, { par: g, ry: (R() - 0.5) * 0.2 });
        else { k.cyl(0.29, 0.21, 0.17, M('#c99a55'), 0, 0.99, z, { par: g }); const col = [['#e4572e', '#f08a24'], ['#7db53c', '#a5cf4e'], ['#f2c230', '#f7d95a']][jenis]; for (let b2 = 0; b2 < 17; b2++) { const an = b2 * 2.4, rr = 0.05 * Math.sqrt(b2); k.ball(0.075, M(col[b2 % 2], { roughness: 0.45 }), Math.cos(an) * rr, 1.1 + (0.2 - rr) * 0.6, z + Math.sin(an) * rr, g); } }
      }
      const c0 = -s * 0.98; for (let q = 0; q < 2; q++) { const z = -0.45 + q * 0.95; k.cyl(0.21, 0.24, 0.4, M('#d9c190', { roughness: 1 }), c0, 0.2, z, { par: g }); const cc = ['#c4461d', '#e2a11e', '#7a4a22', '#8fae3c'][(n + q * 2) % 4]; k.put(new THREE.ConeGeometry(0.2, 0.2, 20), M(cc, { roughness: 1 }), c0, 0.49, z, 0, 0, 0, g); k.put(new THREE.TorusGeometry(0.205, 0.035, 8, 22), M('#e8d3a6'), c0, 0.4, z, Math.PI / 2, 0, 0, g); }
    }
    // kain & lampion gantung melintang
    const kc = [['#c23b6c', '#ffd98a'], ['#e88d1f', '#7a2b1c'], ['#1f8f86', '#ffe9b8'], ['#7b2d3f', '#f2c25a'], ['#2d5fa3', '#ffe9b8'], ['#eab42b', '#9b3a1e']];
    for (let r = 0; r < 4; r++) { const z = -1.4 - r * 1.75, y = 3.35 + (r % 2) * 0.12; k.cyl(0.018, 0.018, 4.4, kayu2, 0, y, z, { rz: Math.PI / 2 }); for (let i = 0; i < 5; i++) { const w = 0.56, h = 0.62 + ((i * 7 + r * 3) % 3) * 0.13, [a, b] = kc[(i * 5 + r * 2) % 6]; const geo = new THREE.PlaneGeometry(w, h, 8, 4), p = geo.attributes.position; for (let q = 0; q < p.count; q++) p.setZ(q, 0.035 * Math.sin(p.getX(q) * 17 + i)); geo.computeVertexNormals(); const m = k.put(geo, T(kainPola(a, b, (i + r) % 4, i + r), { side: THREE.DoubleSide }), -1.5 + i * 0.75, y - h / 2, z); m.userData.goyang = i + r * 2; } }
    for (const [x, z] of [[-0.95, 1.0], [1.05, 0.6]]) { const g = k.grp(x, 0, z, x); const c = M(x < 0 ? '#1f8f86' : '#d8432f', { roughness: 0.4 }); g.visible = false; k.box(0.34, 0.04, 0.34, c, 0, 0.4, 0, { par: g }); }
    return { arah: [-3.4, 6.5, 4.2], cahaya: '#ffdca0', kuat: 4.0, atasBawah: ['#d5ecf5', '#d79a5c', 1.7], tint: '#ffffff', kabut: ['#cfeaf0', 12, 60] };
  },

  // ---- Pendopo joglo di halaman: soko guru berukir, tegel kunci, gebyok, lampu gantung ----
  pendopo(G) {
    const k = kit(G); langit(G, '#2f9ed6', '#b5e4ea'); gunung(G, -4, -19, 9, 6, '#7ba7a6');
    const rumput = tex(512, 512, (g, w, h) => { const R = rng(9); g.fillStyle = '#86b14a'; g.fillRect(0, 0, w, h); noise(g, w, h, R, 1300, ['#5d8f35', '#a9cc5f', '#74a23f'], 2, 12, 0.35); }, 6, 6);
    k.put(new THREE.PlaneGeometry(40, 30), T(rumput), 0, -0.18, -8, -Math.PI / 2);
    const tegel = tex(512, 512, (g, w, h) => { const s = 256; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { g.save(); g.translate(i * s + s / 2, j * s + s / 2); g.fillStyle = '#f2dfb6'; g.fillRect(-s / 2, -s / 2, s, s); g.fillStyle = '#b8482e'; for (let q = 0; q < 4; q++) { g.rotate(Math.PI / 2); g.beginPath(); g.moveTo(0, -22); g.quadraticCurveTo(46, -64, 0, -108); g.quadraticCurveTo(-46, -64, 0, -22); g.fill(); g.fillStyle = q % 2 ? '#b8482e' : '#33706c'; g.beginPath(); g.moveTo(-s / 2, -s / 2); g.lineTo(-s / 2 + 74, -s / 2); g.quadraticCurveTo(-s / 2 + 66, -s / 2 + 66, -s / 2, -s / 2 + 74); g.fill(); } g.fillStyle = '#e3a63a'; g.beginPath(); g.arc(0, 0, 19, 0, 7); g.fill(); g.strokeStyle = 'rgba(110,70,40,.75)'; g.lineWidth = 5; g.strokeRect(-s / 2, -s / 2, s, s); g.restore(); } noise(g, w, h, rng(2), 160, ['#7a4a28', '#fff'], 2, 9, 0.07); }, 5, 5);
    k.put(new THREE.PlaneGeometry(6.4, 9), T(tegel, { roughness: 0.38 }), 0, 0, -0.6, -Math.PI / 2); k.box(6.7, 0.18, 9.2, M('#c9a778'), 0, -0.1, -0.6);
    const jati = T(woodTex('#9a5a2c', '#4a240c', 1, 2)), tua = T(woodTex('#74401d', '#371a08', 1, 2, 6)), emas = M('#dda63a', { roughness: 0.4, metalness: 0.25 });
    for (const x of [-1.95, 1.95]) for (const z of [-2.6, 0.9]) { k.box(0.44, 0.3, 0.44, M('#8b8078'), x, 0.15, z); k.box(0.36, 0.07, 0.36, emas, x, 0.33, z); k.box(0.25, 3.1, 0.25, jati, x, 1.88, z); for (const y of [0.75, 2.55]) { k.box(0.29, 0.06, 0.29, emas, x, y, z); k.box(0.28, 0.3, 0.28, M('#a8332a'), x, y + 0.18, z); k.box(0.29, 0.06, 0.29, emas, x, y + 0.36, z); } for (const s of [-1, 1]) k.box(0.09, 0.62, 0.09, jati, x + s * 0.22, 3.1, z, { rz: -s * 0.75 }); }
    for (const z of [-2.6, 0.9]) { k.box(4.6, 0.26, 0.2, tua, 0, 3.42, z); k.box(4.6, 0.05, 0.22, emas, 0, 3.27, z); } for (const x of [-1.95, 1.95]) k.box(0.2, 0.26, 3.9, tua, x, 3.42, -0.85);
    // langit-langit tumpang sari + atap serambi
    for (let i = 0; i < 4; i++) { const s = 1.7 - i * 0.38, y = 3.62 + i * 0.16; for (const a of [-1, 1]) { k.box(s * 2.2, 0.15, 0.14, i % 2 ? tua : jati, 0, y, -0.85 + a * s * 0.96); k.box(0.14, 0.15, s * 1.92, i % 2 ? tua : jati, a * s * 1.1, y, -0.85); } } k.box(4.4, 0.06, 4, tua, 0, 4.3, -0.85);
    const at = T(atap(5, 2.4), { side: THREE.DoubleSide }), papan = T(woodTex('#b0713a', '#5c3012', 3, 3, 3));
    k.box(9, 0.07, 2.8, papan, 0, 3.02, -4.15, { rx: 0.35 }); for (let i = -7; i <= 7; i++) k.box(0.07, 0.09, 2.8, tua, i * 0.6, 2.95, -4.1, { rx: 0.35 }); k.box(9, 0.14, 0.09, tua, 0, 2.52, -5.42); k.box(9.2, 0.06, 3, at, 0, 3.14, -4.15, { rx: 0.35 });
    for (const s of [-1, 1]) { k.box(2.6, 0.07, 9, papan, s * 3.2, 3.05, -0.8, { rz: -s * 0.33 }); for (let i = 0; i < 12; i++) k.box(2.6, 0.08, 0.07, tua, s * 3.18, 2.97, -4.6 + i * 0.72, { rz: -s * 0.33 }); }
    // gebyok (dinding ukir) rendah di belakang + taman
    const ukir = tex(512, 512, (g, w, h) => { g.drawImage(woodTex('#8a4d22', '#3f1f0a', 1, 1, 8).image, 0, 0, w, h); g.strokeStyle = '#e0a640'; g.lineWidth = 9; g.strokeRect(26, 26, w - 52, h - 52); g.lineWidth = 7; for (const s of [1, -1]) { g.save(); g.translate(w / 2, h / 2); g.scale(s, 1); for (const t of [1, -1]) { g.save(); g.scale(1, t); g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(40, -110, 170, -150, 170, -70); g.bezierCurveTo(170, -20, 110, -30, 118, -72); g.moveTo(20, -60); g.bezierCurveTo(30, -150, 60, -190, 120, -190); g.stroke(); g.restore(); } g.restore(); } g.fillStyle = '#e0a640'; g.beginPath(); g.arc(w / 2, h / 2, 26, 0, 7); g.fill(); });
    for (const s of [-1, 1]) for (let i = 0; i < 2; i++) { k.box(1.0, 0.92, 0.1, T(ukir), s * (1.35 + i * 1.12), 0.56, -4.85); k.box(1.08, 0.09, 0.17, tua, s * (1.35 + i * 1.12), 1.06, -4.85); k.box(0.12, 1.2, 0.16, tua, s * (0.8 + i * 1.12), 0.6, -4.85); }
    const bata = tex(512, 256, (g, w, h) => { const R = rng(4); g.fillStyle = '#d9a583'; g.fillRect(0, 0, w, h); for (let y = 0, r = 0; y < h; y += 32, r++) for (let x = -(r % 2) * 40; x < w; x += 80) { g.fillStyle = ['#c4603c', '#b5522f', '#d0714a', '#bd5a38'][(R() * 4) | 0]; g.beginPath(); g.roundRect(x + 3, y + 3, 74, 26, 5); g.fill(); } }, 7, 1.6);
    k.box(18, 1.7, 0.3, T(bata), 0, 0.65, -9); k.box(18, 0.12, 0.42, M('#a8482c'), 0, 1.55, -9);
    [[-3.6, -7.6, 1.25, 1], [-1.3, -8, 1.1, 2], [1.9, -7.8, 1.3, 3], [4, -7, 1.35, 4], [-5.2, -6, 1.3, 7]].forEach((a) => k.pisang(...a)); k.palem(-2.6, -11.5, 5.2, 3); k.palem(3.2, -12, 5.8, 4); for (let i = 0; i < 7; i++) k.semak(-4.5 + i * 1.5, -8.3, 1.1, i + 20);
    // lampu gantung, meja, kursi, gong
    const kaca = new THREE.MeshStandardMaterial({ color: '#ffe3a0', emissive: '#ffb84a', emissiveIntensity: 1.5 }); k.cyl(0.012, 0.012, 1.1, tua, 0, 3.6, -1.3); k.cyl(0.03, 0.2, 0.14, emas, 0, 3.03, -1.3); k.cyl(0.17, 0.12, 0.28, kaca, 0, 2.83, -1.3, { seg: 8 }); k.cyl(0.12, 0.05, 0.08, emas, 0, 2.65, -1.3);
    k.kursi(jati, -1.45, -3.5, 0.5, 1.1); k.kursi(jati, 1.45, -3.6, -0.5, 1.1); k.cyl(0.42, 0.42, 0.06, jati, 1.55, 0.72, -2.2); k.cyl(0.05, 0.09, 0.7, tua, 1.55, 0.36, -2.2); k.cyl(0.25, 0.25, 0.04, tua, 1.55, 0.03, -2.2); k.ball(0.12, M('#f2efe6', { roughness: 0.25 }), 1.48, 0.86, -2.2); k.cyl(0.05, 0.04, 0.09, M('#f2efe6'), 1.75, 0.8, -2.08);
    const gong = k.grp(-2.05, 0, -3.4, 0.5); for (const s of [-1, 1]) k.box(0.1, 1.45, 0.1, tua, s * 0.55, 0.72, 0, { par: gong }); k.box(1.35, 0.13, 0.13, tua, 0, 1.47, 0, { par: gong }); k.cyl(0.42, 0.42, 0.1, M('#c98f2f', { metalness: 0.5, roughness: 0.35 }), 0, 0.88, 0, { par: gong, rx: Math.PI / 2, seg: 32 }); k.ball(0.11, M('#e5b04a', { metalness: 0.5, roughness: 0.3 }), 0, 0.88, 0.06, gong);
    return { arah: [4.4, 4.0, 3.6], cahaya: '#ffd08a', kuat: 4.3, atasBawah: ['#e4f1f2', '#d8955a', 1.9], tint: '#fffdf8', kabut: ['#d3ecec', 13, 70] };
  },

  // ---- Ruang arsip: rak buku, meja penuh naskah, peta, jendela dengan berkas cahaya ----
  arsip(G) {
    const k = kit(G), R = rng(21);
    const lantai = tex(512, 512, (g, w, h) => { const r = rng(12); for (let x = 0; x < w; x += 64) { g.fillStyle = ['#9c5f33', '#a96a3a', '#8f552c', '#b07342'][(x / 64) % 4]; g.fillRect(x, 0, 64, h); g.globalAlpha = 0.18; g.strokeStyle = '#4a240e'; for (let i = 0; i < 9; i++) { const q = x + r() * 64; g.lineWidth = 1 + r() * 3; g.beginPath(); g.moveTo(q, 0); g.lineTo(q + r() * 8 - 4, h); g.stroke(); } g.globalAlpha = 1; g.fillStyle = '#5b3016'; g.fillRect(x, 0, 4, h); g.fillRect(x, (r() * h) | 0, 64, 4); } }, 3, 3);
    k.put(new THREE.PlaneGeometry(9, 12), T(lantai, { roughness: 0.45 }), 0, 0, -1.5, -Math.PI / 2);
    const cat = M('#2f6d69'), lis = M('#ecd9ae'), tua = T(woodTex('#7c4520', '#381a08', 1, 1, 2)), jati = T(woodTex('#a5642f', '#54290e', 1, 1, 5));
    const wall = tex(512, 512, (g, w, h) => { g.fillStyle = '#357a74'; g.fillRect(0, 0, w, h); g.fillStyle = '#2d6b66'; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.save(); g.translate(i * 128 + 64, j * 128 + 64 + (i % 2) * 64); for (let q = 0; q < 4; q++) { g.rotate(1.571); g.beginPath(); g.ellipse(0, -21, 9, 18, 0, 0, 7); g.fill(); } g.restore(); } }, 5, 3);
    k.box(9, 5.2, 0.2, T(wall), 0, 2.6, -5.2); k.box(0.2, 5.2, 12, T(wall), 3.55, 2.6, -1);
    for (const [z, h] of [[-3.6, 5.2], [0.3, 5.2]]) k.box(0.2, h, 1.7, T(wall), -3.55, h / 2, z - (z < 0 ? 0.9 : -0.9)); k.box(0.2, 1, 6, T(wall), -3.55, 0.5, -1.6); k.box(0.2, 1.4, 6, T(wall), -3.55, 4.6, -1.6);
    k.box(9, 1.0, 0.12, jati, 0, 0.5, -5.06); k.box(9, 0.09, 0.2, lis, 0, 1.03, -5.04); k.box(0.12, 1.0, 12, jati, 3.42, 0.5, -1); k.box(0.2, 0.09, 12, lis, 3.4, 1.03, -1); k.box(9, 0.2, 0.26, lis, 0, 4.4, -5.0); k.box(9, 0.12, 12, M('#e9d6ac'), 0, 4.6, -1.4);
    for (let i = 0; i < 6; i++) k.box(7.2, 0.22, 0.2, tua, 0, 4.45, -4.4 + i * 1.2);
    // jendela besar kiri
    langitSisi(G); for (const z of [-2.95, -1.6, -0.25]) k.box(0.18, 3, 0.12, lis, -3.5, 2.45, z); for (const y of [1.02, 1.95, 2.9, 3.86]) k.box(0.18, 0.09, 2.8, lis, -3.5, y, -1.6); for (const z of [-2.28, -0.92]) k.box(0.1, 3, 0.05, lis, -3.5, 2.45, z);
    for (const s of [-1, 1]) { const geo = new THREE.PlaneGeometry(0.9, 3.5, 30, 2), p = geo.attributes.position; for (let q = 0; q < p.count; q++) p.setZ(q, 0.07 * Math.sin(p.getX(q) * 34)); geo.computeVertexNormals(); k.put(geo, M('#b5402f', { side: THREE.DoubleSide, emissive: '#7a1d12', emissiveIntensity: 0.25 }), -3.33, 2.25, -1.6 + s * 1.72, 0, Math.PI / 2, 0); }
    // rak buku
    const wb = ['#a8382c', '#2f5d8a', '#d9a23a', '#3f7f58', '#7b3f6a', '#c9702e', '#e8d7ae', '#29435c'];
    const rak = (x, z, ry, w) => { const g = k.grp(x, 0, z, ry); k.box(w, 3.5, 0.08, tua, 0, 1.75, -0.2, { par: g }); for (const s of [-1, 1]) k.box(0.09, 3.5, 0.46, jati, s * w / 2, 1.75, 0, { par: g }); k.box(w + 0.2, 0.13, 0.54, jati, 0, 3.54, 0, { par: g }); for (let r = 0; r < 6; r++) { const y = 0.12 + r * 0.57; k.box(w, 0.06, 0.44, jati, 0, y, 0, { par: g }); let q = -w / 2 + 0.09; while (q < w / 2 - 0.12) { const kind = R(); if (kind < 0.1) { k.cyl(0.05, 0.05, 0.36, M('#f0dfb0'), q + 0.12, y + 0.09, 0.02, { par: g, rx: Math.PI / 2 }); k.cyl(0.05, 0.05, 0.36, M('#e2cc94'), q + 0.06, y + 0.17, 0.04, { par: g, rx: Math.PI / 2 }); q += 0.25; continue; } const tw = 0.05 + R() * 0.06, h = 0.29 + R() * 0.17; k.box(tw, h, 0.3, M(wb[(R() * 8) | 0]), q + tw / 2, y + 0.03 + h / 2, 0.03, { par: g, rz: R() < 0.08 ? -0.14 : 0 }); q += tw + 0.006; } } };
    rak(-1.75, -4.75, 0, 1.75); rak(2.35, -4.75, 0, 1.6); rak(3.1, -2.1, -Math.PI / 2, 2.2);
    // peta khayalan
    const peta = tex(768, 640, (g, w, h) => { g.fillStyle = '#ecd49b'; g.fillRect(0, 0, w, h); noise(g, w, h, rng(6), 200, ['#c99f56', '#fff1c8'], 6, 40, 0.1); g.strokeStyle = '#8b5a2b'; g.lineWidth = 9; g.strokeRect(20, 20, w - 40, h - 40); g.fillStyle = '#93b27a'; const r = rng(31); for (const [x, y, s] of [[170, 220, 74], [310, 330, 92], [470, 250, 80], [560, 400, 66], [240, 470, 50], [610, 190, 44]]) { g.beginPath(); for (let i = 0; i < 26; i++) { const a = i / 26 * 6.283, q = s * (0.72 + r() * 0.5); g.lineTo(x + Math.cos(a) * q * 1.25, y + Math.sin(a) * q * 0.72); } g.closePath(); g.fill(); g.lineWidth = 5; g.stroke(); } g.setLineDash([16, 13]); g.strokeStyle = '#c0392b'; g.lineWidth = 7; g.beginPath(); g.moveTo(160, 225); g.bezierCurveTo(260, 130, 380, 420, 555, 392); g.stroke(); g.setLineDash([]); g.lineWidth = 10; g.beginPath(); g.moveTo(540, 378); g.lineTo(572, 408); g.moveTo(572, 378); g.lineTo(540, 408); g.stroke(); g.strokeStyle = '#8b5a2b'; g.lineWidth = 5; g.beginPath(); g.arc(115, 530, 38, 0, 7); g.moveTo(115, 480); g.lineTo(115, 580); g.moveTo(65, 530); g.lineTo(165, 530); g.stroke(); });
    k.box(1.62, 1.36, 0.07, tua, 0.3, 2.42, -5.05); k.box(1.48, 1.22, 0.05, T(peta), 0.3, 2.42, -5.0);
    // karpet
    const karpet = tex(512, 768, (g, w, h) => { g.fillStyle = '#9c2f2a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e4b04c'; g.lineWidth = 14; g.strokeRect(26, 26, w - 52, h - 52); g.lineWidth = 5; g.strokeRect(58, 58, w - 116, h - 116); for (let y = 130; y < h - 80; y += 84) for (let x = 124; x < w - 80; x += 88) { g.fillStyle = (x + y) % 3 ? '#e4b04c' : '#2f6d69'; for (let q = 0; q < 5; q++) { g.beginPath(); g.ellipse(x + Math.cos(q * 1.257) * 15, y + Math.sin(q * 1.257) * 15, 12, 7, q * 1.257, 0, 7); g.fill(); } g.fillStyle = '#fbe6b8'; g.beginPath(); g.arc(x, y, 6, 0, 7); g.fill(); } });
    k.put(new THREE.PlaneGeometry(3.6, 5), T(karpet, { roughness: 1 }), 0, 0.012, -0.2, -Math.PI / 2);
    // meja kerja di belakang tokoh + barang
    const m = k.grp(0.15, 0, -3.0); k.box(2.5, 0.1, 0.95, jati, 0, 0.92, 0, { par: m }); for (const s of [-1, 1]) { k.box(0.66, 0.86, 0.8, jati, s * 0.86, 0.45, 0, { par: m }); for (let i = 0; i < 3; i++) { k.box(0.54, 0.22, 0.05, tua, s * 0.86, 0.2 + i * 0.26, 0.41, { par: m }); k.ball(0.025, M('#e5b04a', { metalness: 0.4 }), s * 0.86, 0.2 + i * 0.26, 0.45, m); } }
    for (let i = 0; i < 6; i++) k.box(0.36, 0.055, 0.27, M(wb[i]), -0.95, 1.0 + i * 0.056, 0, { par: m, ry: (R() - 0.5) * 0.5 }); for (let i = 0; i < 7; i++) k.box(0.3, 0.008, 0.4, M('#f7ebcd'), 0.05 + (R() - 0.5) * 0.4, 0.98 + i * 0.008, 0.08, { par: m, ry: (R() - 0.5) * 0.9 });
    k.cyl(0.13, 0.15, 0.04, M('#c98f2f', { metalness: 0.4 }), 0.88, 0.99, -0.1, { par: m }); k.cyl(0.02, 0.02, 0.4, M('#c98f2f', { metalness: 0.4 }), 0.88, 1.2, -0.1, { par: m }); k.cyl(0.1, 0.22, 0.2, new THREE.MeshStandardMaterial({ color: '#3f8f6a', emissive: '#2f9a6a', emissiveIntensity: 0.6 }), 0.88, 1.45, -0.1, { par: m });
    const gl = k.grp(-0.45, 0.97, -3.05); k.cyl(0.09, 0.11, 0.04, tua, 0, 0.02, 0, { par: gl }); k.cyl(0.015, 0.015, 0.12, tua, 0, 0.09, 0, { par: gl }); k.put(new THREE.SphereGeometry(0.17, 24, 18), T(peta), 0, 0.31, 0, 0, 0.6, 0.3, gl); k.put(new THREE.TorusGeometry(0.195, 0.012, 8, 30), M('#e5b04a', { metalness: 0.4 }), 0, 0.31, 0, 0, 0.4, 0.3, gl);
    k.kursi(jati, 1.75, -1.6, -0.9, 1.1); for (let i = 0; i < 4; i++) k.box(0.42, 0.08, 0.32, M(wb[(i * 3) % 8]), -2.1, 0.05 + i * 0.082, -2.0, { ry: i * 0.3 }); for (let i = 0; i < 3; i++) k.box(0.4, 0.08, 0.3, M(wb[(i * 5 + 1) % 8]), 2.35, 0.05 + i * 0.082, 0.1, { ry: i * 0.4 });
    // berkas cahaya jendela
    const gr = tex(64, 256, (g, w, h) => { const a = g.createLinearGradient(0, 0, 0, h); a.addColorStop(0, 'rgba(255,226,160,.5)'); a.addColorStop(1, 'rgba(255,226,160,0)'); g.fillStyle = a; g.fillRect(0, 0, w, h); });
    for (let i = 0; i < 3; i++) { const b = new THREE.Mesh(new THREE.PlaneGeometry(0.75, 5), new THREE.MeshBasicMaterial({ map: gr, transparent: true, opacity: 0.3, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); b.position.set(-1.9, 1.9, -2.6 + i * 0.95); b.rotation.set(0, 0, 0.92); b.userData.noShadow = true; G.add(b); }
    return { arah: [-6.4, 4.7, 0.6], cahaya: '#ffd592', kuat: 6.0, atasBawah: ['#ffeed0', '#bb7a4a', 2.5], tint: '#fffaf0', kabut: ['#5d4a36', 14, 60] };
  },

  // ---- Latar polos untuk ekspor / kartu judul ----
  polos(G) { const k = kit(G); k.put(new THREE.PlaneGeometry(40, 40), M('#e9b765'), 0, 0, -8, -Math.PI / 2); const m = new THREE.Mesh(new THREE.PlaneGeometry(60, 34), new THREE.MeshBasicMaterial({ color: '#f0c67c' })); m.position.set(0, 9, -14); G.add(m); return { arah: [-3, 6, 4], cahaya: '#fff0d0', kuat: 2.6, atasBawah: ['#fff', '#d9a050', 1.5], tint: '#ffffff', kabut: ['#f0c67c', 10, 24] }; },
};
function atap(rx, ry) { return tex(512, 512, (g, w, h) => { const R = rng(8); g.fillStyle = '#7d2f18'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const c = ['#c2502c', '#b14425', '#cf6038', '#a83d20'][(R() * 4) | 0]; const q = g.createLinearGradient(x, 0, x + 64, 0); q.addColorStop(0, '#7d2f18'); q.addColorStop(0.35, c); q.addColorStop(1, '#8d381d'); g.fillStyle = q; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 64, y); g.lineTo(x + 64, y + 48); g.quadraticCurveTo(x + 32, y + 70, x, y + 48); g.fill(); } }, rx, ry); }
function langitSisi(G) { const t = tex(512, 512, (g, w, h) => { const a = g.createLinearGradient(0, 0, 0, h); a.addColorStop(0, '#bfe6ef'); a.addColorStop(0.6, '#fdf3cd'); a.addColorStop(1, '#a9c96a'); g.fillStyle = a; g.fillRect(0, 0, w, h); noise(g, w, h * 1.0, rng(4), 60, ['#8dbb55', '#a9cf6c'], 14, 50, 0.0); g.fillStyle = '#86b356'; for (let i = 0; i < 14; i++) { g.beginPath(); g.arc(i * 40, h * 0.8 + Math.sin(i * 2) * 20, 48, 0, 7); g.fill(); } }); const m = new THREE.Mesh(new THREE.PlaneGeometry(10, 7), new THREE.MeshBasicMaterial({ map: t, color: '#ffffff' })); m.position.set(-6.5, 2.6, -1.6); m.rotation.y = Math.PI / 2; m.userData.noShadow = true; G.add(m); }
