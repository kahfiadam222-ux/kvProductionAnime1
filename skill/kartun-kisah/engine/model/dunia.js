// Benda dan alam GLB untuk dunia 3D: peti, gerobak, meja, bangku, obor, rumput, batu.
import * as T from '../lib/three.module.js'; import { MODEL, model } from './muat.js'; import { U } from '../jelajah/bahan3.js';
const { PI } = Math, hash = (a) => { const v = Math.sin(a * 127.1) * 43758.5; return v - Math.floor(v); };
/** Kayu Dlaga: tekstur aslinya digelapkan dan dihangatkan supaya sewarna dengan rumah dan pagar. */
const kayu = (w, k = 1) => (b) => { b.color.set(w).multiplyScalar(k); b.roughness = .86; b.roughnessMap = null; b.metalness = 0; b.metalnessMap = null; };
const taruh = (G, q, x, y, z, ry = 0, s = 1) => { q.position.set(x, y, z); q.rotation.y = ry; Array.isArray(s) ? q.scale.set(...s) : q.scale.setScalar(s); G.add(q); return q; };
const KAYU = '#8f7f6c', TUA = '#8c7a66';
/** Pengganti benda lama. lama(jenis, isi) membuat benda aslinya, dipakai untuk bagian yang tetap (karung, hidangan). */
/** Obor: pusat genggaman di titik asal, keranjang api di y .33 - .56. Nyalanya tetap api mesin. */
const obor = () => model('obor', { ubah: (b) => { b.metalness = Math.min(b.metalness, .4); } });
export const GANTI = {
  oborTangan: () => MODEL.obor ? obor() : null,
  obor: (o, b, lama) => { if (!MODEL.obor) return null; const G = new T.Group(), h = o.h ?? 2.1; G.add(lama({ ...o, polos: 1 })); taruh(G, obor(), 0, h - .46, 0); return G; },
  tumpuk: (o, b, lama) => { if (!MODEL.peti1) return null; const G = new T.Group(), P = ['peti1', 'peti3', 'peti6', 'peti8']; [[-.40, 0, -.02, .62], [.30, 0, .04, .66], [-.10, .62, .0, .52]].forEach(([x, y, z, s], i) => taruh(G, model(P[(b + i) % 4], { ubah: kayu(i % 2 ? '#7d7060' : KAYU) }), x, y, z, (hash(b * 7 + i) - .5) * .5, s)); const k = lama({ n: 3 }); taruh(G, k, .02, 0, .66, .2, .82); return G; },
  /** Perahu kayu kiriman: lambung membujur sumbu z sepanjang l, terbenam sedikit di air. */
  perahu: (o) => { if (!MODEL.perahu_kayu) return null; const G = new T.Group(), s = (o.l ?? 3.6) / .981; taruh(G, model('perahu_kayu', { ubah: (b) => { b.color.multiplyScalar(.95); } }), 0, -.16, 0, 0, [s, s * .8, s]); return G; },
  gerobak: (o, b, lama) => { if (!MODEL.gerobak || o.polos) return null; const G = new T.Group(); taruh(G, model('gerobak', { pilih: (p) => !(o.buka ? /^b[1245]$/ : /^b[12]$/).test(p.nama) /* buka: gerobak besar tanpa atap terpal, muatannya terlihat */, ubah: (b) => { b.color.multiplyScalar(1.05).multiply(new T.Color('#fff0dc')); } }), 0, 0, 0, PI); return G; },
  mejaMakan: (o, b, lama) => { if (!MODEL.meja) return null; const G = new T.Group(), m = model('meja', { ubah: kayu(TUA) }); taruh(G, m, 0, 0, 0, PI / 2, [.92 / .83, .682 / .858, (o.l ?? 1.7) / 1.667]); G.add(lama({ ...o, hidang: 1 })); return G; },
  bangku: (o) => { if (!MODEL.bangku) return null; const G = new T.Group(), l = o.l ?? 1.5; taruh(G, model('bangku', { ubah: kayu(TUA) }), 0, 0, 0, PI / 2, [1.05, 1.02, l / 1.667]); return G; },
};
/** Dua roda gerobak, poros di titik asal, berputar pada sumbu z (sama seperti roda lama). */
export const rodaModel = (s) => { if (!MODEL.gerobak) return null; const p = MODEL.gerobak.find((q) => q.nama === (s < 0 ? 'b1' : 'b2')), g = p.geo; g.computeBoundingBox(); const c = g.boundingBox.getCenter(new T.Vector3()), b = p.bahan.clone(); b.color.multiplyScalar(1.15); const m = new T.Mesh(g, b), q = new T.Group(); m.castShadow = m.receiveShadow = true; m.layers.enable(1); m.position.copy(c).negate(); const h = new T.Group(); h.add(m); h.rotation.y = -PI / 2; q.add(h); return { q, di: [-c.x, c.y, -c.z], r: (g.boundingBox.max.y - g.boundingBox.min.y) / 2 }; };
/** Rumput: tekstur foto dicampur ke warna rumput wilayah, bergoyang searah angin mesin, pangkal lebih gelap. */
export const bahanRumput = (warna, berwarna = 0) => { const b = MODEL.rumput0[0].bahan.clone(), w = new T.Color(warna); b.roughness = .9; b.alphaTest = .38; b.onBeforeCompile = (s) => { s.uniforms.waktu = U.waktu; s.uniforms.wR = { value: w };
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float waktu; attribute float sisi; varying float tR, sR;').replace('#include <begin_vertex>', `#include <begin_vertex>
  { sR = sisi; tR = clamp(position.y / .6, 0., 1.); float f = waktu * 1.6 + position.x * .7;
  #ifdef USE_INSTANCING
    f += instanceMatrix[3].x * .31 + instanceMatrix[3].z * .23;
  #endif
  transformed.x += tR * tR * .10 * sin(f) * (.6 + .4 * sin(f * .37)); transformed.z += tR * tR * .06 * cos(f * .83); }`);
  s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 wR; varying float tR, sR;').replace('#include <map_fragment>', `#include <map_fragment>
  { float kl = fract(sin(floor(vMapUv.x * 90.) * 12.98) * 43758.5); float tp = pow(abs(sR * 2. - 1.), 3.); if (tR < .05 + .26 * kl + .34 * tp || tR > 1.04 - (.50 + .3 * kl) * tp || tp > .80 + .2 * kl) discard; float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); diffuseColor.rgb = mix(diffuseColor.rgb, wR * clamp(l * 5.2, .12, 1.9), .72) * mix(.42, 1.08, tR); }`)
    // sisi belakang kartu memakai normal yang sama supaya tidak berganti gelap terang
    .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n  normal = normalize(vNormal);'); }; b.customProgramCacheKey = () => 'rumputGLB'; return b; };
export const geoRumput = (i = 0) => { const g = MODEL['rumput' + i]?.[0].geo; if (g && !g.attributes.sisi) { const u = g.attributes.uv, a = new Float32Array(u.count); for (let k = 0; k < u.count; k += 4) { const L = [0, 1, 2, 3].map((e) => u.getX(k + e)), lo = Math.min(...L), hi = Math.max(...L); L.forEach((v, e) => { a[k + e] = (v - lo) / (hi - lo || 1); }); } g.setAttribute('sisi', new T.BufferAttribute(a, 1)); } return g; };
/** Batu scan dibuat sewarna Dlaga: cokelat gurunnya diredam ke abu hangat, lumut tumbuh di sisi atas. */
export const bahanBatu = (nama, { lumut = '#54702e', tinta = '#7f7a70', k = .75 } = {}) => { const b = MODEL[nama][0].bahan.clone(), l = new T.Color(lumut), t = new T.Color(tinta); b.onBeforeCompile = (s) => { s.uniforms.lmB = { value: l }; s.uniforms.tnB = { value: t }; s.uniforms.kB = { value: k };
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 pB;').replace('#include <project_vertex>', `#include <project_vertex>
  { vec4 q = vec4(transformed, 1.);
  #ifdef USE_INSTANCING
    q = instanceMatrix * q;
  #endif
  pB = (modelMatrix * q).xyz; }`);
  s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
  varying vec3 pB; uniform vec3 lmB, tnB; uniform float kB; float hB(vec3 p){ return fract(sin(dot(p, vec3(12.98, 78.23, 37.7))) * 43758.5); } float nB(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mix(hB(i), hB(i + vec3(1, 0, 0)), f.x), mix(hB(i + vec3(0, 1, 0)), hB(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(hB(i + vec3(0, 0, 1)), hB(i + vec3(1, 0, 1)), f.x), mix(hB(i + vec3(0, 1, 1)), hB(i + vec3(1)), f.x), f.y), f.z); }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
  { float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); diffuseColor.rgb = mix(diffuseColor.rgb, tnB * clamp(l * 3.0, .10, 1.5), .78); float ny = inverseTransformDirection(normal, viewMatrix).y, m = smoothstep(.52, .86, ny * .8 + (nB(pB * 2.3) * .6 + nB(pB * 8.) * .4 - .5) * .75) * kB; diffuseColor.rgb = mix(diffuseColor.rgb, lmB * (.55 + .7 * nB(pB * 19.)), m); roughnessFactor = mix(roughnessFactor, 1., m); float r1 = nB(pB * 11.), r2 = nB(pB * 34. + 7.); diffuseColor.rgb *= .66 + .42 * r1 + .28 * r2; normal = normalize(normal + mat3(viewMatrix) * (vec3(nB(pB * 13.), nB(pB * 13. + 4.), nB(pB * 13. + 9.)) - .5 + .6 * (vec3(r2, nB(pB * 34. + 3.), nB(pB * 34. + 5.)) - .5)) * .75); }`); }; b.customProgramCacheKey = () => 'batuGLB'; return b; };
export const geoBatu = (nama) => MODEL[nama]?.[0].geo;
export { MODEL, model };
