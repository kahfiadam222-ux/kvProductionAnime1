/** Bobot di tanah: bayangan kontak di bawah tiap sepatu (selalu ada, juga di tempat teduh) dan bekas benturan yang menetap. */
import * as T from '../lib/three.module.js';
const kanvas = (w, h, gambar) => { const c = document.createElement('canvas'); c.width = w; c.height = h; gambar(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = T.SRGBColorSpace; return t; };
let BULAT = null;
const bulat = () => BULAT || (BULAT = kanvas(128, 128, (k) => { const g = k.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(12,6,8,1)'); g.addColorStop(.45, 'rgba(12,6,8,.72)'); g.addColorStop(1, 'rgba(12,6,8,0)'); k.fillStyle = g; k.fillRect(0, 0, 128, 128); }));
/* alpha target dibiarkan: dipakai pasca sebagai penanda kabur gerak */
const CAMPUR = { blending: T.CustomBlending, blendSrc: T.SrcAlphaFactor, blendDst: T.OneMinusSrcAlphaFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor };
const datar = (map, urut) => { const m = new T.Mesh(new T.PlaneGeometry(1, 1), new T.MeshBasicMaterial({ map, transparent: true, depthWrite: false, ...CAMPUR, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })); m.rotation.x = -Math.PI / 2; m.renderOrder = urut; m.frustumCulled = false; return m; };
const kotak = new T.Box3(), v = new T.Vector3(), s = new T.Vector3();
export function bayanganKontak(akar, D) {
  const M = new Map();
  return (w) => {
    const A = w.p.a3; if (!A?.sepatu) return; let q = M.get(w);
    if (!q) { q = [0, 1, 2].map(() => datar(bulat(), 2)); for (const m of q) akar.add(m); M.set(w, q); }
    w.G.updateMatrixWorld(true); let tengah = null, rendah = 9;
    for (let i = 0; i < 2; i++) {
      const sp = A.sepatu[i], m = q[i]; m.visible = false; if (!sp || !w.G.visible) continue; let ada = sp; for (let p = sp; p; p = p.parent) if (!p.visible) ada = null; if (!ada) continue;
      kotak.setFromObject(sp); if (kotak.isEmpty()) continue; kotak.getCenter(v); kotak.getSize(s); const tanah = D.pijak(v.x, v.z), h = Math.max(0, kotak.min.y - tanah), k = Math.max(0, 1 - h / .45), r = Math.max(.16, Math.max(s.x, s.z));
      m.position.set(v.x, tanah + .012, v.z); m.scale.set(r * (1.55 + h), r * (1.55 + h), 1); m.material.opacity = .78 * k; m.visible = k > .02; rendah = Math.min(rendah, h); tengah = tengah ? [(tengah[0] + v.x) / 2, (tengah[1] + v.z) / 2, Math.hypot(tengah[0] - v.x, tengah[1] - v.z)] : [v.x, v.z, 0];
    }
    const b = q[2]; b.visible = !!tengah && rendah < 1.2; if (!b.visible) return; const lebar = .75 * (w.G.scale.x || 1) * (w.p.besarBadan || 1) + tengah[2] * .7; b.position.set(tengah[0], D.pijak(tengah[0], tengah[1]) + .008, tengah[1]); b.scale.set(lebar * (w.z || 1), lebar * .8, 1); b.material.opacity = .36 * Math.max(0, 1 - rendah / 1.2);
  };
}
const acak = (n) => { const x = Math.sin(n * 91.17) * 43758.55; return x - Math.floor(x); };
const retak = () => kanvas(512, 512, (k) => {
  const g = k.createRadialGradient(256, 256, 0, 256, 256, 170); g.addColorStop(0, 'rgba(10,5,4,.85)'); g.addColorStop(.35, 'rgba(20,10,8,.45)'); g.addColorStop(1, 'rgba(20,10,8,0)'); k.fillStyle = g; k.fillRect(0, 0, 512, 512); k.lineCap = 'round'; k.lineJoin = 'round';
  const urat = (x, y, a, p, l, n) => { for (let i = 0; i < 7 && p > 6; i++) { const L = p * (.22 + .12 * acak(n + i)), x2 = x + Math.cos(a) * L, y2 = y + Math.sin(a) * L; k.strokeStyle = 'rgba(150,96,70,.45)'; k.lineWidth = l + 2; k.beginPath(); k.moveTo(x + 2, y + 3); k.lineTo(x2 + 2, y2 + 3); k.stroke(); k.strokeStyle = 'rgba(12,5,4,.96)'; k.lineWidth = l; k.beginPath(); k.moveTo(x, y); k.lineTo(x2, y2); k.stroke(); if (i === 2 && l > 4) urat(x2, y2, a + (acak(n) > .5 ? .9 : -.9), p * .5, l * .55, n + 40); x = x2; y = y2; a += (acak(n + i + 7) - .5) * .9; l *= .8; p *= .93; } };
  for (let i = 0; i < 11; i++) urat(256, 256, i / 11 * Math.PI * 2 + acak(i) * .4, 175 + 90 * acak(i + 3), 13, i * 13);
  for (let i = 0; i < 26; i++) { const a = acak(i + 60) * 6.283, r = 25 + 110 * acak(i + 90); k.fillStyle = 'rgba(14,7,5,.9)'; k.beginPath(); k.ellipse(256 + Math.cos(a) * r, 256 + Math.sin(a) * r, 4 + 9 * acak(i), 3 + 6 * acak(i + 1), a, 0, 6.283); k.fill(); }
});
const tebas = (nyala) => kanvas(512, 64, (k) => {
  const garis = (l, w) => { k.strokeStyle = w; k.lineWidth = l; k.lineCap = 'round'; k.beginPath(); k.moveTo(12, 36); k.quadraticCurveTo(256, 20, 500, 30); k.stroke(); };
  if (nyala) { garis(20, 'rgba(120,140,255,.35)'); garis(9, 'rgba(200,215,255,.9)'); garis(3, '#ffffff'); } else { garis(15, 'rgba(14,6,5,.85)'); garis(5, 'rgba(255,170,110,.75)'); }
});
/** L = [{ jenis: 'retak'|'gores', di: [x, z], y?, r, t: detik muncul, a: putaran }] atau { jenis: 'irisan', di: [x, z], naik, r, t, sampai, a } (garis tebasan di badan, menghadap kamera). */
export function bekasBentur(akar, D, L) {
  const M = L.map((q, i) => {
    let m;
    if (q.jenis === 'irisan') { m = new T.Sprite(new T.SpriteMaterial({ map: tebas(1), transparent: true, depthWrite: false, depthTest: false, rotation: q.a ?? .5 })); m.position.set(q.di[0], D.pijak(q.di[0], q.di[1]) + (q.naik ?? 1.4), q.di[1]); m.renderOrder = 9; }
    else { m = datar(q.jenis === 'gores' ? tebas(0) : retak(), 1); m.rotation.z = q.a ?? i * 1.3; m.position.set(q.di[0], D.pijak(q.di[0], q.di[1]) + .006, q.di[1]); }
    akar.add(m); return m;
  });
  return (t) => L.forEach((q, i) => { const m = M[i], u = t - (q.t ?? -1); m.visible = u >= 0 && t < (q.sampai ?? 1e9); if (!m.visible) return; const k = Math.min(1, u / .08); if (q.jenis === 'irisan') { m.scale.set(q.r * (.3 + .7 * k), q.r / 8, 1); return; } const r = q.r * (.55 + .45 * k); if (q.jenis === 'gores') m.scale.set(r, r / 8, 1); else m.scale.set(r, r, 1); });
}
