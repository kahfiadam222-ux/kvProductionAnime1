// Bahan three.js untuk penjelajah: pola permukaan prosedural dari dunia/bahan.js disuntikkan ke MeshStandardMaterial,
// sehingga bayangan, pantulan langit, dan kabut bawaan three.js tetap dipakai.
import { PH_TEKSTUR } from '../model/polyhaven/daftar.js';
import * as T from '../lib/three.module.js';
import { BISING, SUMBER } from '../dunia/bahan.js';
const F = SUMBER.benda[1], RINCI = F.slice(F.indexOf('float pudar('), F.indexOf('float bayangK('));
/** Nilai bersama semua bahan. malam 0..1; detail = jarak (m) pola halus digambar; tutup = salju/lumut di sisi atas. */
/** Relief permukaan dari Poly Haven: satu lapis per jenis bahan (rg = arah permukaan, b = terang gelap). Pasang atau ganti lewat scripts/polyhaven.py tekstur. */
const LAPIS = ['tebing', 'balok', 'bata', 'papan', 'kulit', 'genteng', 'ijuk', 'plester', 'tanah', 'rumput', 'pasir', 'salju'];
const PH = await (async () => { const n = 512, D = new Uint8Array(n * n * 4 * LAPIS.length); for (let i = 0; i < D.length; i += 4) { D[i] = D[i + 1] = D[i + 2] = 128; D[i + 3] = 255; } const c = new OffscreenCanvas(n, n).getContext('2d', { willReadFrequently: true });
  await Promise.all(LAPIS.map(async (k, l) => { if (!PH_TEKSTUR[k]) return; const r = await fetch(new URL(`../model/polyhaven/${k}.jpg`, import.meta.url)).catch(() => null); if (!r?.ok) return; const b = await createImageBitmap(await r.blob(), { colorSpaceConversion: 'none' }); c.drawImage(b, 0, 0, n, n); D.set(c.getImageData(0, 0, n, n).data, l * n * n * 4); }));
  const t = new T.DataArrayTexture(D, n, n, LAPIS.length); t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t; })();
export const U = { tkPH: { value: PH }, waktu: { value: 0 }, malam: { value: 0 }, detail: { value: 120 }, tutup: { value: new T.Vector4(1, 1, 1, 0) }, alir: { value: null }, alirK: { value: new T.Vector4(0, 0, 0, 0) }, pantulP: { value: null }, pantulM: { value: new T.Matrix4() }, pantulK: { value: new T.Vector2() }, gradK: { value: new T.Vector4(0, 1, 0, 0) }, gBay: { value: new T.Vector3() }, gTen: { value: new T.Vector3() }, gTer: { value: new T.Vector3() }, gK: { value: new T.Vector4(1, 1, .2, 1) }, gH: { value: 0 } };
const VK = `attribute vec3 warna; attribute vec4 sifat; attribute float pola; varying vec3 vP, vNd, vWn; varying vec4 vSf; varying vec2 vUu; varying float vA, vLy; flat varying float vPl; uniform float waktu;\n`;
const VP = `#include <project_vertex>
  vec4 wq = vec4(transformed, 1.); vec3 nq = objectNormal; vA = 0.; vLy = 99.;
  #ifdef USE_INSTANCING
    wq = instanceMatrix * wq; nq = mat3(instanceMatrix) * nq; vA = fract(instanceMatrix[3].x * .137 + instanceMatrix[3].z * .291); vLy = transformed.y;
  #endif
  vP = (modelMatrix * wq).xyz; vNd = mat3(modelMatrix) * nq; vWn = warna; vSf = sifat; vUu = uv; vPl = pola;`;
const VB = `#include <begin_vertex>
  { float fz = waktu * 1.6 + position.x * .7 + position.z * .9;
  #ifdef USE_INSTANCING
    fz += instanceMatrix[3].x * .31 + instanceMatrix[3].z * .23;
  #endif
  transformed.x += sifat.w * .13 * sin(fz) * (.6 + .4 * sin(fz * .37)); transformed.z += sifat.w * .07 * cos(fz * .83); }`;
const CAIR = `
/** Zat cair: air, es, racun, lahar. e > 0 = menyala (lahar, logam cair). */
uniform sampler2D alir; uniform vec4 alirK;
void cair1(vec3 P, vec2 q, float bu, inout vec3 a, inout float r, inout float e, out vec3 n){
  if (e > 0.) { vec3 v = vor(q * .32 + f3(vec3(q * .3, 2.)) * 1.6), v2 = vor(q * 1.1 + 4.); float c = smoothstep(.02, .30, v.y - v.x) * (.55 + .45 * smoothstep(.0, .22, v2.y - v2.x)); float g = 1. - c * smoothstep(.30, .55, f3(vec3(q * .16, 7.)) + .12); vec3 ap = a; a = mix(ap * .06 + .008, ap, g); a = mix(a, vec3(1., .42, .07), smoothstep(.62, 1., g) * .6); e *= .05 + .62 * g * g; r = .8; n = normalize(vec3((v.x - .4) * .3, 1., (v2.x - .4) * .2)); return; }
  float d = length(P - cameraPosition), s = clamp(34. / d, .05, 1.); vec2 g = vec2(n3(vec3(q * vec2(1.1, .7), waktu * .5)) - .5, n3(vec3(q * vec2(.8, 1.3) + 9., waktu * .6)) - .5) + .5 * vec2(n3(vec3(q * 3.1, waktu * .9)) - .5, n3(vec3(q * 3.7 + 5., waktu * .8)) - .5);
  n = normalize(vec3(g.x * .34 * s, 1., g.y * .34 * s)); float b = smoothstep(.70, .84, f3(vec3(q * vec2(.9, .35), waktu * .15))); b = max(b * .35, bu * smoothstep(.34, .66, n3(vec3(q * 2.3, 3.)) * .6 + n3(vec3(q * 5.9, 6.)) * .4)); a = mix(a * (.75 + .5 * n3(vec3(q * .2, 1.))), vec3(.9, .97, 1.), b * .62); r = mix(.06, .5, b); }
/** Flow map: arah arus dibaca dari tekstur, dua fase digeser bergantian supaya riak ikut membelok tanpa meregang. */
void cair(vec3 P, vec2 u, float laju, inout vec3 a, inout float r, inout float e, out vec3 n){ vec3 f = vec3(0., .5, 0.); if (alirK.z > 0.) { vec2 k = (P.xz - alirK.xy) / alirK.zw; if (k.x > 0. && k.x < 1. && k.y > 0. && k.y < 1.) { f = texture2D(alir, k).rgb; f.xy = f.xy * 2. - 1.; } }
  const float M = 3.2; float t = waktu / M, p0 = fract(t), p1 = fract(t + .5), w = abs(p0 - .5) * 2., v = 1.5 + laju * 1.6; vec3 a1 = a, n1; float r1 = r, e1 = e; cair1(P, P.xz - f.xy * v * M * (p0 - .5), f.z, a, r, e, n); cair1(P, P.xz - f.xy * v * M * (p1 - .5) + 37.3, f.z, a1, r1, e1, n1); a = mix(a, a1, w); r = mix(r, r1, w); e = mix(e, e1, w); n = normalize(mix(n, n1, w)); }
`;
const FM = (tanah) => `
  vec3 Nd = normalize(vNd); if (!gl_FrontFacing) Nd = -Nd; vec3 wA = vWn, nC = vec3(0.); float rR = vSf.x, rM = max(vSf.y, 0.), rE = vSf.z, rH = 0., rT = 0., jrk = length(vViewPosition); int kP = int(vPl + .5); float lampu = 1.;
  ${tanah ? `vec2 up = vP.xz / luasP + .5; if (up.x > 0. && up.x < 1. && up.y > 0. && up.y < 1.) { vec4 pt = texture2D(petaP, up); float g = (n3(vec3(vP.xz * 1.3, 3.)) - .5) * .5 + (n3(vec3(vP.xz * 5., 8.)) - .5) * .18; if (pt.g + g * .3 > .5) { kP = int(polaP.y); wA = warnaG; float ar = length(vP.xz), at = atan(vP.z, vP.x); float ci = step(abs(ar - 9.6), .26) + step(abs(ar - 13.4), .16) + step(abs(ar - 22.6), .55); float jr = step(ar, 9.4) * step(abs(fract(at / 6.2831853 * 12.) - .5), .5 * .34 / max(ar, .4) * 1.9) * step(1.6, ar) + step(abs(ar - 1.6), .14); wA *= mix(1., .56, clamp(ci + jr, 0., 1.)); if (ar < 9.4) wA = mix(wA, wA * vec3(1.10, 1.03, .94), .8); float am = n3(vec3(vP.xz * .22, 5.)) * .6 + n3(vec3(vP.xz * .9, 2.)) * .4; wA *= .74 + .52 * am; wA = mix(wA, wA * vec3(.62, .78, .50), smoothstep(.60, .80, n3(vec3(vP.xz * .45, 11.))) * smoothstep(10., 22., ar) * .75); } else if (pt.r + g > .5) { kP = int(polaP.x); wA = warnaJ * (.80 + .40 * n3(vec3(vP.xz * .35, 4.))); wA *= mix(.80, 1., smoothstep(.5, .95, pt.r)); } else if (pt.r > .04) wA = mix(wA, warnaJ * .72, smoothstep(.04, .5, pt.r + g * .6) * .8); else if (pt.b > .3) { float l = abs(fract((vP.x * .8 + vP.z * .6) * .55) - .5); wA = mix(warnaL * .55, warnaL * (pt.b > .7 ? vec3(1.25, 1.05, .6) : vec3(1.)), smoothstep(.10, .26, l)); kP = 16; } }` : ''}
  if (kP == 15) { cair(vP, vUu, vSf.y, wA, rR, rE, nC); rM = 0.; }
  else if (kP == 24) { float s = vUu.y - waktu * (rE > 0. ? .35 : 1.5); float g = n3(vec3(vUu.x * 2.6, s * .30, 1.)) * .6 + n3(vec3(vUu.x * 9., s * .9, 5.)) * .4; if (rE > 0.) { wA = mix(vec3(.16, .012, .003), vec3(1., .30, .035), smoothstep(.30, .74, g)); rE *= .16 + .45 * g * g; } else { wA = mix(wA, vec3(.93, .98, 1.), smoothstep(.34, .70, g)); rR = .4; rE = 0.; } }
  else { float k = 1. - smoothstep(detail * .6, detail, jrk); if (k > .01 || kP == 14 || kP == 21) { vec3 w0 = wA; float r0 = rR, h0 = 0.; rinci(kP, vUu, vP, Nd, wA, rR, rM, rE, rH, rT); if (kP != 14 && kP != 21) { wA = mix(w0 * (.74 + .4 * n3(vP * .21)), wA, k); rR = mix(r0, rR, k); rH *= k; } } else { wA *= .74 + .4 * n3(vP * .21); if (kP == 6) rT = .6; }
    if (kP != 14) lampu = mix(.16, 1.25, malam);
    if (vLy < 90. && vSf.y > -.5 && vSf.z <= 0. && kP != 6 && kP != 14) { float tg = 1. - abs(Nd.y), bs1 = n3(vec3(vP.x * 2.1 + vP.z * 1.7, vP.y * 1.3, 3.)), lt = n3(vec3(vP.x * 4.3 + vP.z * 4.1, vP.y * .28, 8.)); wA *= 1. - tg * .42 * smoothstep(1.15, 0., vLy + bs1 * .7); wA *= 1. - tg * .22 * smoothstep(.52, .80, lt); wA *= .90 + .20 * n3(vP * .8); rR = mix(rR, .95, tg * .3 * smoothstep(1., 0., vLy)); }
    if (kP == 6 && k > .01) { vec3 q3 = vP * 2.3; vec3 v6 = vor(vec2(q3.x + q3.z * .73, q3.y + q3.z * .41)); wA *= mix(1., .66 + .62 * smoothstep(.55, .05, v6.x), .8 * k); rH += (1. - v6.x) * .035 * k; }
    if (tutup.a > 0. && vSf.y > -.5 && vSf.z <= 0. && kP != 16 && kP != 13 && kP != 9 && kP != 17) { float q = smoothstep(.98 - tutup.a * .85, 1.16 - tutup.a * .85, Nd.y * .62 + n3(vP * 1.3 + 5.) * .5 + .12); wA = mix(wA, tutup.rgb * (.8 + .3 * n3(vP * 3.7)), q); rR = mix(rR, .9, q); } }
  // texture mapping + normal mapping: batu, kayu, tanah dipetakan menurut sisi yang dihadapi
  vec3 nTk = vec3(0.);
  { int lp = kP == 1 || kP == 14 || kP == 23 ? 0 : kP == 3 || kP == 8 || kP == 25 ? 1 : kP == 2 ? 2 : kP == 4 ? 3 : kP == 5 ? 4 : kP == 7 ? 5 : kP == 18 ? 6 : kP == 0 || kP == 19 ? 7 : kP == 13 ? 8 : kP == 16 ? 9 : kP == 12 ? 10 : kP == 20 ? 11 : -1;
    if (lp >= 0 && rE <= 0. && rM < .5) { vec3 aN = abs(Nd); vec2 q; vec3 tx, ty; if (aN.y > .6) { q = vP.xz; tx = vec3(1., 0., 0.); ty = vec3(0., 0., 1.); } else if (aN.x > aN.z) { q = vP.zy; tx = vec3(0., 0., 1.); ty = vec3(0., 1., 0.); } else { q = vP.xy; tx = vec3(1., 0., 0.); ty = vec3(0., 1., 0.); }
      float sk = lp == 0 ? .30 : lp == 1 ? .42 : lp == 3 ? .80 : lp == 4 ? .75 : lp == 6 ? .60 : lp == 7 ? .55 : lp >= 8 ? .38 : .60, kuat = lp == 0 ? 1.15 : lp == 7 ? .40 : lp == 8 || lp == 1 ? .85 : lp == 9 ? .70 : lp == 11 ? .55 : .95;
      if (lp == 3 && aN.y > .6) { q = q.yx; vec3 e = tx; tx = ty; ty = e; } vec3 s = texture(tkPH, vec3(q * sk, float(lp))).rgb; if (lp < 2 || lp > 7) { vec3 s2 = texture(tkPH, vec3(q.yx * sk * .27 + .37, float(lp))).rgb; s = mix(s, vec3(s.rg, s2.b), .45); }
      float k = 1. - smoothstep(45., 140., jrk); wA *= mix(1., .58 + .84 * s.b, k * kuat * .85); vec2 g = (s.rg * 2. - 1.) * kuat * k; if (lp == 0) { vec3 z = texture(tkPH, vec3(q * .045, 0.)).rgb, z2 = texture(tkPH, vec3(q.yx * .013 + .21, 0.)).rgb; float kj = 1. - smoothstep(500., 1100., jrk); wA *= mix(1., (.55 + .90 * z.b) * (.72 + .56 * z2.b), kj * .85); g += ((z.rg * 2. - 1.) * 1.1 + (z2.rg * 2. - 1.) * .8) * kj; } nTk = tx * g.x + ty * g.y; rR = clamp(rR + (.5 - s.b) * .35 * k, .05, 1.); } }
  diffuseColor.rgb = clamp(wA, 0., 1.);`;
const FN = `#include <normal_fragment_maps>
  normal = normalize(normal + mat3(viewMatrix) * nTk);
  if (kP == 15) normal = normalize((viewMatrix * vec4(nC, 0.)).xyz);
  else if (rH != 0.) { vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx); float dt = dot(sx, r1); vec3 g = sign(dt) * (dFdx(rH) * r1 + dFdy(rH) * r2); vec3 q = abs(dt) * normal - g; if (dot(q, q) > 1e-16) normal = normalize(mix(normal, normalize(q), .85)); }`;
export const bahan = (peta) => { const m = new T.MeshStandardMaterial({ side: T.DoubleSide, roughness: 1, metalness: 0 }); m.defines = { ...m.defines, USE_UV: '' };
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, U, peta || {});
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VK).replace('#include <begin_vertex>', VB).replace('#include <project_vertex>', VP);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vP, vNd, vWn; varying vec4 vSf; varying vec2 vUu; varying float vA, vLy; flat varying float vPl; uniform float waktu, malam, detail; uniform vec4 tutup; uniform highp sampler2DArray tkPH; uniform sampler2D pantulP; uniform mat4 pantulM; uniform vec2 pantulK;' + (peta ? 'uniform sampler2D petaP; uniform float luasP; uniform vec2 polaP; uniform vec3 warnaJ, warnaG, warnaL;' : '') + BISING + RINCI + CAIR)
      .replace('#include <map_fragment>', FM(peta)).replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(rR, .05, 1.);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = rM;')
      .replace('#include <opaque_fragment>', `if (!(dot(outgoingLight, vec3(1.)) >= 0.)) outgoingLight = wA * .25; outgoingLight = clamp(outgoingLight, 0., 60.); if (pantulK.x > .5 && rE <= 0. && (kP == 15 || kP == 9 || kP == 20) && vNd.y * vNd.y > .9 && abs(vP.y - pantulK.y) < .22) { vec4 pq = pantulM * vec4(vP, 1.); vec2 pu = pq.xy / pq.w; float pj = length(vViewPosition); if (kP == 15) pu += nC.xz * .085 * clamp(16. / pj, .18, 1.); else pu += (vec2(n3(vP * 2.1), n3(vP * 2.1 + 9.)) - .5) * .012; vec3 pr = texture2D(pantulP, clamp(pu, .002, .998)).rgb; float pf = 1. - clamp(dot(normal, normalize(vViewPosition)), 0., 1.); pf = kP == 15 ? .10 + .78 * pf * pf * pf : .06 + .5 * pf * pf * pf; outgoingLight = mix(outgoingLight, pr, pf * (1. - .8 * smoothstep(.1, .5, rR) * float(kP == 15))); }
#include <opaque_fragment>`).replace('#include <normal_fragment_maps>', FN).replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += wA * (rE * lampu + rT * .10 * (1. - malam));'); };
  m.customProgramCacheKey = () => (peta ? 'tanah' : 'benda'); return m; };

// ---------- LANGIT ----------
const c = (w) => new T.Color(w), aduk = (a, b, k) => c(a).lerp(c(b), k);
export const JAM = ['pagi', 'siang', 'senja', 'malam'];
/** Warna langit dan matahari untuk satu wilayah pada satu waktu. */
export const cuaca = (W, jam) => { const L = W.langit, M = W.matahari, o = { silau: c(L.silau), malam: 0, bintang: 0, aurora: W.aurora ? .5 : 0, kabut: W.kabut.warna, rapat: Math.min(.0019, W.kabut.rapat * .17) };
  if (jam === 'pagi') return { ...o, atas: aduk(L.atas, '#4f86c6', .5), tengah: aduk(L.tengah, '#e8c4b4', .55), bawah: aduk(L.bawah, '#ffe2bc', .6), kabut: aduk(o.kabut, '#ffdcc0', .5), rapat: o.rapat * 1.5, az: 72, alt: 17, sinar: aduk(M.warna, '#ffcf9c', .6), kuat: 3.0, lingkungan: .75, malam: .12, silau: c('#ffc890') };
  if (jam === 'senja') return { ...o, atas: aduk(L.atas, '#2f3a7a', .6), tengah: aduk(L.tengah, '#c46a78', .6), bawah: aduk(L.bawah, '#ff9c54', .75), kabut: aduk(o.kabut, '#e08a68', .6), az: 262, alt: 8.5, sinar: c('#ff9a56'), kuat: 3.2, lingkungan: .62, malam: .62, silau: c('#ff8a48') };
  if (jam === 'malam') return { ...o, atas: aduk(L.atas, '#040a1e', .86), tengah: aduk(L.tengah, '#0f2148', .84), bawah: aduk(L.bawah, '#263f6c', .82), kabut: aduk(o.kabut, '#16264a', .84), az: 128, alt: 42, sinar: c('#a8c0ff'), kuat: 1.5, lingkungan: 1.0, malam: 1, bintang: 1, aurora: W.aurora ? 1.4 : 0, silau: c('#4a62a0'), bulan: 1 };
  // langit merah malam penyerbuan: bulan tetap di tempatnya, hanya warnanya yang berubah
  if (jam === 'merah') return { ...o, atas: aduk(L.atas, '#16040e', .95), tengah: aduk(L.tengah, '#6e1018', .95), bawah: aduk(L.bawah, '#f0481e', .92), kabut: aduk(o.kabut, '#4e141a', .92), rapat: o.rapat * 1.3, az: 128, alt: 42, sinar: c('#ff9478'), kuat: 1.15, lingkungan: .55, malam: 1, bintang: .25, silau: c('#ff5a28'), bulan: 1 };
  const gelap = c(L.tengah).getHSL({}).l < .32, k = gelap ? .42 : .20; return { ...o, atas: aduk(L.atas, '#3f78bc', k), tengah: aduk(L.tengah, '#9cc0dc', k + .06), bawah: aduk(L.bawah, '#dce6ec', k + .10), kabut: aduk(o.kabut, '#c4d4e0', k + .10), az: M.az, alt: Math.max(M.alt, gelap ? 38 : 46), sinar: aduk(M.warna, '#fff6e8', gelap ? .72 : .55), kuat: gelap ? 3.5 : 3.8, lingkungan: gelap ? 1.3 : .9, malam: gelap ? .4 : 0, bulan: W.bulan ? 1 : 0, bintang: W.bintang ? .5 : 0 }; };
export const langit = () => { const u = { gradK: U.gradK, gBay: U.gBay, gTen: U.gTen, gTer: U.gTer, gK: U.gK, gH: U.gH, awan0: { value: null }, awan1: { value: null }, pudar: { value: 0 }, atas: { value: c('#000') }, tengah: { value: c('#000') }, bawah: { value: c('#000') }, silau: { value: c('#000') }, aw: { value: c('#fff') }, awG: { value: c('#889') }, arah: { value: new T.Vector3(0, 1, 0) }, waktu: U.waktu, tutup: { value: .4 }, bintang: { value: 0 }, aurora: { value: 0 }, bulan: { value: 0 }, sinar: { value: 1 }, wBulan: { value: new T.Vector3(.95, .96, 1) } };
  const m = new T.Mesh(new T.SphereGeometry(1, 48, 32), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, depthTest: false, fog: false, uniforms: u, vertexShader: 'varying vec3 d; void main(){ d = position; vec4 q = projectionMatrix * mat4(mat3(modelViewMatrix)) * vec4(position, 1.); gl_Position = q.xyww; }',
    fragmentShader: BISING + `varying vec3 d; uniform vec3 atas, tengah, bawah, silau, aw, awG, arah, wBulan; uniform sampler2D awan0, awan1; uniform float pudar, waktu, tutup, bintang, aurora, bulan, sinar;
float awn(vec2 p){ return n3(vec3(p, 1.)) * .5 + n3(vec3(p * 2.1 + 3., 2.)) * .26 + n3(vec3(p * 4.3 + 7., 3.)) * .14 + n3(vec3(p * 9.1, 5.)) * .07 + n3(vec3(p * 19., 6.)) * .03; }
void main(){ vec3 v = normalize(d); float h = v.y; vec3 k = mix(bawah, tengah, smoothstep(0., .34, h)); k = mix(k, atas, smoothstep(.20, .92, h)); float s = max(dot(v, arah), 0.); k += silau * (pow(s, 9.) * .34 + pow(s, 90.) * .5) * sinar;
  if (bintang > 0. && h > 0.) { vec3 g = v * 190.; vec3 i = floor(g); float a = ak(i); if (a > .9935) { float q = length(fract(g) - .5); k += bintang * smoothstep(.34, .02, q) * (.4 + 9. * (a - .9935) * 14.) * smoothstep(.02, .3, h) * (.75 + .25 * sin(waktu * 2. + a * 900.)); } }
  if (bulan > 0.) { float q = acos(clamp(dot(v, arah), -1., 1.)); float b = smoothstep(.040, .037, q); k = mix(k, wBulan * (1.15 - .35 * n3(v * 60.)), b * bulan); } else k += vec3(1., .93, .8) * smoothstep(.9994, .9997, s) * 9. * sinar;
  if (aurora > 0. && h > .04) { vec2 q = v.xz / (h + .25); float f = 0.; for (int i = 0; i < 3; i++) { float z = float(i) * .7; float y = q.y * 1.2 + z + .7 * sin(q.x * 1.3 + waktu * .12 + z * 3.) + n3(vec3(q.x * 2., waktu * .1, z)) * .5; f += exp(-abs(fract(y * .35) - .5) * 15.) * (.55 + .45 * n3(vec3(q.x * 26., waktu * .5, z))); } k += mix(vec3(.12, 1., .62), vec3(.5, .3, 1.), smoothstep(.2, .8, h)) * f * aurora * .32 * smoothstep(.04, .3, h); }
  if (h > .0151 && tutup > 0.) { vec2 p = vec2(atan(v.x, v.z) / 6.2831853, sqrt((h - .015) / .985)); vec4 q = mix(texture2D(awan0, p), texture2D(awan1, p), pudar); vec3 w = mix(awG * (.62 + .38 * q.g), aw, smoothstep(.04, .80, q.r)); w += silau * pow(s, 5.) * .55 * sinar * (.35 + q.r); k = mix(k, w, q.a * smoothstep(.015, .16, h)); }
  gl_FragColor = vec4(k, 1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}` })); m.frustumCulled = false; m.renderOrder = -100; m.u = u; return m; };
