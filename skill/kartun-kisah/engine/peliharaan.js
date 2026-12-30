// Peliharaan: serigala yang ikut berevolusi (bentuk dari serigala.js). n = 1 ungu keabu-abuan, 2 lebih besar keemasan, 3 roh emas setinggi tuannya. Menghadap +x, telapak di y = 0.
import * as T from './lib/three.module.js';
import { createAnimeWolfRig } from './serigala.js';
/** Derau halus 3D untuk asap. */
const DERAU = 'float h(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); } float n3(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mix(h(i), h(i + vec3(1,0,0)), f.x), mix(h(i + vec3(0,1,0)), h(i + vec3(1,1,0)), f.x), f.y), mix(mix(h(i + vec3(0,0,1)), h(i + vec3(1,0,1)), f.x), mix(h(i + vec3(0,1,1)), h(i + vec3(1,1,1)), f.x), f.y), f.z); } ';

/** Wujud roh setengah berasap: badan emas tembus cahaya yang tepinya bergolak dan terurai ke bawah, mata tetap menyala. Lapisan kedalaman dulu supaya sambungan tidak terlihat. */
function jadiRoh(isi, waktu) {
  const roh = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: waktu }, vertexShader: 'uniform float t; varying vec3 vn; varying vec3 vp; varying vec3 vw; ' + DERAU + 'void main(){ vec4 w = modelMatrix * vec4(position, 1.); float bawah = 1. - smoothstep(70., 150., w.y); float g = n3(w.xyz * .075 + vec3(t * .5, -t * 1.1, 0.)) - .5; vec3 q = position + normal * g * (.035 + .11 * bawah); vec4 p = modelViewMatrix * vec4(q, 1.); vn = normalize(normalMatrix * normal); vp = p.xyz; vw = w.xyz; gl_Position = projectionMatrix * p; }',
    fragmentShader: 'uniform float t; varying vec3 vn; varying vec3 vp; varying vec3 vw; ' + DERAU + 'void main(){ float tepi = pow(1. - abs(dot(normalize(vn), normalize(-vp))), 1.6); float a1 = n3(vw * .07 + vec3(t * .35, -t * 1.0, 0.)), a2 = n3(vw * .17 + vec3(-t * .5, -t * 1.7, t * .3)); float asap = a1 * .65 + a2 * .35; float bawah = 1. - smoothstep(64., 140., vw.y); vec3 c = mix(vec3(1., .78, .18), vec3(1., 1., .86), max(tepi, smoothstep(.55, .85, asap))); float a = (.56 + .38 * tepi) * mix(smoothstep(.18, .62, asap) * .5 + .62, smoothstep(.34, .66, asap), bawah) * smoothstep(46., 92., vw.y + (asap - .5) * 46.); gl_FragColor = vec4(c, a); }' });
  const dalam = new T.ShaderMaterial({ colorWrite: false, uniforms: roh.uniforms, vertexShader: roh.vertexShader, fragmentShader: 'void main(){ gl_FragColor = vec4(0.); }' }), daftar = []; const tepi = []; isi.traverse((m) => { if (!m.isMesh) return; if (m.userData.tepi) tepi.push(m); else if (!m.userData.mata) daftar.push(m); }); for (const m of tepi) m.removeFromParent();
  for (const m of daftar) { const d = new T.Mesh(m.geometry, dalam); d.renderOrder = 5; m.add(d); m.material = roh; m.renderOrder = 6; }
}
/** Kepulan asap emas yang naik dan hanyut ke belakang di sekitar badan roh. */
function kepulan(n) {
  const S = 64, D = new Uint8Array(S * S * 4), acak = (i) => { const x = Math.sin(i * 91.7) * 43758.5453; return x - Math.floor(x); };
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const u = x / S * 2 - 1, v = y / S * 2 - 1, r = Math.hypot(u, v), g = .75 + .25 * Math.sin(u * 7 + Math.sin(v * 5) * 2) * Math.sin(v * 6 - u * 3), i = (y * S + x) * 4; D.set([255, 255, 255, Math.round(255 * Math.max(0, 1 - r) ** 1.6 * g)], i); }
  const peta = new T.DataTexture(D, S, S); peta.magFilter = peta.minFilter = T.LinearFilter; peta.needsUpdate = true;
  const grup = new T.Group(), daftar = [...Array(n)].map((_, i) => { const m = new T.Sprite(new T.SpriteMaterial({ map: peta, color: i % 3 ? '#ff6600' : '#ffa31a', blending: T.AdditiveBlending, transparent: true, depthWrite: false })); m.renderOrder = 7; grup.add(m); return { m, x: -78 + acak(i + 1) * 104, y: 2 + acak(i + 2) ** 1.5 * 74, z: -22 + acak(i + 3) * 30, f: acak(i + 4), v: .13 + acak(i + 5) * .12, s: 14 + acak(i + 6) * 24 }; });
  return { grup, atur(t) { for (const p of daftar) { const u = (t * p.v + p.f) % 1; p.m.position.set(p.x - 30 * u + 5 * Math.sin(t * 1.3 + p.f * 9), p.y + 52 * u, p.z); p.m.scale.set(p.s * (.6 + u), p.s * (.8 + 1.2 * u), 1); p.m.material.rotation = p.f * 6 + u * 1.5; p.m.material.opacity = .22 * Math.sin(Math.PI * u); } } };
}
export function serigalaKecil(bahan, n = 1) {
  const akar = new T.Group(), isi = new T.Group(), rig = createAnimeWolfRig({ warna: n === 1 ? 'ungu' : 'emas', tebal: n === 1 ? 2.6 : 2 }); akar.add(isi); isi.add(rig.root);
  isi.rotation.y = Math.PI / 2; isi.scale.setScalar([23, 30, 68][n - 1]);
  const waktu = { value: 0 }, asap = n >= 3 ? kepulan(46) : null;
  if (n >= 3) { jadiRoh(isi, waktu); akar.add(asap.grup); }
  else { const M = new Set(); isi.traverse((m) => { if (m.isMesh && m.material.isMeshToonMaterial) M.add(m.material); }); for (const m of M) m.color.multiplyScalar(n === 1 ? .5 : .62); } // lampu panggung serial lebih terang daripada lampu pratinjau
  return { grup: akar, atur(t, H, lantai = 0, tampil = true) { akar.visible = tampil; rig.update(t); waktu.value = t; asap?.atur(t); if (n >= 3) akar.position.set(H.x - 68, lantai + 42 + 4 * Math.sin(t * 1.4), 10); else akar.position.set(H.x - 12 - n * 8, lantai, 42 + n * 13); akar.rotation.y = -.25; } };
}
