/** Efek laga (S.vfx). Semua dihitung dari waktu bidikan dan memudar halus, tidak ada yang nyala-mati.
 *  {jenis, t, lama, di: [x, z], y: tinggi dari pijakan, r: jari-jari m, warna, kuat}
 *  kena      bintang cahaya di titik benturan
 *  listrik   cabang petir tipis yang merambat dari satu titik
 *  gelombang cincin kejut di tanah
 *  garis     garis kecepatan di tepi gambar, mengarah ke titik benturan */
import * as T from '../lib/three.module.js';
const MODE = { kena: 0, listrik: 1, gelombang: 2, garis: 3 }, LAMA = { kena: .30, listrik: .42, gelombang: .55, garis: .34 }, JARI = { kena: .8, listrik: 1.1, gelombang: 2.2, garis: 4.5 };
const VS = 'varying vec2 q; void main(){ q = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }';
const FS = `varying vec2 q; uniform vec3 w; uniform float u, k, b; uniform int m;
float h(float x){ return fract(sin(x * 127.1 + b * 31.7) * 43758.5453); }
float n(float x){ float i = floor(x), f = fract(x); f = f * f * (3. - 2. * f); return mix(h(i), h(i + 1.), f) * 2. - 1.; }
void main(){ float r = length(q), a = atan(q.y, q.x), v = 0., inti = 0.; if (r > 1.) discard; float tepi = 1. - smoothstep(.72, 1., r), pudar = (1. - u) * (1. - u);
  if (m == 0) { float buka = 1. - pow(1. - min(1., u * 2.6), 3.);
    for (int i = 0; i < 7; i++) { float fi = float(i), s = fi * .8976 + h(fi) * .7, p = (.45 + .55 * h(fi + 9.)) * buka, d = abs(sin(a - s)) * r, maju = step(0., cos(a - s)); float l = maju * (1. - smoothstep(p * .25, p, r)); v += l * smoothstep(.030 * (1. - r / max(p, .01)) + .004, 0., d); inti += l * smoothstep(.012, 0., d); }
    float g = exp(-r * r * 48.); v += g * .8; inti += exp(-r * r * 220.) * 1.3; }
  else if (m == 1) { float buka = min(1., u * 3.2);
    for (int i = 0; i < 6; i++) { float fi = float(i), s = fi * 1.0472 + h(fi + 3.) * .8, p = (.55 + .45 * h(fi + 5.)) * buka; vec2 e = vec2(cos(s), sin(s)); float x = dot(q, e), y = dot(q, vec2(-e.y, e.x)); if (x < 0. || x > p) continue;
      float j = (n(x * 9. + fi * 17. + u * 2.2) * .085 + n(x * 23. + fi * 5. + u * 3.1) * .040) * smoothstep(0., .25, x), d = abs(y - j), t = 1. - x / p; v += smoothstep(.050, 0., d) * .45 * t + smoothstep(.012, 0., d) * t; inti += smoothstep(.007, 0., d) * (.35 + .65 * t); }
    v += exp(-r * r * 40.) * .6; }
  else if (m == 2) { float c = .12 + .84 * (1. - pow(1. - u, 3.)), d = r - c, leb = .05 + .10 * (1. - u); v = smoothstep(leb * 1.9, 0., -d) * step(d, 0.) * .8 + smoothstep(leb * .35, 0., d) * step(0., d); v *= .75 + .25 * n(a * 6. + 3.); inti = smoothstep(.016, 0., abs(d)) * .8; }
  else { float an = (a + 3.14159) * 15.0, id = floor(an), x = abs(fract(an) - .5), ada = step(.45, h(id)), mulai = .42 + .30 * h(id + 40.); v = ada * smoothstep(.30 * smoothstep(mulai, 1., r) + .01, 0., x) * smoothstep(mulai, mulai + .25, r) * .55; tepi = 1. - smoothstep(.92, 1., r); pudar = sin(3.14159 * min(1., u * .85 + .15)); }
  gl_FragColor = vec4((w * v * 1.5 + vec3(1.) * inti) * tepi * pudar * k, 0.); }`;
export const pasangVfx = (S, akar, km, D) => (S.vfx || []).map((o, i) => {
  const m0 = MODE[o.jenis]; if (m0 === undefined) throw new Error('Jenis vfx tidak dikenal: ' + o.jenis);
  const lama = o.lama ?? LAMA[o.jenis], R = o.r ?? JARI[o.jenis], [x, z] = o.di, y = D.pijak(x, z) + (o.y ?? (m0 === 2 ? .1 : 1.3));
  const m = new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: m0 !== 3, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor, vertexShader: VS, fragmentShader: FS,
    uniforms: { w: { value: new T.Color(o.warna || (m0 === 1 ? '#6f8cff' : '#ffc870')) }, u: { value: 0 }, k: { value: o.kuat ?? 1 }, b: { value: o.benih ?? i + 1 }, m: { value: m0 } } }));
  if (m0 === 2) { const P = m.geometry = new T.PlaneGeometry(2, 2, 48, 48), A = P.attributes.position, h0 = D.pijak(x, z); for (let k = 0; k < A.count; k++) A.setZ(k, Math.max(-.5, Math.min(.5, D.pijak(x + A.getX(k) * R, z - A.getY(k) * R) - h0)) / R); } // cincin mengikuti lekuk tanah
  m.position.set(x, y, z); m.scale.setScalar(R); m.frustumCulled = false; m.renderOrder = 24; m.visible = false; if (m0 === 2) m.rotation.x = -Math.PI / 2; akar.add(m); const maju = new T.Vector3();
  return (t) => { const u = (t - o.t) / lama; m.visible = u >= 0 && u < 1; if (!m.visible) return; m.material.uniforms.u.value = u; if (m0 === 2) return; m.quaternion.copy(km.quaternion); if (m0 !== 3) m.position.set(x, y, z).addScaledVector(maju.copy(km.position).sub(m.position).normalize(), .45); }; // sedikit di depan badan supaya tidak terpotong
});
