// Gerak ala anime untuk dunia drone (S.gerakAnime): pose per 2-3 bingkai, beku saat kena, gambar kilat benturan, dan bentuk sapuan.
import * as T from '../lib/three.module.js';
const { floor, min } = Math, F = 24;

// ---------- WAKTU ----------
/** Pose ditahan, melesat paling lama 5 bingkai, lalu ditahan lagi. Bagian 'cepat', 'lurus', dan gerak yang sudah rapat tidak diubah. */
export const geserAnime = (J, t) => { for (let i = 1; i < J.length; i++) if (t < J[i][0]) { const a = J[i - 1][0], l = J[i][0] - a; if (t < a || l < .25 || J[i][2] === 'cepat' || J[i][2] === 'lurus') return t; const m = min(.21, l * .5), p = (l - m) / 2, x = t - a, u = x < p ? .05 * x / p : x < p + m ? .05 + .90 * (1 - (1 - (x - p) / m) ** 2) : .95 + .05 * (x - p - m) / p; return a + u * l; } return t; };
export const pasAnime = (t, n) => floor(t * F / n + 1e-4) * n / F;
/** Lama tahan pose per bagian: S.irama [[t0, t1, n], ...] (n = 1: 24 gambar/dtk, 2: 12, 3: 8, 4-6: diam). Hitungan mulai lagi di tiap batas supaya pose tidak pernah mundur. */
export const pasIrama = (t, n, I = []) => { let a = 0; for (const [m, b, k] of I) { if (t >= m - 1e-4 && t < b - 1e-4) { a = m; n = k; break; } if (t >= b - 1e-4) a = Math.max(a, b); } return a + pasAnime(t - a, n); };
/** Benturan yang membekukan gerak: S.henti [[detik, bingkai], ...]; bila kosong diambil dari S.guncang yang cukup kuat. */
export const daftarHenti = (S) => (S.henti || (S.guncang || []).filter((g) => g[2] >= .06).map((g) => [g[0], g[2] >= .08 ? 4 : 3])).map(([t, n]) => [t, n / F]).sort((a, b) => a[0] - b[0]);
/** Detik layar -> [detik gerak, sedang beku, batas bawah]. Setelah beku, gerak mengejar dalam 4 bingkai supaya tetap pas dengan suara. */
export const waktuHenti = (H, t) => { for (let i = H.length - 1; i >= 0; i--) { const [a, h] = H[i], c = 4 / F; if (t < a - 1e-4) continue; if (t < a + h - 1e-4) return [a, 1, a]; if (t < a + h + c) return [a + (t - a - h) * (h + c) / c, 0, a]; break; } return [t, 0, -1]; };

// ---------- GAMBAR KILAT BENTURAN ----------
/** Dipakai pasca.js: 0 mati, 1 negatif (latar hitam), 2 positif (latar putih). */
export const BENTUR = { bnt: { value: 0 }, bntW: { value: new T.Color('#ffffff') }, bntP: { value: new T.Vector2(.5, .5) }, bntR: { value: .5625 }, /* lensa mata ikan: S.lensa = [[detik, kuat 0-3], ...] */ lensa: { value: 0 } };
export const GLSL_BENTUR = `if (bnt > .5) { float tk = 1. - step(.5, texture2D(a, u).a), lm = dot(gl_FragColor.rgb, vec3(.30, .59, .11)); vec2 d = (u - bntP) * vec2(bntR, 1.); float r = length(d), an = atan(d.y, d.x) * 14., id = floor(an), h = fract(sin(id * 91.7) * 4375.5), h2 = fract(sin(id * 47.3 + 5.) * 9137.1), w = abs(fract(an) - .5), sr = step(.34, h) * step(.16 + .20 * h2, r) * step(w, (.10 + .38 * h) * smoothstep(.10, .62, r));
  vec3 hitam = vec3(.012, .010, .022), putih = vec3(1.); float gelap = step(lm, .10), kilat = step(.86, lm);
  if (bnt < 1.5) { vec3 L = mix(hitam, mix(bntW, putih, .25), sr); L = mix(L, putih, kilat); gl_FragColor.rgb = mix(mix(L, bntW, gelap * .9 * step(r, .5) * (1. - sr)), mix(putih, hitam, step(.42, lm)), tk); }
  else { vec3 L = mix(putih, hitam, sr); L = mix(L, hitam, max(gelap, kilat * step(r, .42))); gl_FragColor.rgb = mix(L, mix(hitam, mix(bntW, putih, .55), step(.50, lm)), tk); } }`;
/** S.gambarBentur [[detik, warna, pusat [x, y] layar 0-1, jumlah bingkai = 1, mode = 2], ...]: siluet hitam di latar putih (2) atau kebalikannya (1), hanya untuk serangan puncak. */
export const aturBentur = (S, t, rasio) => { let n = 0; for (const [a, w, p, jml = 1, mode = 2] of S.gambarBentur || []) { const k = floor((t - a) * F + 1e-3); if (k >= 0 && k < jml) { n = k ? 3 - mode : mode; BENTUR.bntW.value.set(w || '#ffffff').convertLinearToSRGB(); BENTUR.bntP.value.set(...(p || [.5, .5])); } } BENTUR.bnt.value = n; BENTUR.bntR.value = rasio; };

// ---------- SAPUAN ----------
const N = 7, bahanSapu = () => new T.ShaderMaterial({ side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.ZeroFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.ZeroFactor, uniforms: { w: { value: new T.Color() }, w2: { value: new T.Color() }, k: { value: 1 }, padat: { value: 0 } },
  vertexShader: 'varying vec2 q; void main(){ q = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: `uniform vec3 w, w2; uniform float k, padat; varying vec2 q; float h(float x){ return fract(sin(x * 127.1) * 4375.5); }
void main(){ float b = q.y * 9., i = floor(b), e = mix(h(i), h(i + 1.), smoothstep(.35, .65, fract(b))), tepi = 1. - abs(q.y * 2. - 1.); if (q.x < 1. - k * mix(.35 + .65 * e, .80 + .20 * e, padat)) discard; if (tepi < mix(.55 * (1. - q.x) * h(i + 7.), .9 * max(0., 1. - (q.x - 1. + k) / k), padat)) discard; gl_FragColor = vec4(mix(w, w2, smoothstep(.45, 1., q.x) * step(.45, e)), 1.); }` });
/** Pita sapuan satu anggota badan atau bilah. */
export class Sapuan { constructor(G) { const g = new T.BufferGeometry(), I = [], uv = []; for (let i = 0; i < N; i++) uv.push(i / (N - 1), 0, i / (N - 1), 1); for (let i = 0; i + 1 < N; i++) { const a = i * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } g.setAttribute('position', new T.BufferAttribute(new Float32Array(N * 6), 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(I); this.m = new T.Mesh(g, bahanSapu()); this.m.frustumCulled = false; this.m.visible = false; G.add(this.m); }
  /** L = [[pangkal, ujung], ...] dari yang lama ke sekarang; r > 0: pita menghadap kamera selebar r di jalur ujungnya. */
  atur(L, r, mata, w, w2, k) { const A = new T.CatmullRomCurve3(L.map((q) => q[0])), B = new T.CatmullRomCurve3(L.map((q) => q[1])), p = this.m.geometry.attributes.position; for (let i = 0; i < N; i++) { const u = i / (N - 1); let a = A.getPoint(u), b = B.getPoint(u); if (r) { const s = B.getTangent(u).cross(mata.clone().sub(b)).normalize().multiplyScalar(r * (.45 + .55 * u)); a = b.clone().sub(s); b = b.clone().add(s); } else a = b.clone().lerp(a, .08 + .92 * u); /* sapuan bilah meruncing ke belakang */ p.setXYZ(i * 2, a.x, a.y, a.z); p.setXYZ(i * 2 + 1, b.x, b.y, b.z); } p.needsUpdate = true; const U = this.m.material.uniforms; U.w.value.copy(w); U.w2.value.copy(w2); U.k.value = k; this.m.visible = true; }
  buang() { this.m.removeFromParent(); this.m.geometry.dispose(); this.m.material.dispose(); } }
