// Pohon dan benteng Poly Haven (CC0) untuk 17 wilayah. Bentuk dan kulit batangnya asli; warna daunnya mengikuti palet tiap wilayah.
// Tiap pohon punya tiga tingkat: _0 dekat, _1 sedang, _2 jauh (scripts/pohon_polyhaven). Tinggi model = 1, diperbesar ke tinggi H meter.
import * as T from '../lib/three.module.js'; import { baca, MODEL } from './muat.js'; import { U } from '../jelajah/bahan3.js';
const { hypot, floor } = Math, O = new T.Object3D(), C = new T.Color(), simpan = {};
const muat = (n) => (simpan[n] ??= baca(n, 'polyhaven/pohon/' + n));
/** [model, tinggi m, warna daun, warna kulit (campuran), pilihan]. batas = tinggi (0-1) mulai daun untuk model satu bahan; tanpaDaun; salju; kilau. */
const D3 = (L, w, kulit, o) => L.map(([n, h], i) => [n, h, w[i % w.length], kulit, o]);
export const JENIS = {
  rindang: D3([['jacaranda', 9.5], ['pulau1', 8.5], ['pulau2', 7.5]], ['#5f9a3c', '#6fa53e', '#548c3a'], '#7a6450'),
  akasia: D3([['jacaranda', 8], ['jacaranda', 6.8], ['semakkering', 3.6]], ['#c08a2c', '#b87426', '#a88a34'], '#5a4030'),
  palem: D3([['kuiver2', 5.6], ['kuiver2', 7], ['kuiver1', 8]], ['#58a048', '#4c9450', '#6aa854'], '#a08868', { batas: .60 }),
  jarum: D3([['pinus_a', 15], ['pinus_b', 12], ['cemara_b', 13]], ['#3e5866', '#46607a', '#384e60'], '#454a5e'),
  kering: D3([['semakkering', 3.4], ['kuiver1', 6.5], ['pulau2', 5]], ['#a89a4c', '#98904e', '#b09c50'], '#8a6c50', { batas: .74 }),
  pinusSalju: D3([['cemara_a', 14], ['cemara_b', 11], ['pinus_a', 15]], ['#40686c', '#4a7074', '#3c5e66'], '#6a5c54', { salju: 1 }),
  emas: D3([['pulau1', 8], ['pulau2', 7], ['jacaranda', 8.5]], ['#e0b63a', '#d8bc4c', '#c89c2e'], '#b89868'),
  pinusGelap: D3([['cemara_a', 14], ['pinus_b', 12], ['cemara_b', 11]], ['#4c4288', '#5c4a94', '#3c3868'], '#3a3048'),
  hutan: D3([['pulau1', 13], ['jacaranda', 15], ['pulau2', 11]], ['#4a8a34', '#639634', '#3c7a3a'], '#6a5440'),
  gosong: D3([['pinus_a', 12], ['pinus_b', 9], ['pulau2', 6]], ['#241c1c'], '#2c2424', { tanpaDaun: 1 }),
  kristal: D3([['pulau1', 7.5], ['cemara_b', 9], ['pulau2', 6.5]], ['#c4d4ff', '#ffd0ea', '#ccfff0'], '#d4dcf4', { kilau: 1 }),
  jamur: D3([['pulau2', 7], ['semakkering', 4], ['jacaranda', 8]], ['#7c9a34', '#86508e', '#5c7c34'], '#6a5a48'),
  merah: D3([['pulau1', 7.5], ['jacaranda', 8.5], ['pulau2', 6.5]], ['#c4402e', '#d86c30', '#a83038'], '#5a4038'),
  putih: D3([['pulau2', 7], ['pulau1', 7.5], ['jacaranda', 8]], ['#c8e0e0', '#b0ccd4', '#e0ecec'], '#c4c8cc'),
};
const bahanPohon = (b, daun, [, , w, kulit, o = {}], tj = 0) => { const m = b.clone(), wd = new T.Color(w), wk = new T.Color(kulit), k = [daun, o.salju, o.batas, tj].join(); m.side = T.DoubleSide; m.metalness = 0; m.metalnessMap = null; m.roughnessMap = null; m.roughness = o.kilau && daun ? .18 : .92; if (o.kilau && daun) m.metalness = .35;
  m.onBeforeCompile = (s) => { s.uniforms.waktu = U.waktu; s.uniforms.wd = { value: wd }; s.uniforms.wk = { value: wk };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float waktu; varying float tP; varying vec3 nP;').replace('#include <begin_vertex>', `#include <begin_vertex>
  { tP = position.y; nP = normal; float f = waktu * 1.3 + position.x * 4. + position.z * 5.;
  #ifdef USE_INSTANCING
    f += instanceMatrix[3].x * .31 + instanceMatrix[3].z * .23;
  #endif
  float g = ${daun ? '.010' : '.004 * position.y'}; transformed.x += g * sin(f) * (.6 + .4 * sin(f * .37)); transformed.z += g * .6 * cos(f * .83); }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 wd, wk; varying float tP; varying vec3 nP;').replace('#include <map_fragment>', `#include <map_fragment>
  { float l = dot(diffuseColor.rgb, vec3(.3, .59, .11)); bool hj = ${daun ? 'true' : o.batas ? `tP > ${o.batas.toFixed(2)}` : 'false'};
    if (hj) { vec3 c = wd * clamp(.30 + l * ${daun ? '6.0' : '5.0'}, .22, 1.9); diffuseColor.rgb = mix(diffuseColor.rgb * 1.6, c, .80) * mix(.62, 1.12, smoothstep(${tj ? '-.8, .8' : '.25, 1.'}, tP)); } else diffuseColor.rgb = mix(diffuseColor.rgb, wk * clamp(.25 + l * 3.4, .1, 1.7), .55);
    ${o.salju ? 'float sj = smoothstep(.10, .62, nP.y + (l - .05) * 1.2); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.88, .93, 1.), sj * .88);' : ''} }`);
    if (daun) s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n  normal = normalize(vNormal);'); };
  m.customProgramCacheKey = () => 'pohonPH' + k + !!o.kilau; return m; };
/** Tanam L = [{ x, y, z, s, ry, w }] memakai jenis ke-b dan tingkat lod; petak = ukuran petak agar yang di luar layar tidak digambar. */
export async function tanam(grup, pohon, b, lod, L, { petak = 170, bayang = 1 } = {}) { if (!L.length) return; const J = JENIS[pohon][b], P = await muat(J[0] + '_' + lod), H = J[1], K = {}; for (const p of L) (K[floor(p.x / petak) + ',' + floor(p.z / petak)] ??= []).push(p);
  for (const q of P) { const daun = q.nama === 'daun'; if (daun && J[4]?.tanpaDaun) continue; const m = bahanPohon(q.bahan, daun, J); for (const Q of Object.values(K)) { const I = new T.InstancedMesh(q.geo, m, Q.length); Q.forEach((p, i) => { O.position.set(p.x, p.y, p.z); O.rotation.set(0, p.ry || 0, 0); O.scale.setScalar((p.s ?? 1) * (p.H || H)); O.updateMatrix(); I.setMatrixAt(i, O.matrix); I.setColorAt(i, C.setRGB(...(p.w || [1, 1, 1]))); }); I.computeBoundingSphere(); I.castShadow = !!bayang; I.receiveShadow = true; grup.add(I); } } }
/** Tajuk rumah pohon dan pohon raksasa: L = [{ m, r, w, halus }] (matriks letak, jari-jari, warna). */
export async function tajukDaun(grup, L) { if (!L.length) return; const M4 = new T.Matrix4(), V = new T.Vector3(), Q = new T.Quaternion(), S = new T.Vector3(), K = {};
  L.forEach((t, i) => { V.setFromMatrixPosition(t.m); const lod = t.halus && hypot(V.x, V.z) < 110 ? 0 : t.r < 2 || hypot(V.x, V.z) > 200 ? 2 : 1; (K[lod + ',' + floor(V.x / 150) + ',' + floor(V.z / 150)] ??= []).push([t, i]); });
  for (const [k, P] of Object.entries(K)) { const p = (await muat('pulau1_' + k[0])).find((q) => q.nama === 'daun'); if (!p.tajuk) { const g = p.tajuk = p.geo.clone(); g.computeBoundingBox(); const b = g.boundingBox, c = b.getCenter(new T.Vector3()), u = b.getSize(new T.Vector3()); g.translate(-c.x, -c.y, -c.z); g.scale(2.2 / u.x, 1.7 / u.y, 2.2 / u.z); }
    const I = new T.InstancedMesh(p.tajuk, bahanPohon(p.bahan, true, [, , '#ffffff', '#ffffff', {}], 1), P.length); P.forEach(([t, i], j) => { Q.setFromAxisAngle(V.set(0, 1, 0), i * 2.4); I.setMatrixAt(j, M4.copy(t.m).multiply(new T.Matrix4().compose(V.set(0, 0, 0), Q, S.setScalar(t.r)))); I.setColorAt(j, C.set(t.w)); }); I.computeBoundingSphere(); I.castShadow = I.receiveShadow = true; grup.add(I); } }
/** Tanaman kecil: pakis, bunga, semanggi, rumput liar (tiap jenis beberapa rumpun) dan tunggul. Hijau mengikuti wilayah, kelopak memakai warna bunga wilayah. */
const TANAMAN = { pakis: 4, bunga: 4, semanggi: 4, rumputliar: 4, tunggul: 1 }, AT = {}; for (const [n, c] of Object.entries(TANAMAN)) AT[n] = await Promise.all([...Array(c)].map((_, i) => muat(n + '_' + i).then((p) => p[0])));
export const tanaman = (grup, nama, L, { hijau = '#5f9a3c', kelopak = '#f0d060', petak = 60, bayang = 1, lapis = 0 } = {}) => AT[nama].forEach((p, v) => { const K = {}; L.forEach((q, i) => { if (i % AT[nama].length === v) (K[floor(q.x / petak) + ',' + floor(q.z / petak)] ??= []).push(q); }); const m = p.bahan.clone(); m.side = T.DoubleSide; m.metalness = 0; m.metalnessMap = m.roughnessMap = null; m.roughness = .9;
  if (nama !== 'tunggul') { const wd = new T.Color(hijau), wb = new T.Color(kelopak); m.onBeforeCompile = (s) => { s.uniforms.waktu = U.waktu; s.uniforms.wd = { value: wd }; s.uniforms.wb = { value: wb }; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float waktu;').replace('#include <begin_vertex>', `#include <begin_vertex>
  { float f = waktu * 1.8;
  #ifdef USE_INSTANCING
    f += instanceMatrix[3].x * .9 + instanceMatrix[3].z * .7;
  #endif
  transformed.x += .10 * position.y * sin(f); transformed.z += .07 * position.y * cos(f * .8); }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 wd, wb;').replace('#include <map_fragment>', `#include <map_fragment>
  { vec3 a = diffuseColor.rgb; float l = dot(a, vec3(.3, .59, .11)), daun = smoothstep(-.02, .04, a.g - max(a.r * .92, a.b)); diffuseColor.rgb = mix(wb * clamp(.45 + l * 1.4, .3, 1.35), mix(a * 1.4, wd * clamp(.40 + l * 5., .3, 1.9), .72), ${nama === 'bunga' ? 'daun' : '1.'}); }`).replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n  normal = normalize(vNormal);'); }; m.customProgramCacheKey = () => 'tanaman' + (nama === 'bunga'); }
  for (const Q of Object.values(K)) { const I = new T.InstancedMesh(p.geo, m, Q.length); Q.forEach((q, i) => { O.position.set(q.x, q.y, q.z); O.rotation.set(0, q.ry || 0, 0); O.scale.setScalar(q.s ?? 1); O.updateMatrix(); I.setMatrixAt(i, O.matrix); }); I.computeBoundingSphere(); I.castShadow = !!bayang; I.receiveShadow = true; if (lapis) I.layers.enable(lapis); grup.add(I); } });
/** Perabot jalan: L = titik gugus; isi = [[model, x, y, z, putar, ukuran]]. */
export const perabot = (grup, isi, L, petak = 120) => { const K = {}, A = new T.Matrix4(), B = new T.Matrix4(); for (const p of L) (K[floor(p.x / petak) + ',' + floor(p.z / petak)] ??= []).push(p); for (const n of new Set(isi.map((q) => q[0]))) { const J = isi.filter((q) => q[0] === n); for (const p of MODEL['ph_' + n] || []) { const m = p.bahan.clone(); m.color.multiplyScalar(1.25); for (const Q of Object.values(K)) { const I = new T.InstancedMesh(p.geo, m, Q.length * J.length); let i = 0; for (const c of Q) { O.position.set(c.x, c.y, c.z); O.rotation.set(0, c.ry || 0, 0); O.scale.setScalar(1); O.updateMatrix(); A.copy(O.matrix); for (const [, x, y, z, r, s] of J) { O.position.set(x, y, z); O.rotation.set(0, r, 0); O.scale.setScalar(s); O.updateMatrix(); I.setMatrixAt(i++, B.copy(A).multiply(O.matrix)); } } I.computeBoundingSphere(); I.castShadow = I.receiveShadow = true; grup.add(I); } } } };
export const PERABOT = [
  [['ceramic_pot', 0, 0, 0, .3, 1.5], ['planter_pot_clay', .62, 0, .2, 1, 2], ['jug_01', -.55, 0, .3, 2, 1.7], ['wicker_basket_01', .1, 0, .62, .4, 1.6], ['wooden_bucket_01', -.35, 0, -.35, 0, 1.1]],
  [['wooden_crate_02', 0, 0, 0, .1, 1.35], ['wooden_crate_01', .95, 0, .1, 1.3, 1.5], ['wooden_crate_01', .1, .62, 0, 1.7, 1.25], ['barrel_03', -.85, 0, .15, 0, .95], ['wine_barrel_01', -.75, 0, -.75, .8, 1]],
  [['painted_wooden_bench', 0, 0, 0, 0, 1.15], ['chinese_stool', 1.15, 0, .25, .4, .8], ['wooden_lantern_01', -.95, 0, .1, 0, 1]],
];
/** Benteng batu istana: dua menara dan tembok rendah mengapit istana (muka istana tetap terbuka), serta gerbang kota di jalan masuk alun-alun. Bagian yang bertabrakan dilewati; warna batu ikut wilayah. */
export async function benteng(grup, D, G) { const b = D.L[0]; if (!b) return; const [MN, DD, GB] = await Promise.all(['menara', 'dinding', 'gerbang'].map((n) => muat('benteng_' + n))), sa = Math.sin(b.ry), ca = Math.cos(b.ry), W = new T.Color(G.dinding[0]).lerp(new T.Color(G.alasW || '#a89c88'), .6), titik = (u, v) => [b.x + u * ca + v * sa, b.z - u * sa + v * ca], bisa = (x, z, r) => !D.tabrak(x, z, r) && D.jS(x, z) > 3 && Math.abs(D.h(x, z) - b.y) < 4;
  const taruh = (P, x, z, ry, s = 1, sz = 1) => { for (const q of P) { const m = q.bahan.clone(); m.side = T.FrontSide; m.roughness = .95; m.roughnessMap = null; m.metalness = 0; m.metalnessMap = null; m.onBeforeCompile = (h) => { h.uniforms.wb = { value: W }; h.fragmentShader = h.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 wb;').replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb = wb * clamp(.42 + dot(diffuseColor.rgb, vec3(.3, .59, .11)) * 3.2, .3, 1.35);'); }; m.customProgramCacheKey = () => 'benteng'; const g = new T.Mesh(q.geo, m); g.position.set(x, D.h(x, z) - .3, z); g.rotation.y = ry; g.scale.set(s, s, sz * s); g.castShadow = g.receiveShadow = true; grup.add(g); } }, catat = [];
  for (const t of [-1, 1]) { let p0 = null, sk = 1e9; for (let jr = 4; jr <= 34; jr += 2) for (let f = -1.2; f <= .75; f += .1) { const nilai = jr + Math.abs(f - .4) * 14; if (nilai >= sk) continue; const q = titik(t * (b.r + jr), b.r * f); if (bisa(...q, 4)) { sk = nilai; p0 = [t * (b.r + jr), b.r * f]; } } if (!p0) continue; const [x, z] = titik(...p0); taruh(MN, x, z, b.ry, .55); catat.push([x, z, 4.6]);
    for (const [du, dv, ry] of [[0, -1, 0], [t, 0, Math.PI / 2]]) for (let k = 0; k < 3; k++) { const q = titik(p0[0] + du * (7.4 + k * 6.9), p0[1] + dv * (7.4 + k * 6.9)); if (Math.abs(p0[0] + du * (7.4 + k * 6.9)) < b.r + 3 || dv === 0 && p0[1] > b.r * .3 || !bisa(...q, 1.8) || [-3.2, 3.2].some((e) => !bisa(...titik(p0[0] + du * (7.4 + k * 6.9 + e), p0[1] + dv * (7.4 + k * 6.9 + e)), .7))) break; taruh(DD, ...q, b.ry + ry, .55, .86); catat.push([...q, 3.4]); } }
  for (const [x, z, r] of catat) D.catat({ x, z, r });
  let ok = 0; for (let d = 44; d < 190 && !ok; d += 4) for (let a = -.5; a <= .5 && !ok; a += .05) for (const arah of [b.ry, b.ry + Math.PI / 2, b.ry - Math.PI / 2]) { const e = arah + a, x = Math.sin(e) * d, z = Math.cos(e) * d; const J = (l, s) => D.jl(x + Math.sin(e) * l + Math.cos(e) * s, z + Math.cos(e) * l - Math.sin(e) * s) === 1; if (!J(0, 0) || !J(6, 0) || !J(-6, 0) || J(0, 10) || J(0, -10) || D.jS(x, z) < 6 || D.tabrak(x + Math.cos(e) * 5, z - Math.sin(e) * 5, 3) || D.tabrak(x - Math.cos(e) * 5, z + Math.sin(e) * 5, 3)) continue; taruh(GB, x, z, e + Math.PI / 2, 1.45); for (const s of [-1, 1]) { const X = x + s * Math.cos(e) * 5, Z = z - s * Math.sin(e) * 5; D.catat({ x: X, z: Z, r: 2.6 }); } D.gerbang = [x, z, e]; ok = 1; break; } console.error('BENTENG', D.id, JSON.stringify({ istana: [b.x, b.z, b.ry, b.r], catat: catat.map((q) => q.map(Math.round)), gerbang: D.gerbang })); }
