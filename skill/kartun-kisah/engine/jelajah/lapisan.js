// Lapisan sinematik: tekstur dan peta normal buatan, animasi sprite (flipbook), lukisan latar yang diproyeksikan
// dari kamera ke bukit 3D, dan lapisan dekat lensa untuk parallax. Semua dibangkitkan dari benih, jadi selalu sama.
import * as T from '../lib/three.module.js'; import { acak, TAU } from '../dunia/rupa.js';
const { sin, cos, PI, max, min, abs, floor, hypot, sqrt, pow } = Math;

// ---------- TEKSTUR + PETA NORMAL ----------
// keluaran: rg = kemiringan normal (tangen), b = corak terang gelap
const petaTinggi = (N, tinggi, warna) => { const H = new Float32Array(N * N), D = new Uint8Array(N * N * 4); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) H[y * N + x] = tinggi(x / N, y / N);
  const h = (x, y) => H[((y + N) % N) * N + (x + N) % N], J = (v) => max(0, min(255, v * 255 | 0));
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const dx = (h(x + 1, y) - h(x - 1, y)) * N / 90, dy = (h(x, y + 1) - h(x, y - 1)) * N / 90, l = hypot(dx, dy, 1), i = (y * N + x) * 4; D[i] = J(.5 - .5 * dx / l); D[i + 1] = J(.5 - .5 * dy / l); D[i + 2] = J(warna(x / N, y / N, H[y * N + x])); D[i + 3] = 255; }
  const t = new T.DataTexture(D, N, N); t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t; };
/** Derau berulang tanpa sambungan. */
const derau = (benih, sel) => { const r = acak(benih), G = Array.from({ length: sel * sel }, () => r()), g = (x, y) => G[((y % sel + sel) % sel) * sel + (x % sel + sel) % sel];
  return (u, v) => { const x = u * sel, y = v * sel, i = floor(x), j = floor(y), a = x - i, b = y - j, s = a * a * (3 - 2 * a), t = b * b * (3 - 2 * b); return (g(i, j) * (1 - s) + g(i + 1, j) * s) * (1 - t) + (g(i, j + 1) * (1 - s) + g(i + 1, j + 1) * s) * t; }; };
export const tekstur = () => { const a = derau(11, 8), b = derau(12, 24), c = derau(13, 64), d = derau(14, 6);
  const fbm = (u, v) => .5 * a(u, v) + .3 * b(u, v) + .2 * c(u, v);
  const batu = petaTinggi(512, (u, v) => { const n = fbm(u, v), retak = 1 - min(1, abs(d(u + .08 * b(u, v), v + .08 * b(v, u)) - .5) * 28); return n * .9 - retak * .45 + .12 * c(u * 2, v * 2); }, (u, v, h) => .5 + (h - .45) * .55);
  const kayu = petaTinggi(512, (u, v) => { const g = sin((u * 22 + 2.4 * a(u, v * .35) + .7 * b(u, v * .2)) * TAU), serat = pow(abs(g), .35); return serat * .5 + .18 * c(u * 3, v * .25); }, (u, v, h) => .5 + (h - .42) * .5);
  const tanah = petaTinggi(512, (u, v) => .55 * fbm(u * 2, v * 2) + .45 * max(0, b(u * 2, v * 2) - .55) * 2.2 + .15 * c(u * 2, v * 2), (u, v, h) => .5 + (h - .4) * .45);
  return { batu, kayu, tanah }; };

// ---------- ANIMASI SPRITE ----------
const KOTAK = 4, PX = 128;
const lembar = (gambar) => { const cv = document.createElement('canvas'); cv.width = cv.height = KOTAK * PX; const x = cv.getContext('2d'); for (let i = 0; i < KOTAK * KOTAK; i++) { x.save(); x.translate((i % KOTAK) * PX + PX / 2, floor(i / KOTAK) * PX + PX / 2); gambar(x, i / (KOTAK * KOTAK), i); x.restore(); } const t = new T.CanvasTexture(cv); t.flipY = false; t.premultiplyAlpha = true; return t; };
const bulat = (x, cx, cy, r, w0, w1) => { const g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, w0); g.addColorStop(1, w1); x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r, 0, TAU); x.fill(); };
const LEMBAR = {
  // bara: titik api naik yang berdenyut dan berekor
  bara: (x, f) => { const k = .65 + .35 * sin(f * TAU * 2); bulat(x, 0, 6, 34 * k, 'rgba(255,150,50,.55)', 'rgba(255,80,10,0)'); x.fillStyle = '#ffe9a8'; x.beginPath(); x.ellipse(2.5 * sin(f * TAU), 0, 5 * k, 13 * k, .25 * sin(f * TAU), 0, TAU); x.fill(); },
  // kunang-kunang: sayap mengepak, ekor menyala
  kunang: (x, f, i) => { const s = i % 2 ? 1 : .35, k = .55 + .45 * sin(f * TAU); bulat(x, 0, 8, 44 * k + 8, 'rgba(210,255,120,.6)', 'rgba(170,255,60,0)'); x.fillStyle = 'rgba(230,240,255,.5)'; for (const a of [-1, 1]) { x.beginPath(); x.ellipse(a * 11, -8, 12, 5 * s + 1, a * -.6, 0, TAU); x.fill(); } bulat(x, 0, 6, 9, '#fbffd0', 'rgba(220,255,100,.2)'); },
  // percikan benturan: bintang garis yang mekar lalu pecah
  percik: (x, f) => { const r = 8 + 52 * sqrt(f), al = 1 - f * f; x.lineCap = 'round'; const q = acak(5); for (let i = 0; i < 14; i++) { const a = q() * TAU, p = .6 + .4 * q(); x.strokeStyle = `rgba(255,${210 + 40 * q() | 0},${120 + 100 * q() | 0},${al})`; x.lineWidth = 1 + 4 * (1 - f) * q(); x.beginPath(); x.moveTo(cos(a) * r * p * (.25 + .7 * f), sin(a) * r * p * (.25 + .7 * f)); x.lineTo(cos(a) * r * p, sin(a) * r * p); x.stroke(); } if (f < .35) bulat(x, 0, 0, 30 * (1 - f), 'rgba(255,255,255,.9)', 'rgba(255,220,140,0)'); },
  // daun gugur: berputar dan membalik
  daun: (x, f) => { x.rotate(f * TAU); x.scale(1, .18 + .82 * abs(cos(f * TAU * 2))); x.fillStyle = '#7d8a2c'; x.beginPath(); x.moveTo(-46, 0); x.quadraticCurveTo(0, -30, 46, 0); x.quadraticCurveTo(0, 30, -46, 0); x.fill(); x.strokeStyle = '#c3b85a'; x.lineWidth = 3; x.beginPath(); x.moveTo(-46, 0); x.lineTo(40, 0); x.stroke(); },
  // debu pijakan: gumpalan yang mengembang lalu buyar
  debu: (x, f, i) => { const q = acak(21); for (let j = 0; j < 9; j++) { const a = q() * TAU, d = 8 + 34 * f * q(); bulat(x, cos(a) * d, sin(a) * d * .6, 14 + 14 * f * q(), `rgba(190,170,140,${.34 * (1 - f)})`, 'rgba(190,170,140,0)'); } },
};
const sudahLembar = {};
/** jenis, pusat (dunia), luas sebar, jumlah, ukuran (m), laju naik (m/s), kecepatan bingkai, jendela waktu; sekali = putar satu kali lalu hilang. */
export const sprite = ({ jenis = 'bara', di = [0, 1, 0], luas = [1, .5, 1], n = 16, ukur = .14, laju = [0, .25, 0], fps = 14, mulai = -1e3, henti = 1e9, sekali = false, goyang = .12, benih = 1, alfa = 1 } = {}) => {
  const peta = (sudahLembar[jenis] ??= lembar(LEMBAR[jenis])), terang = jenis === 'bara' || jenis === 'kunang' || jenis === 'percik';
  const g = new T.InstancedBufferGeometry(), r = acak(benih * 271 + 3); g.setAttribute('position', new T.Float32BufferAttribute([-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  const a0 = new Float32Array(n * 4), a1 = new Float32Array(n * 4); for (let i = 0; i < n; i++) { a0.set([(r() - .5) * 2 * luas[0], (r() - .5) * 2 * luas[1], (r() - .5) * 2 * luas[2], r()], i * 4); a1.set([.65 + .7 * r(), r() * 16, r() * TAU, r()], i * 4); }
  g.setAttribute('a0', new T.InstancedBufferAttribute(a0, 4)); g.setAttribute('a1', new T.InstancedBufferAttribute(a1, 4)); g.instanceCount = n;
  const u = { peta: { value: peta }, t: { value: 0 }, pusat: { value: new T.Vector3(...di) }, lj: { value: new T.Vector3(...laju) }, p: { value: new T.Vector4(ukur, fps, mulai, henti) }, q: { value: new T.Vector4(goyang, sekali ? 1 : 0, luas[1], alfa) } };
  const m = new T.Mesh(g, new T.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: terang ? T.OneFactor : T.OneMinusSrcAlphaFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor,
    vertexShader: `attribute vec4 a0, a1; uniform float t; uniform vec3 pusat, lj; uniform vec4 p, q; varying vec2 vu; varying float al;
void main(){ float w = t - max(p.z, -900.) , um = 2.2 + 1.8 * a0.w, k = fract(t / um + a0.w);
  vec3 P = pusat + a0.xyz; float f; al = 1.;
  if (q.y > .5) { float x = (t - p.z) * p.y - a0.w * 3.; f = floor(clamp(x, 0., 15.)); al = step(0., x) * step(x, 16.); P += lj * max(0., t - p.z); }
  else { P += lj * (k - .5) * um; P.x += q.x * sin(t * 1.3 + a1.z); P.y += q.x * .6 * sin(t * 1.7 + a1.z * 2.); P.z += q.x * cos(t * 1.1 + a1.z); f = mod(floor(t * p.y * (.7 + .6 * a1.w) + a1.y), 16.); al = smoothstep(0., .18, k) * (1. - smoothstep(.75, 1., k)); al *= step(p.z, t) * step(t, p.w); }
  vec4 mv = viewMatrix * vec4(P, 1.); mv.xy += position.xy * p.x * a1.x; al *= smoothstep(.5, 1.4, -mv.z);
  vu = (vec2(mod(f, 4.), floor(f / 4.)) + vec2(position.x + .5, .5 - position.y) * .98 + .01) / 4.; al *= q.w; gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform sampler2D peta; varying vec2 vu; varying float al; void main(){ vec4 c = texture2D(peta, vu); c.rgb = pow(c.rgb, vec3(2.2)) * ${terang ? '3.2' : '.75'}; c *= al; if (c.a < .004) discard; gl_FragColor = c; }` }));
  m.frustumCulled = false; m.renderOrder = 19; m.userData.atur = (t) => { u.t.value = t; }; return m; };

// ---------- LUKISAN LATAR DIPROYEKSIKAN ----------
const lukisan = (warna) => { const W = 2048, H = 1024, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d'), r = acak(77);
  const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, warna[0]); g.addColorStop(1, warna[1]); x.fillStyle = g; x.fillRect(0, 0, W, H);
  for (let i = 0; i < 2600; i++) { const cx = r() * W, cy = r() * H, p = 20 + 90 * r(); x.strokeStyle = r() < .5 ? `rgba(255,255,255,${.03 + .05 * r()})` : `rgba(0,0,0,${.04 + .08 * r()})`; x.lineWidth = 2 + 12 * r(); x.lineCap = 'round'; x.beginPath(); x.moveTo(cx, cy); x.quadraticCurveTo(cx + p * .5, cy - 14 * r(), cx + p, cy + 20 * (r() - .5)); x.stroke(); }
  for (let i = 0; i < 5200; i++) { const cx = r() * W, cy = r() * H, t = 5 + 11 * r(); x.fillStyle = `rgba(10,24,22,${.09 + .13 * r()})`; x.beginPath(); x.beginPath(); x.ellipse(cx, cy, t * .9, t * .55, 0, 0, TAU); x.fill(); }
  const t = new T.CanvasTexture(cv); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.MirroredRepeatWrapping; return t; };
const PALET = { pagi: ['#7d9aa6', '#35524a'], siang: ['#8fb4cc', '#3f6a52'], senja: ['#7d5a6a', '#2e2638'], malam: ['#2c3f6e', '#0e1830'], merah: ['#7e2c2a', '#1c0a12'] };
/** Dua lapis punggung bukit 3D di kejauhan. Lukisannya diproyeksikan dari posisi kamera awal bidikan (matte painting projection). */
export const latarProyeksi = (kam0, jam, alas = 0) => { const grup = new T.Group(), P = new T.PerspectiveCamera(100, 1, 1, 4000); P.position.copy(kam0.p); P.lookAt(kam0.ke.x, kam0.p.y, kam0.ke.z); P.updateMatrixWorld(); const M = new T.Matrix4().multiplyMatrices(P.projectionMatrix, P.matrixWorldInverse), peta = lukisan(PALET[jam] || PALET.siang);
  [[230, 9, 17, .10, 5], [330, 20, 30, .30, 9]].forEach(([R, dasar, naik, kabut, benih]) => { const n = 260, a = derau(benih, 14), b = derau(benih + 1, 48), pos = [], idx = [];
    for (let i = 0; i <= n; i++) { const u = i / n, th = u * TAU, h = dasar + naik * pow(a(u, .2), 1.6) + 4 * b(u, .6) + 2 * b(u * 3 % 1, .2); for (const [y, rr] of [[-12, R - 26], [h * .55, R - 8 + 14 * b(u, .1)], [h, R]]) pos.push(kam0.p.x + sin(th) * rr, alas + y, kam0.p.z + cos(th) * rr); if (i < n) for (let j = 0; j < 2; j++) { const k = i * 3 + j; idx.push(k, k + 3, k + 1, k + 1, k + 3, k + 4); } }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
    const m = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { peta: { value: peta }, proy: { value: M }, kabutW: { value: new T.Color() }, kabut: { value: kabut }, alas: { value: alas } },
      vertexShader: 'uniform mat4 proy; varying vec4 vq; varying vec3 vw; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vw = w.xyz; vq = proy * w; gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: 'uniform sampler2D peta; uniform vec3 kabutW; uniform float kabut, alas; varying vec4 vq; varying vec3 vw; void main(){ vec2 q = vq.w > 0. ? vq.xy / vq.w * .5 + .5 : vec2(atan(vw.x, vw.z) * .6, vw.y * .012); vec3 c = texture2D(peta, q * vec2(1.6, 1.9)).rgb; float k = clamp(kabut + .22 * (1. - smoothstep(alas, alas + 14., vw.y)), 0., .7); gl_FragColor = vec4(mix(c, kabutW * .72, k), 1.); }' }));
    m.frustumCulled = false; m.userData.kabut = (c) => m.material.uniforms.kabutW.value.copy(c); grup.add(m); });
  return grup; };

// ---------- LAPISAN DEKAT LENSA (PARALLAX) ----------
let LD = null;
const ranting = () => (LD ??= (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 512; const x = cv.getContext('2d'), r = acak(31); x.strokeStyle = '#1c140e'; x.lineCap = 'round'; x.lineWidth = 16; x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(170, 60, 330, 190); x.stroke();
  for (let i = 0; i < 90; i++) { const u = r(), cx = 330 * u + (r() - .5) * 120, cy = 190 * u * u + 40 * u + (r() - .5) * 110 + 10; x.save(); x.translate(cx, cy); x.rotate(r() * TAU); x.fillStyle = `rgb(${18 + 30 * r() | 0},${34 + 44 * r() | 0},${22 + 20 * r() | 0})`; x.beginPath(); x.moveTo(-26, 0); x.quadraticCurveTo(0, -14, 26, 0); x.quadraticCurveTo(0, 14, -26, 0); x.fill(); x.restore(); }
  const t = new T.CanvasTexture(cv); t.colorSpace = T.SRGBColorSpace; return t; })());
/** Dua ranting di sudut atas, dipasang di dunia pada jarak dekat dari kamera tengah bidikan, sehingga bergeser lebih cepat daripada latar. */
export const lapisDekat = (cam, { jarak = 2.2, gelap = .55 } = {}) => { const grup = new T.Group(), h = 2 * jarak * Math.tan(cam.fov * PI / 360), w = h * cam.aspect;
  for (const s of [-1, 1]) { const m = new T.Mesh(new T.PlaneGeometry(w * .72, w * .72), new T.MeshBasicMaterial({ map: ranting(), transparent: true, depthWrite: true, alphaTest: .3, side: T.DoubleSide, fog: false, color: new T.Color(gelap, gelap, gelap), blending: T.CustomBlending, blendSrc: T.SrcAlphaFactor, blendDst: T.OneMinusSrcAlphaFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor }));
    m.position.set(s * w * (s < 0 ? .40 : .46), h * (s < 0 ? .37 : .44), -jarak * (s < 0 ? 1 : 1.25)).applyQuaternion(cam.quaternion).add(cam.position); m.quaternion.copy(cam.quaternion); m.scale.x = -s; m.renderOrder = 17; grup.add(m); }
  return grup; };
