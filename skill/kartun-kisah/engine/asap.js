// Asap, api, daun, dan kabut yang bentuknya berasal dari simulasi fluida 3D (lihat tekstur/asap.png dan tekstur/api.png).
// Semua kedudukan adalah fungsi waktu, jadi bingkai boleh dilukis acak urutannya.
import * as T from './lib/three.module.js';
const { sin, cos, PI, max, min, floor, abs, sqrt } = Math, TAU = PI * 2, hal = (a, b, x) => { x = max(0, min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
export const ac = (n) => { const x = sin(n * 127.1 + 311.7) * 43758.5453; return x - floor(x); };
const muat = async (f) => { const i = new Image(); i.src = new URL('./tekstur/' + f, import.meta.url).href; await i.decode(); const t = new T.Texture(i); t.flipY = false; t.colorSpace = T.NoColorSpace; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.needsUpdate = true; return t; };
const [TA, TP] = await Promise.all([muat('asap.png'), muat('api.png')]);
const rgb = (w) => { const c = new T.Color().setStyle(w, T.LinearSRGBColorSpace); return [c.r, c.g, c.b]; };
/** Jam bersama untuk permukaan air yang mengalir (selaput sayap); diisi AuraNyata tiap frame. */
export const WK = { value: 0 };
export const pra = { transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendEquation: T.AddEquation };
export const kembar = (m, d) => { m.userData = { asli: 1, kembar: () => { if (!m.kb) { const n = m.kb = m.clone(); n.uniforms = m.uniforms; n.defines = { ...m.defines, PASNYALA: d }; n.userData = { asli: 1 }; } return m.kb; } }; return m; };
/** Kumpulan gumpalan. jenis 'asap' atau 'api'. Tiap gumpalan: p, z (ukuran cm), u (umur 0..1), v (ragam), a (pekat), r (putar), c (warna terang), d (warna bayangan), n (menyala), l (lebar banding tinggi). */
export class Kepul {
  constructor(N, jenis = 'asap', nyala = .10) { this.N = N; this.api = jenis === 'api'; const g = this.g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(this.api ? [-.5, 0, 0, .5, 0, 0, .5, 1, 0, -.5, 1, 0] : [-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0]), 3)); g.setAttribute('uv', new T.BufferAttribute(new Float32Array([0, 0, 1, 0, 1, 1, 0, 1]), 2)); g.setIndex([0, 1, 2, 0, 2, 3]); this.A = {}; for (const [s, n] of [['iP', 4], ['iQ', 4], ['iC', 4], ['iD', 4]]) { const a = this.A[s] = new T.InstancedBufferAttribute(new Float32Array(N * n), n); a.setUsage(T.DynamicDrawUsage); g.setAttribute(s, a); }
    const m = this.m = kembar(new T.ShaderMaterial({ ...pra, uniforms: { tx: { value: this.api ? TP : TA } }, defines: this.api ? { API: 1 } : {},
      vertexShader: `attribute vec4 iP, iQ, iC, iD; varying vec2 u; varying vec4 q, c, d; void main(){ u = uv; q = iQ; c = iC; d = iD; vec4 v = modelViewMatrix * vec4(iP.xyz, 1.); float s = sin(iQ.w), k = cos(iQ.w); vec2 p = position.xy * vec2(iP.w * iD.w, iP.w); v.xy += vec2(p.x * k - p.y * s, p.x * s + p.y * k); gl_Position = projectionMatrix * v; }`,
      fragmentShader: `varying vec2 u; varying vec4 q, c, d; uniform sampler2D tx;
#ifdef API
vec3 am(float f){ f = mod(f, 32.); float y = floor(q.y + .5), v = step(3.5, y), x = y - 4. * v; vec2 w = vec2(mod(x, 2.) > .5 ? 1. - u.x : u.x, 1. - u.y); float k = mod(f, 8.), b = floor(f / 8.); return texture2D(tx, vec2((k + clamp(w.x, .01, .99)) / 16. + v * .5, (b + clamp(w.y, .01, .99)) / 4.)).rgb; }
void main(){ float f = q.x * 32., n = floor(f); vec3 s = mix(am(n), am(n + 1.), fract(f)); s.rg *= smoothstep(0., .16, u.y); float e = s.r * q.z; float so = s.b * .45 * q.z * d.x; if (e + so < .008) discard;
  // api kayu: tepi merah tua, badan jingga, inti kuning pucat; c = warna bahan bakar
  vec3 w = c.rgb * min(1.25, e * 2.3) ; w += vec3(1., .82, .46) * smoothstep(.42, 1.05, e) * c.a; float a = min(1., e * 1.15 + so);
#ifdef PASNYALA
  gl_FragColor = vec4(w * .42 * smoothstep(.02, .2, e), 0.) + vec4(0., 0., 0., min(.8, a)); 
#else
  gl_FragColor = vec4(w * min(1., e * 2.2) + vec3(.07, .06, .06) * so, a);
#endif
}
#else
vec2 am(float f){ f = clamp(f, 0., 15.); float y = floor(q.y + .5), k = step(2.5, y), v = y - 3. * k; vec2 w = vec2(k > .5 ? 1. - u.x : u.x, 1. - u.y); return texture2D(tx, vec2((mod(f, 8.) + clamp(w.x, .01, .99)) / 8., (v * 2. + floor(f / 8.) + clamp(w.y, .01, .99)) / 6.)).rg; }
void main(){ float f = q.x * 15., n = floor(f); vec2 s = mix(am(n), am(n + 1.), fract(f)); vec2 tp = smoothstep(vec2(0.), vec2(.13), u) * smoothstep(vec2(0.), vec2(.13), 1. - u); float a = s.g * q.z * tp.x * tp.y; if (a < .006) discard; float l = smoothstep(.16, .86, s.r); vec3 w = mix(d.rgb, c.rgb, l); w += c.rgb * c.a * (.25 + .75 * l * l);
#ifdef PASNYALA
  gl_FragColor = vec4(w * a * (float(PASNYALA) + .5 * c.a), a);
#else
  gl_FragColor = vec4(w * a, a);
#endif
}
#endif` }), this.api ? 1 : nyala.toFixed(3)); this.mesh = new T.Mesh(g, m); this.mesh.frustumCulled = false; this.mesh.castShadow = this.mesh.receiveShadow = false; this.L = []; }
  mulai() { this.L.length = 0; }
  tambah(p, z, u, v, a, r, c, d, n = 0, l = 1) { if (a > .008 && z > .1 && this.L.length < this.N) this.L.push([p.x, p.y, p.z, z, u, v, a, r, c, d, n, l, 0]); }
  /** hd = sudut hadap tokoh; gumpalan terjauh dilukis lebih dulu. */
  selesai(hd) { const s = sin(hd), k = cos(hd), { iP, iQ, iC, iD } = this.A; for (const q of this.L) q[12] = q[0] * s + q[2] * k; this.L.sort((a, b) => a[12] - b[12]); this.L.forEach((q, i) => { iP.setXYZW(i, q[0], q[1], q[2], q[3]); iQ.setXYZW(i, q[4], q[5], q[6], q[7]); iC.setXYZW(i, q[8][0], q[8][1], q[8][2], q[10]); iD.setXYZW(i, q[9][0], q[9][1], q[9][2], q[11]); }); this.g.instanceCount = this.L.length; this.mesh.visible = this.L.length > 0; for (const a of [iP, iQ, iC, iD]) a.needsUpdate = true; }
}
export const warnaA = rgb;
// ---------- DAUN: helai sungguhan yang berpilin saat jatuh ----------
let geoD; const geoDaun = () => { if (geoD) return geoD; const nx = 10, ny = 4, P = [], U = [], I = []; for (let i = 0; i <= nx; i++) for (let j = 0; j <= ny; j++) { const u = i / nx, w = j / ny * 2 - 1, l = .30 * sin(PI * u ** .82) ** .8 * (1 - .18 * u), z = w * l; P.push(u - .5, .16 * z * z / .09 * .5 + .10 * sin(u * 3.1 + .3) - .05 + .018 * sin(u * 22) * abs(w), z); U.push(u, w); if (i < nx && j < ny) { const a = i * (ny + 1) + j, b = a + ny + 1; I.push(a, b, a + 1, b, b + 1, a + 1); } } geoD = new T.BufferGeometry(); geoD.setAttribute('position', new T.Float32BufferAttribute(P, 3)); geoD.setAttribute('uv', new T.Float32BufferAttribute(U, 2)); geoD.setIndex(I); geoD.computeVertexNormals(); return geoD; };
export class Daun {
  constructor(N, W) { this.N = N; const g = geoDaun(), m = this.m = kembar(new T.ShaderMaterial({ side: T.DoubleSide, vertexShader: 'varying vec2 u; varying vec3 n; varying vec3 c; void main(){ u = uv; c = instanceColor; mat3 k = mat3(instanceMatrix); n = normalize(normalMatrix * k * normal); gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.); }',
      fragmentShader: `varying vec2 u; varying vec3 n; varying vec3 c; float h(vec2 v){ return fract(sin(dot(v, vec2(127.1, 311.7))) * 43758.5453); } float ns(vec2 v){ vec2 i = floor(v), f = fract(v); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + 1.), f.x), f.y); }
void main(){ float w = abs(u.y); vec3 N = normalize(n); float L = dot(N, normalize(vec3(-.4, .75, .55))), bl = N.z < 0. ? 1. : 0.; float tl = 1. - smoothstep(.0, .07, w), sb = 1. - smoothstep(.02, .12, abs(fract((u.x - w * .22) * 7.) - .5)); float bc = ns(u * vec2(7., 3.) + c.xy * 40.);
  vec3 k = c * (.55 + .5 * abs(L)); k += c * vec3(.55, .60, .12) * max(0., -L * (bl * 2. - 1.)) * .5; k = mix(k, k * 1.45 + .03, tl * .7); k = mix(k, k * 1.22, sb * .5 * (1. - tl)); k = mix(k, vec3(.30, .20, .07) * (.6 + .5 * abs(L)), smoothstep(.68, .86, bc) * .6 + smoothstep(.88, 1., w) * .35); k += pow(max(0., dot(reflect(vec3(0., 0., -1.), N), normalize(vec3(-.4, .75, .55)))), 18.) * .28;
#ifdef PASNYALA
  k *= 0.;
#endif
  gl_FragColor = vec4(k, 1.); }` }), 0); this.mesh = new T.InstancedMesh(g, m, N); this.mesh.frustumCulled = false; this.mesh.castShadow = true; const c = new T.Color(); for (let i = 0; i < N; i++) { const a = rgb(W[i % W.length]), k = .8 + .4 * ac(i + 3); c.setRGB(a[0] * k, a[1] * (.85 + .3 * ac(i + 9)), a[2] * k); this.mesh.setColorAt(i, c); } this.o = new T.Object3D(); }
  /** f(i, t) -> [Vector3, ukuran, kelajuan pilin]. */
  atur(t, f) { const o = this.o; for (let i = 0; i < this.N; i++) { const [p, z, w] = f(i, t); o.position.copy(p); o.scale.setScalar(max(.0001, z)); o.rotation.set(t * w * (.7 + ac(i)) + i, t * w * .6 * (ac(i + 5) - .5) * 2 + i * 2.1, .8 * sin(t * w * .9 + i * 1.7)); o.updateMatrix(); this.mesh.setMatrixAt(i, o.matrix); } this.mesh.instanceMatrix.needsUpdate = true; }
}
// ---------- AURA NYATA: asap/api/kabut/daun yang keluar dari badan ----------
// j jenis; w terang, b bayangan; n jumlah; z ukuran; naik cm; sebar cm; T umur dtk; al pekat; me menyala
const AN = {
  api: { api: { w: '#ff5a10', inti: .95, n: 46, z: 40, al: 1, so: .5, telapak: 1 }, asap: { w: '#6b625e', b: '#221c1b', n: 22, z: 30, naik: 96, sebar: 12, T: 1.7, al: .30, y0: 60 }, bara: ['#ffb040', 26] },
  magma: { api: { w: '#f2300a', inti: .55, n: 34, z: 34, al: .95, so: 1 }, asap: { w: '#7a6660', b: '#1c1312', n: 34, z: 34, naik: 88, sebar: 14, T: 2.1, al: .42, me: 0 }, bara: ['#ff7a28', 34] },
  kuat: { asap: { w: '#f3dcd2', b: '#a8645a', n: 54, z: 30, naik: 74, sebar: 10, T: 1.15, al: .34, me: .05 }, bara: ['#ff8a5a', 14] },
  gelap: { asap: { w: '#5d4a86', b: '#07040f', n: 78, z: 34, naik: 40, sebar: 17, T: 2.4, al: .62, me: .02 } },
  racun: { asap: { w: '#7f9a3a', b: '#0d1a0a', n: 70, z: 33, naik: 38, sebar: 19, T: 2.5, al: .50, me: .03 } },
  cermin: { asap: { w: '#ffffff', b: '#a9b6cc', n: 64, z: 34, naik: 30, sebar: 20, T: 2.7, al: .44, me: .05 }, kilat: '#ffffff' },
  petir: { asap: { w: '#a79fd0', b: '#25203f', n: 40, z: 32, naik: 34, sebar: 18, T: 2.0, al: .34, me: .04 } },
  es: { asap: { w: '#f4fbff', b: '#9fc3da', n: 58, z: 34, naik: -34, sebar: 24, T: 2.6, al: .40, me: .03 }, kilat: '#e8f8ff' },
  manipulasi: { asap: { w: '#f1ecfb', b: '#a99fc8', n: 40, z: 32, naik: 30, sebar: 20, T: 2.6, al: .26, me: .03 } },
  angin: { asap: { w: '#eef4f2', b: '#a3b4b2', n: 40, z: 30, pusar: 1, naik: 60, sebar: 30, T: 1.7, al: .28 }, daun: [22, ['#5d7a2a', '#7f8f34', '#a98a36', '#4d6a2c'], 7, 1] },
  alam: { daun: [46, ['#3f6b22', '#5d8a2c', '#7c9a35', '#2f5520', '#b08a34'], 8.5, .7], asap: { w: '#dfe8d2', b: '#7f9272', n: 22, z: 32, naik: 18, sebar: 24, T: 3, al: .16 } },
  tanah: { asap: { w: '#cbb393', b: '#6d5740', n: 48, z: 34, naik: 22, sebar: 26, T: 2.2, al: .40, y1: 60 } },
  tanahNyala: { api: { w: '#ff7410', inti: .8, n: 26, z: 27, al: .8, so: .4 }, asap: { w: '#e0a868', b: '#6d4526', n: 40, z: 34, naik: 30, sebar: 24, T: 2.1, al: .30, me: .10, y1: 60 }, bara: ['#ffb040', 30] },
  emas: { asap: { w: '#fff0b0', b: '#c8801c', n: 60, z: 34, naik: 70, sebar: 20, T: 2.0, al: .40, me: .22 }, bara: ['#ffe080', 40] },
  mekar: { asap: { w: '#ff9ac4', b: '#5a0f3c', n: 60, z: 34, naik: 44, sebar: 20, T: 2.3, al: .46, me: .08 }, daun: [26, ['#ff8ab8', '#ffc0d8', '#e0407c', '#3a1028'], 6.5, .8] },
  gaung: { asap: { w: '#9fe8ff', b: '#2a2f8a', n: 60, z: 34, naik: 40, sebar: 20, T: 2.2, al: .44, me: .12 }, kilat: '#c8f4ff' },
  air: { asap: { w: '#f2f9fc', b: '#9dbccb', n: 52, z: 32, naik: 26, sebar: 24, T: 2.3, al: .40 }, kilat: '#d8f6ff' },
};
// Evolusi 3: aura berlapis pekat. Warna bayangannya lebih tua dan jenuh supaya terbaca di latar terang maupun gelap.
const PK = { emas: ['#ffe49a', '#c0641c'], mekar: ['#ff8abc', '#4a0c34'], gaung: ['#8fe0ff', '#3a2aa0'], api: ['#ff6a24', '#5a1208'], magma: ['#ff5a24', '#4a0c08'], kuat: ['#ff7a5a', '#7a1410'], gelap: ['#7a4ad0', '#0a0418'], racun: ['#8ad02a', '#0c2408'], cermin: ['#e4ecfb', '#5674b8'], petir: ['#c4a8ff', '#2c1a78'], es: ['#dff6ff', '#3f92d8'], manipulasi: ['#e84a5a', '#4a0a20'], angin: ['#c8f4ec', '#2c6a78'], alam: ['#f0a040', '#7a2410'], tanah: ['#e8b070', '#6a3c18'], tanahNyala: ['#ffa858', '#6d3210'], air: ['#a8e8ff', '#1a5ab0'] };
const pekat = (u) => { const a = AN[u]; if (!a) return a; const [w, b] = PK[u] || [a.asap?.w, a.asap?.b], q = { ...a }; if (a.asap) q.asap = { ...a.asap, w, b, n: Math.round(a.asap.n * 1.7 + 24), z: a.asap.z * 1.28, al: min(.86, a.asap.al * 1.75 + .12), sebar: a.asap.sebar * 1.25, me: (a.asap.me || 0) + .05, naik: a.asap.naik * (a.asap.naik < 0 ? 1 : 1.3) }; if (a.api) q.api = { ...a.api, n: Math.round(a.api.n * 1.5), z: a.api.z * 1.25, al: 1 }; if (a.daun) q.daun = [Math.round(a.daun[0] * 1.5), u === 'alam' ? ['#c8321c', '#e8641c', '#f0a024', '#a81f1c', '#f4c440'] : a.daun[1], a.daun[2], a.daun[3]]; if (a.bara) q.bara = [a.bara[0], Math.round(a.bara[1] * 1.6)]; return q; };
export const adaNyata = (u) => !!AN[u];
export class AuraNyata {
  constructor(unsur, nb = 0) { const a = this.a = nb >= 3 ? pekat(unsur) : AN[unsur]; this.nb = nb; const G = this.grup = new T.Group(); if (a.asap) { this.k = new Kepul(a.asap.n + 4); this.kw = [rgb(a.asap.w), rgb(a.asap.b)]; G.add(this.k.mesh); } if (a.api) { this.f = new Kepul(a.api.n + 8, 'api'); this.fw = rgb(a.api.w); G.add(this.f.mesh); } if (a.daun) { this.d = new Daun(a.daun[0], a.daun[1]); G.add(this.d.mesh); }
    const bt = a.bara || (a.kilat && [a.kilat, 26]); if (bt) { const m = new T.MeshBasicMaterial({ color: bt[0] }); m.color.convertLinearToSRGB(); m.toneMapped = false; m.userData = { asli: 1 }; this.b = new T.InstancedMesh(new T.IcosahedronGeometry(1, 1), m, bt[1]); this.b.frustumCulled = false; this.b.castShadow = false; G.add(this.b); this.o = new T.Object3D(); } }
  /** ruas [[A, B, r]...] di ruang tokoh; mo momen; lag(umur) = [dx, dy] ketinggalan gerak badan. */
  atur(t, ruas, hd, mo, lag) { WK.value = t; const a = this.a, kt = .34 + .66 * mo, bs = 1 + .10 * this.nb, V = (x, y, z) => new T.Vector3(x, y, z), pj = ruas.map(([p, q, r]) => p.distanceTo(q) + r * 1.6), jm = pj.reduce((x, y) => x + y, 0), titik = (s) => { let x = ac(s) * jm, i = 0; while (i < ruas.length - 1 && x > pj[i]) x -= pj[i++]; const [p, q, r] = ruas[i], w = ac(s + 1.3), th = ac(s + 2.7) * TAU, c = p.clone().lerp(q, w); return [c.add(V(cos(th) * r, (ac(s + 5) - .5) * r, sin(th) * r)), cos(th), sin(th)]; }, L = (u) => (lag ? lag(u) : [0, 0]), hk = ruas[1][0], vx = sin(hd), vz = cos(hd), mundur = (p) => { const d = Math.hypot(p.x - hk.x, (p.y - hk.y) * .8, p.z - hk.z), k = 7 + 30 * (1 - hal(18, 44, d)); p.x -= vx * k; p.z -= vz * k; return p; },
      // evolusi 3: hampir semua asap pindah ke balik badan supaya busana terbaca; sisanya lewat tipis di depan
      balik = (p, s) => { if (this.nb < 3) return 1; const e = (p.x - hk.x) * vx + (p.z - hk.z) * vz, m = -14 - 16 * ac(s + 11); if (e < m) return 1; const l = Math.abs((p.x - hk.x) * vz - (p.z - hk.z) * vx), d = hal(16, 46, l); if (ac(s + 9) < .16) return .22 + .5 * d; p.x -= vx * (e - m); p.z -= vz * (e - m); return 1; };
    if (this.k) { const q = a.asap, K = this.k; K.mulai(); for (let i = 0; i < q.n; i++) { const Tp = q.T * (.75 + .5 * ac(i + 40)), x = t / Tp + ac(i * 3.7), c = floor(x), u = x - c, s = i * 17.3 + (c % 97) * 5.1; let [p, dx, dz] = titik(s); if (q.y0 && p.y < q.y0) p.y += q.y0 * .6; if (q.y1) p.y = p.y * .25 + 4; const e = 1 - (1 - u) ** 2, g = L(u * .30); if (q.pusar) { const an = ac(s) * TAU + t * 2.6, R = 26 + 22 * u; p = V(ruas[0][0].x + cos(an) * R, 14 + 150 * ac(s + 4) + 20 * u, sin(an) * R); } p.x += (dx * q.sebar * e) + g[0] * 1.4 * u + 4 * sin(t * 1.3 + i) * u; p.y += q.naik * u * (.6 + .5 * mo) + g[1] * u; p.z += dz * q.sebar * e; p.y = max(5, p.y); mundur(p); const da = balik(p, s); K.tambah(p, q.z * bs * (.55 + .85 * e) * (.8 + .4 * ac(s + 8)), .10 + .88 * u, i % 6, q.al * kt * hal(0, .14, u) * (1 - hal(.45, 1, u)) * da, (ac(s + 6) - .5) * .9 + (u - .5) * .3, this.kw[0], this.kw[1], (q.me || 0) * (.4 + mo)); } K.selesai(hd); }
    if (this.f) { const q = a.api, K = this.f; K.mulai(); for (let i = 0; i < q.n; i++) { const Tp = .9 + .5 * ac(i + 20), x = t / Tp + ac(i * 5.1), c = floor(x), u = x - c, s = i * 13.7 + (c % 89) * 3.3, [p, dx, dz] = titik(s), g = L(.16), k = hal(0, .22, u) * (1 - hal(.6, 1, u)); p.x += dx * 2; p.z += dz * 2; const z = q.z * bs * (.55 + .7 * ac(s + 3)) * (.62 + .75 * mo); p.y = max(1, p.y - z * .10); K.tambah(mundur(p), z, (t * .92 + ac(i)) % 1, i % 8, q.al * k * (.42 + .58 * mo), -g[0] * .035 + (ac(s + 4) - .5) * .28, this.fw, [q.so * (.3 + .7 * mo), 0, 0], q.inti, .5); } if (q.telapak && ruas[3]) { const [e, h] = ruas[3], k = hal(2, 16, h.y - e.y) * hal(.1, .5, mo); if (k > .02) for (let i = 0; i < 4; i++) K.tambah(V(h.x + (i - 1.5) * 1.6, h.y + 2 - i % 2, h.z + (i % 2 - .5) * 3), (24 + 8 * (i % 3)) * (.5 + .5 * k), (t * .95 + i * .27) % 1, i * 2 + 1, k, (i - 1.5) * .07, this.fw, [.3, 0, 0], q.inti, .5); } K.selesai(hd); }
    if (this.d) { const [N, , z, mn] = a.daun, H = ruas[0][0]; this.d.atur(t, (i) => { const Tp = 3.2 + 2.2 * ac(i + 2), x = t / Tp + ac(i * 2.3), c = floor(x), u = x - c, s = i * 9.1 + (c % 83) * 4.7, an = ac(s) * TAU + (1.5 + 1.6 * mo) * u * TAU * .55 * mn + t * .25, R = 24 + 34 * ac(s + 1) + 14 * sin(u * 5 + i), y = mn > .8 ? 12 + 165 * u : 182 - 172 * u, g = L(.2), ya = i / N < .14 + .86 * mo ? 1 : 0; return [V(H.x + cos(an) * R + 5 * sin(t * 2.2 + i) + g[0], max(2, y + 5 * sin(t * 3.1 + i * 2)), sin(an) * R), ya * z * (.65 + .6 * ac(i + 7)) * hal(0, .08, u) * (1 - hal(.93, 1, u)), 2.2 + 2 * mo]; }); }
    if (this.b) { const o = this.o, N = this.b.count; for (let i = 0; i < N; i++) { const Tp = 1 + ac(i + 1), x = t / Tp + ac(i * 4.1), c = floor(x), u = x - c, s = i * 7.9 + (c % 71) * 2.9, [p, dx, dz] = titik(s); if (a.bara) { p.x += dx * 16 * u + 6 * sin(t * 6 + i) * u; p.y += 90 * u; p.z += dz * 16 * u; } else { p.x += dx * 18; p.z += dz * 18; p.y += 14 * u; } o.position.copy(p); o.scale.setScalar(max(.0001, (a.bara ? .62 * (1 - u) : .5 * sin(PI * u) ** 3) * (.6 + .8 * ac(s)) * (.25 + .75 * mo))); o.updateMatrix(); this.b.setMatrixAt(i, o.matrix); } this.b.instanceMatrix.needsUpdate = true; } }
}

// ---------- API di kanvas 2D: bingkai simulasi yang sama, sudah diwarnai ----------
const lembar = new Map(); const warnai = (w) => { if (lembar.has(w)) return lembar.get(w); const i = TP.image, q = document.createElement('canvas'); q.width = i.width; q.height = i.height; const c = q.getContext('2d', { willReadFrequently: true }); c.drawImage(i, 0, 0); const D = c.getImageData(0, 0, q.width, q.height), d = D.data, W = rgb(w), P = [1, .82, .46]; for (let k = 0; k < d.length; k += 4) { const e = d[k] / 255, a = min(1, e * 1.35), h2 = hal(.42, 1.05, e) * .9, g = min(1.25, .35 + e * 2.1); for (let j = 0; j < 3; j++) d[k + j] = min(255, 255 * (W[j] * g + P[j] * h2)); d[k + 3] = 255 * a; } c.putImageData(D, 0, 0); lembar.set(w, q); return q; };
/** Lukis nyala setinggi h dengan pangkal di (x, y); kanvas bersumbu y ke atas. v ragam 0..3. */
export const apiKanvas = (z, x, y, h, t, a = 1, v = 0, w = '#ff5a10', lebar = .5) => { const q = warnai(w), n = floor(((t * .92 + v * .29) % 1) * 32), X = (v & 1) * 768 + (n % 8) * 96, Y = floor(n / 8) * 192, l = h * lebar; z.save(); z.globalAlpha *= max(0, min(1, a)); z.translate(x, y + h * .97); z.scale(v & 2 ? -1 : 1, -1); z.drawImage(q, X + 1, Y + 1, 94, 190, -l / 2, 0, l, h); z.restore(); };
