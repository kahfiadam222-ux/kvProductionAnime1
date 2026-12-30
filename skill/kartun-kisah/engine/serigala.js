// Serigala anime (pendamping pemanah cahaya). Proporsi mengikuti lembar 3 tampak: tanah 0, bahu ±1.17, ujung telinga 1.71. +z depan, +y atas, +x kanan serigala.
import * as T from './lib/three.module.js';
const { sin, cos, PI, max, min, abs, sign, pow } = Math, TAU = PI * 2, DEG = PI / 180;
const V = (a) => new T.Vector3(...a), lerp = (a, b, t) => a + (b - a) * t;

export const WARNA_SERIGALA = {
  ungu: { dasar: '#7A6B7D', tengah: '#9E8999', muda: '#BBA8B4', gelap: '#5C4F61', api: '#D99A8C' },
  emas: { dasar: '#C99A4E', tengah: '#E8C983', muda: '#FFF0C4', gelap: '#9C7132', api: '#FFB86C' },
};

export function createAnimeWolfRig({ warna = 'ungu', garis = true, tebal = 1 } = {}) {
  const W = WARNA_SERIGALA[warna], GELAP = '#24161E';
  const tangga = new T.DataTexture(new Uint8Array([120, 120, 120, 255, 195, 195, 195, 255, 255, 255, 255, 255]), 3, 1); tangga.minFilter = tangga.magFilter = T.NearestFilter; tangga.needsUpdate = true;
  const rim = { value: 1 };
  /** Toon 3 tingkat + cahaya tepi hangat dari kiri bawah (dipantulkan api). */
  const toon = (opsi) => { const m = new T.MeshToonMaterial({ gradientMap: tangga, ...opsi }); m.onBeforeCompile = (s) => { s.uniforms.uRim = rim; s.fragmentShader = 'uniform float uRim;\n' + s.fragmentShader.replace('#include <opaque_fragment>', `{ float f = pow(1. - abs(dot(normal, normalize(vViewPosition))), 2.4); float arah = smoothstep(-.15, .75, dot(normal.xy, vec2(-.72, -.45)) + .28); vec3 c = mix(vec3(1., .19, .10), vec3(1., .48, .15), smoothstep(.25, .6, f)); c = mix(c, vec3(1., .88, .39), smoothstep(.6, .95, f)); outgoingLight = mix(outgoingLight, c, uRim * arah * smoothstep(.12, .7, f) * .85); }\n#include <opaque_fragment>`); }; return m; };
  const bulu = toon({ vertexColors: true, side: T.DoubleSide }), polos = (c) => toon({ color: c }), datar = (c) => new T.MeshBasicMaterial({ color: c, side: T.DoubleSide });
  const mHitam = polos(GELAP), mTaring = polos('#FFF9EE'), mMulut = datar('#3A1B28'), mGaris = new T.MeshBasicMaterial({ color: GELAP, side: T.BackSide });

  // ---- sendi: semua posisi ditulis dalam koordinat dunia pose netral ----
  const joints = {}, asal = new Map();
  const sendi = (nama, induk, p) => { const g = new T.Group(), w = V(p); g.name = nama; g.position.copy(w).sub(asal.get(induk) || new T.Vector3()); if (induk) induk.add(g); asal.set(g, w); joints[nama] = g; return g; };
  const wolfRoot = sendi('wolfRoot', null, [0, 0, 0]);
  const pelvis = sendi('pelvisGroup', wolfRoot, [0, 1.08, -.52]), spine = sendi('spineMid', pelvis, [0, 1.12, -.16]), dada = sendi('chestGroup', spine, [0, 1.17, .26]);
  const leher = sendi('neckGroup', dada, [0, 1.35, .54]), surai = sendi('maneRuffGroup', dada, [0, 1.35, .54]), kepala = sendi('headGroup', leher, [0, 1.56, .62]);
  const rahang = sendi('jawLower', kepala, [0, 1.27, .64]), mata = sendi('eyesGroup', kepala, [0, 1.40, .70]);

  // ---- alat bentuk ----
  const pasang = (j, g, m, tepi = .009) => { g.translate(...asal.get(j).clone().negate().toArray()); const mesh = new T.Mesh(g, m); mesh.castShadow = true; j.add(mesh);
    if (garis && tepi) { const h = g.clone(), p = h.attributes.position, n = h.attributes.normal; for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) + n.getX(i) * tepi * tebal, p.getY(i) + n.getY(i) * tepi * tebal, p.getZ(i) + n.getZ(i) * tepi * tebal); const hm = new T.Mesh(h, mGaris); hm.userData.tepi = 1; j.add(hm); }
    return mesh; };
  const cat = (g, f) => { const p = g.attributes.position, c = new Float32Array(p.count * 3), k = new T.Color(); for (let i = 0; i < p.count; i++) { k.set(f(p.getX(i), p.getY(i), p.getZ(i), i)); k.toArray(c, i * 3); } g.setAttribute('color', new T.BufferAttribute(c, 3)); return g; };
  /** Kulit dari penampang berurutan: tiap penampang {c, a, b, ra, rb}; a = sumbu samping, b = sumbu tegak. kotak < 1 membuat penampang bersudut. */
  const kulit = (S, m = 20, kotak = 1) => { const Q = [], I = [], n = S.length; for (const s of S) for (let j = 0; j < m; j++) { const t = j / m * TAU, x = sign(cos(t)) * pow(abs(cos(t)), kotak) * s.ra, y = sign(sin(t)) * pow(abs(sin(t)), kotak) * s.rb; Q.push(s.c.x + s.a.x * x + s.b.x * y, s.c.y + s.a.y * x + s.b.y * y, s.c.z + s.a.z * x + s.b.z * y); }
    for (let i = 0; i < n - 1; i++) for (let j = 0; j < m; j++) { const a = i * m + j, b = i * m + (j + 1) % m; I.push(a, b, a + m, b, b + m, a + m); }
    for (const [i, balik] of [[0, 1], [n - 1, 0]]) { const o = Q.length / 3; Q.push(...S[i].c.toArray()); for (let j = 0; j < m; j++) { const a = i * m + j, b = i * m + (j + 1) % m; I.push(...(balik ? [o, b, a] : [o, a, b])); } }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(Q, 3)); g.setIndex(I); g.computeVertexNormals(); return g; };
  const X = new T.Vector3(1, 0, 0);
  /** Badan sepanjang sumbu z: [z, yAtas, yBawah, setengahLebar]. */
  const badan = (D, m, kotak) => { const kurva = new T.CatmullRomCurve3(D.map(([z, a, b]) => V([0, (a + b) / 2, z]))), rad = new T.CatmullRomCurve3(D.map(([, a, b, w], i) => V([w, (a - b) / 2, i]))), n = D.length * 3, S = [];
    for (let i = 0; i <= n; i++) { const t = i / n, c = kurva.getPoint(t), r = rad.getPoint(t); S.push({ c, a: X, b: new T.Vector3(0, 1, 0), ra: max(.004, r.x), rb: max(.004, r.y) }); } return kulit(S, m, kotak); };
  /** Tungkai / ekor: titik P dengan jari-jari [samping, depan] per titik. */
  const urat = (P, R, m = 14, n = 14, kotak = 1) => { const kv = new T.CatmullRomCurve3(P.map(V), false, 'catmullrom', .35), rr = new T.CatmullRomCurve3(R.map(([a, b], i) => V([a, b ?? a, i]))), S = [];
    for (let i = 0; i <= n; i++) { const t = i / n, c = kv.getPoint(t), d = kv.getTangent(t).normalize(), a = X.clone().addScaledVector(d, -d.x).normalize(), b = new T.Vector3().crossVectors(d, a).normalize(), r = rr.getPoint(t); S.push({ c, a, b, ra: max(.003, r.x), rb: max(.003, r.y) }); } return kulit(S, m, kotak); };
  /** Helai bulu runcing: dari pangkal ke ujung, pipih menghadap arah luar n, sedikit melengkung. */
  const helai = (j, pangkal, ujung, lebar, luar, c1, c2 = c1, tepi = .007) => { const a = V(pangkal), b = V(ujung), o = V(luar).normalize(), d = b.clone().sub(a), ctrl = a.clone().addScaledVector(d, .5).addScaledVector(o, d.length() * .18), kv = new T.QuadraticBezierCurve3(a, ctrl, b), S = [];
    for (let i = 0; i <= 7; i++) { const t = i / 7, c = kv.getPoint(t), tg = kv.getTangent(t).normalize(), s = new T.Vector3().crossVectors(tg, o).normalize(), u = new T.Vector3().crossVectors(s, tg).normalize(), w = lebar * 1.45 * pow(1 - t, .7) * (.72 + .28 * min(1, t * 3)); S.push({ c, a: s, b: u, ra: max(.002, w), rb: max(.0015, w * .24) }); }
    const g = kulit(S, 6); const A = new T.Color(c1), B = new T.Color(c2); cat(g, (x, y, z, i) => A.clone().lerp(B, max(0, (min(i, 47) / 47) - .35) / .65)); return pasang(j, g, bulu, tepi); };

  // ---- badan ----
  const warnaBadan = (x, y, z) => (y < .93 && z > -.34) || (z > .34 && y < 1.2 && abs(x) < .17) ? W.tengah : y > 1.14 && abs(x) < .09 ? W.gelap : W.dasar;
  pasang(spine, cat(badan([[-.69, 1.01, .84, .06], [-.60, 1.15, .73, .20], [-.46, 1.23, .66, .255], [-.32, 1.21, .68, .24], [-.18, 1.18, .69, .23], [-.02, 1.18, .64, .25], [.14, 1.24, .57, .30], [.28, 1.32, .53, .335], [.42, 1.29, .59, .31], [.55, 1.19, .75, .22], [.64, 1.06, .91, .07]], 24), warnaBadan), bulu);
  pasang(surai, cat(badan([[-.05, 1.22, .98, .10], [.12, 1.40, .90, .25], [.30, 1.51, .83, .315], [.45, 1.53, .86, .29], [.57, 1.50, 1.02, .19], [.63, 1.38, 1.14, .09]], 20), (x, y, z) => z > .42 && y < 1.2 ? W.muda : y > 1.36 && abs(x) < .08 ? W.gelap : W.dasar), bulu);
  pasang(leher, cat(urat([[0, 1.04, .28], [0, 1.20, .42], [0, 1.33, .52], [0, 1.40, .57]], [[.25, .25], [.22, .23], [.18, .19], [.135, .145]], 18, 14), (x, y, z) => z > .46 && y < 1.3 ? W.muda : W.dasar), bulu);

  // ---- kepala berbidang ----
  const warnaKepala = (x, y, z) => y < 1.30 || (y < 1.345 && abs(x) > .055 && z > .55) ? W.muda : y > 1.45 && abs(x) < .035 ? W.gelap : W.dasar;
  pasang(kepala, cat(badan([[.42, 1.50, 1.26, .09], [.50, 1.575, 1.20, .165], [.60, 1.58, 1.19, .185], [.68, 1.50, 1.215, .15], [.74, 1.395, 1.225, .08], [.82, 1.355, 1.23, .058], [.89, 1.325, 1.245, .038]], 12, .82), warnaKepala), bulu);
  pasang(kepala, urat([[0, 1.296, .872], [0, 1.295, .905], [0, 1.284, .935]], [[.05, .042], [.042, .038], [.008, .008]], 8, 6, .8), mHitam, .005);
  for (const s of [-1, 1]) { pasang(kepala, urat([[s * .014, 1.232, .875], [s * .058, 1.235, .79], [s * .09, 1.25, .69]], [[.006], [.007], [.004]], 6, 10), mHitam, 0); // garis bibir
    for (const [z, x, t] of [[.835, .034, .034], [.775, .044, .022]]) { const g = new T.ConeGeometry(.012, t, 6); g.rotateX(PI); g.translate(s * x, 1.234 - t / 2, z); pasang(kepala, g, mTaring, .004); } }
  pasang(kepala, urat([[0, 1.228, .62], [0, 1.228, .74], [0, 1.232, .84]], [[.07, .012], [.045, .01], [.018, .006]], 10, 8), mMulut, 0);
  pasang(rahang, cat(badan([[.56, 1.27, 1.165, .08], [.66, 1.232, 1.165, .075], [.76, 1.224, 1.185, .048], [.85, 1.222, 1.205, .022]], 12, .85), () => W.muda), bulu, .007);
  for (const s of [-1, 1]) for (const [z, x] of [[.805, .026], [.755, .035]]) { const g = new T.ConeGeometry(.008, .022, 6); g.translate(s * x, 1.234, z); pasang(rahang, g, mTaring, .003); }
  rahang.position.y += .012; rahang.rotation.x = 12 * DEG;

  // ---- mata almond: garis mata, pendar merah, iris jingga, inti terang ----
  const almond = (w, h, naik = 0) => { const s = new T.Shape(); s.moveTo(-w, -h * .1); s.bezierCurveTo(-w * .4, h * 1.15, w * .45, h * 1.1, w, h * .55 + naik); s.bezierCurveTo(w * .5, -h * .7, -w * .45, -h * .95, -w, -h * .1); return new T.ShapeGeometry(s, 16); };
  const lapis = [[almond(.052, .027, .006), datar(GELAP), 0], [almond(.041, .020), datar('#FF3322'), .002], [almond(.033, .0165), datar('#FF9933'), .004]];
  for (const s of [-1, 1]) { const g = new T.Group(); g.position.set(s * .107, 0, .014); g.lookAt(s * .9, .1, .62); g.position.set(s * .107, 0, .014); g.scale.setScalar(1.12); mata.add(g);
    const arah = -s; for (const [geo, m, dz] of lapis) { const e = new T.Mesh(geo, m); e.position.z = dz; e.scale.x = arah; e.rotation.z = arah * .16; e.userData.mata = 1; g.add(e); }
    for (const [r, c, dz, sx] of [[.0105, '#FFF6C4', .006, 1], [.0048, GELAP, .008, .55]]) { const e = new T.Mesh(new T.CircleGeometry(r, 16), datar(c)); e.position.z = dz; e.scale.x = sx; e.userData.mata = 1; g.add(e); }
    helai(mata, [s * .04, 1.47, .715], [s * .095, 1.50, .68], .018, [s * .4, .6, 1], W.muda, W.muda, 0); }

  // ---- telinga ----
  for (const [s, nama] of [[-1, 'earL'], [1, 'earR']]) { const t = sendi(nama, kepala, [s * .11, 1.52, .53]);
    pasang(t, cat(urat([[s * .11, 1.49, .53], [s * .15, 1.61, .525], [s * .19, 1.72, .505]], [[.105, .06], [.07, .038], [.004, .004]], 10, 12), () => W.dasar), bulu);
    pasang(t, urat([[s * .112, 1.53, .578], [s * .147, 1.61, .568], [s * .178, 1.69, .522]], [[.067, .014], [.042, .012], [.002, .002]], 8, 10), mHitam, 0);
    for (const [dx, h] of [[-.028, .09], [.004, .11], [.03, .07]]) helai(t, [s * (.118 + dx), 1.525, .575], [s * (.14 + dx * 1.3), 1.525 + h, .578], .013, [0, 0, 1], W.muda, W.muda, 0); }

  // ---- bulu pipi: 3 helai berlapis per sisi ----
  for (const s of [-1, 1]) { for (const [a, b, w, c] of [[[.14, 1.36, .60], [.30, 1.40, .40], .055, W.dasar], [[.145, 1.30, .62], [.325, 1.27, .43], .062, W.tengah], [[.12, 1.25, .62], [.27, 1.14, .46], .055, W.muda]]) helai(kepala, [s * a[0], a[1], a[2]], [s * b[0], b[1], b[2]], w, [s, 0, .5], c);
    helai(kepala, [s * .08, 1.53, .50], [s * .19, 1.55, .28], .05, [s * .4, 1, 0], W.dasar); }
  for (const [y, z, p] of [[1.57, .55, .17], [1.55, .47, .2]]) helai(kepala, [0, y, z], [0, y + .03, z - p], .06, [0, 1, .2], W.dasar, W.gelap);

  // ---- surai: (c) punggung, sisi leher, (b) oto dada ----
  for (let i = 0; i < 7; i++) { const t = i / 6, y = lerp(1.49, 1.24, t), z = lerp(.40, -.04, t), lebar = lerp(.14, .22, sin(t * PI)), pj = lerp(.24, .16, t);
    for (const k of [-1, 0, 1]) helai(i < 3 ? surai : dada, [k * lebar, y - abs(k) * .09, z + .05 + abs(k) * .03], [k * lebar * 1.3, y - abs(k) * .11 + (k ? .0 : .075) * (1 - t * .6), z - pj + abs(k) * .02], .06 - abs(k) * .004, [k || 1, .6, 0], k ? W.dasar : W.gelap, W.dasar); }
  for (const s of [-1, 1]) for (const [y, z, n, pj, c] of [[1.33, .42, 3, .2, W.dasar], [1.21, .46, 4, .22, W.dasar], [1.08, .49, 4, .2, W.tengah]]) for (let i = 0; i < n; i++) { const q = i / (n - 1), x = lerp(.17, .27, q), zz = z - q * .26, yy = y - q * .03; helai(surai, [s * x, yy + .04, zz + .03], [s * (x + .07), yy - .06 - (1 - q) * .05, zz - pj * (.35 + .65 * q)], .06, [s, .25, .35 * (1 - q)], c, q < .5 ? W.tengah : c); }
  for (const [y, z, lebar, n, pj, c] of [[1.24, .60, .12, 3, .19, W.muda], [1.15, .645, .20, 5, .2, W.muda], [1.04, .65, .235, 6, .22, W.muda], [.92, .615, .205, 5, .22, W.tengah], [.81, .55, .13, 4, .23, W.tengah]]) for (let i = 0; i < n; i++) { const k = i / (n - 1) * 2 - 1; helai(dada, [k * lebar, y + .02, z - k * k * .07], [k * lebar * 1.22, y - pj * (1 - abs(k) * .28), z + .045 - k * k * .09], .058, [k * .8, 0, 1], c, W.tengah); }
  // jumbai perut dan paha
  for (const s of [-1, 1]) { for (const [y, z] of [[.68, .24], [.70, .12]]) helai(dada, [s * .19, y + .02, z + .03], [s * .20, y - .12, z - .07], .045, [s, 0, .3], W.tengah);
    for (const [y, z] of [[.92, -.66], [.82, -.64], [1.02, -.68]]) helai(pelvis, [s * .19, y + .06, z + .06], [s * .19, y - .09, z - .08], .045, [s, 0, -.6], W.dasar); }

  // kepala diperbesar sedikit terhadap pangkal tengkorak
  kepala.scale.setScalar(1.11);

  // ---- kaki ----
  const tapak = (j, x, z) => { const L = 1.3; pasang(j, cat(urat([[x, .095, z - .06], [x, .062, z + .02], [x, .044, z + .075]], [[.064 * L, .064], [.08 * L, .062], [.072 * L, .044]], 12, 8, .85), () => W.tengah), bulu, .007);
    for (const [dx, dz] of [[-.058, .078], [-.021, .104], [.021, .104], [.058, .078]]) { pasang(j, cat(urat([[x + dx * .7, .05, z + dz - .04], [x + dx, .034, z + dz], [x + dx, .024, z + dz + .025]], [[.028], [.029], [.019]], 8, 6), () => W.tengah), bulu, .005); pasang(j, urat([[x + dx, .03, z + dz + .02], [x + dx, .016, z + dz + .047], [x + dx, .002, z + dz + .056]], [[.009], [.007], [.001]], 6, 5), mHitam, 0); } };
  const warnaKaki = (x, y) => y < .30 ? W.tengah : y < .48 ? '#' + new T.Color(W.tengah).lerp(new T.Color(W.dasar), (y - .30) / .18).getHexString() : W.dasar;
  const tungkai = (j, P, R, t = .0045) => pasang(j, cat(urat(P, R.map(([a, b], i) => [a * (i ? 1.52 : 1.3), b * (i ? 1.42 : 1.2)]), 16, 18), warnaKaki), bulu, t);
  for (const [s, sisi, geser] of [[1, 'R', 0], [-1, 'L', .10]]) {
    const x = s * .235, ks = [x, .62, .31 + geser * .5], pg = [x * .94, .23, .33 + geser * .8], tp = [x * .95, .075, .35 + geser];
    const kaki = sendi('frontLeg' + sisi, dada, [x, 1.09, .44]), bawah = sendi('forearm' + sisi, kaki, ks), pgl = sendi('wrist' + sisi, bawah, pg), cakar = sendi('frontPaw' + sisi, pgl, tp);
    tungkai(kaki, [[x * .8, 1.10, .38], [x, .93, .37], [x, .76, .33 + geser * .25], ks], [[.075, .12], [.085, .11], [.07, .085], [.055, .065]]);
    tungkai(bawah, [[x, .66, .31 + geser * .5], [x * .97, .44, .31 + geser * .65], pg], [[.054, .064], [.046, .049], [.038, .041]]);
    tungkai(pgl, [[x * .94, .28, .327 + geser * .78], [x * .95, .14, .345 + geser * .9], tp], [[.032, .034], [.038, .041], [.048, .05]]);
    tapak(cakar, x * .95, .36 + geser);
    for (const [y, pj] of [[.66, .12], [.58, .10]]) helai(kaki, [x, y + .06, .27 + geser * .4], [x * 1.04, y - .04, .27 + geser * .5 - pj], .03, [0, -.3, -1], W.dasar);
    const h = s * .215, g2 = geser * 2.3, lutut = [h, .66, -.43 + g2 * .55], hk = [h * .97, .37, -.70 + g2], tb = [h * .96, .075, -.675 + g2 * 1.12];
    const paha = sendi('hindLeg' + sisi, pelvis, [h, 1.04, -.57]), betis = sendi('shin' + sisi, paha, lutut), hok = sendi('hock' + sisi, betis, hk), cakarB = sendi('hindPaw' + sisi, hok, tb);
    tungkai(paha, [[h * .7, 1.09, -.54], [h, .96, -.52 + g2 * .1], [h, .81, -.46 + g2 * .35], lutut], [[.07, .12], [.082, .142], [.072, .112], [.055, .07]], .004);
    tungkai(betis, [[h, .70, -.44 + g2 * .55], [h, .55, -.55 + g2 * .72], [h * .98, .44, -.65 + g2 * .9], hk], [[.057, .083], [.046, .062], [.038, .046], [.037, .047]]);
    tungkai(hok, [[h * .97, .42, -.69 + g2 * .97], [h * .96, .22, -.70 + g2 * 1.06], tb], [[.03, .037], [.035, .038], [.044, .046]]);
    tapak(cakarB, h * .96, -.665 + g2 * 1.12);
  }

  // ---- ekor: tiga ruas membentuk S ke atas, lebar di tengah, ujung seperti lidah api ----
  const ekor = sendi('tailBase', pelvis, [0, 1.14, -.70]), tengah = sendi('tailMid', ekor, [0, 1.19, -.81]), ujungE = sendi('tailTip', tengah, [0.02, 1.67, -.69]);
  const warnaEkor = (x, y, z) => y > 1.83 ? W.api : z < -.9 ? W.tengah : y > 1.4 && z > -.68 ? W.tengah : W.dasar;
  const ruas = (j, P, R) => pasang(j, cat(urat(P, R.map(([a, b], i) => i === R.length - 1 ? [a, b] : [a * 1.22, b * 1.18]), 18, 20), warnaEkor), bulu);
  ruas(ekor, [[0, 1.02, -.54], [0, 1.08, -.69], [0, 1.19, -.81], [0, 1.25, -.84]], [[.05, .06], [.085, .11], [.12, .16], [.11, .14]]);
  ruas(tengah, [[0, 1.15, -.78], [0, 1.36, -.85], [.01, 1.53, -.80], [.02, 1.67, -.69], [.03, 1.72, -.66]], [[.11, .14], [.15, .2], [.15, .19], [.11, .14], [.09, .11]]);
  ruas(ujungE, [[.02, 1.62, -.72], [.03, 1.78, -.64], [.04, 1.88, -.65], [.05, 2.0, -.73]], [[.09, .12], [.085, .11], [.055, .07], [.002, .002]]);
  for (const [j, y, z, ty, tz, w, c] of [[ekor, 1.08, -.72, 1.14, -1.05, .075, W.tengah], [tengah, 1.16, -.90, 1.40, -1.10, .095, W.tengah], [tengah, 1.33, -.96, 1.64, -1.06, .1, W.tengah], [tengah, 1.52, -.90, 1.83, -.90, .085, W.tengah], [ujungE, 1.68, -.74, 1.99, -.80, .065, W.dasar], [ekor, 1.12, -.68, 1.02, -.90, .055, W.dasar], [tengah, 1.30, -.74, 1.56, -.62, .075, W.tengah], [tengah, 1.50, -.68, 1.76, -.52, .08, W.tengah], [ujungE, 1.70, -.60, 1.95, -.55, .055, W.dasar]])
    for (const s of [-1, 1]) helai(j, [s * .095, y, z], [s * .04, ty, tz], w, [s, 0, 0], c, W.api, .005);
  for (const [j, a, b, w] of [[tengah, [0, 1.40, -.97], [0, 1.68, -1.08], .075], [ujungE, [0, 1.74, -.70], [0, 2.02, -.62], .055]]) helai(j, a, b, w, [1, 0, 0], W.dasar, W.api);

  // ---- pose ----
  const awal = new Map(Object.values(joints).map((j) => [j, { r: j.rotation.clone(), p: j.position.clone() }]));
  const POSE = { netral: {}, hero: { wolfRoot: [0, 22, 0], neckGroup: [-1.8, 10, 0], headGroup: [-5, 15, 0], maneRuffGroup: [-2, 6, 0], jawLower: [6, 0, 0], pelvisGroup: [1.8, 0, 0],
    frontLegR: [-26, 0, 0], forearmR: [4, 0, 0], wristR: [6, 0, 0], frontPawR: [18, 0, 0], frontLegL: [16, 0, 0], forearmL: [-6, 0, 0], wristL: [52, 0, 0], frontPawL: [10, 0, 0],
    hindLegL: [-14, 0, 0], shinL: [26, 0, 0], hockL: [-15, 0, 0], hindPawL: [4, 0, 0], hindLegR: [-14, 0, 0], shinR: [-4, 0, 0], hockR: [10, 0, 0], hindPawR: [8, 0, 0], tailBase: [34, 0, 0], tailMid: [6, 0, 0] } };
  let pose = 'netral';
  const setPose = (nama) => { pose = nama; for (const [j, a] of awal) { j.rotation.copy(a.r); j.position.copy(a.p); const r = POSE[nama][j.name]; if (r) { j.rotation.x += r[0] * DEG; j.rotation.y += r[1] * DEG; j.rotation.z += r[2] * DEG; } } };
  /** Hidup saat diam: napas, ekor berayun, kepala menoleh pelan. */
  const update = (t) => { setPose(pose); const n = sin(t * 2.1); joints.chestGroup.scale.set(1 + .014 * n, 1 + .012 * n, 1); joints.neckGroup.rotation.x += .012 * n; joints.headGroup.rotation.y += .1 * sin(t * .8); joints.headGroup.rotation.z += .035 * sin(t * 1.3); joints.tailBase.rotation.y += .14 * sin(t * 2.4); joints.tailMid.rotation.y += .12 * sin(t * 2.4 - .8); joints.tailTip.rotation.y += .14 * sin(t * 2.4 - 1.6); joints.earL.rotation.z += .05 * max(0, sin(t * 3.1) - .9) * 8; };
  return { root: wolfRoot, joints, setPose, update, setRim: (v) => { rim.value = v ? 1 : 0; } };
}
