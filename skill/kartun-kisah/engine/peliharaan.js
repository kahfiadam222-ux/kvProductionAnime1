// Peliharaan: serigala yang ikut berevolusi. n = 1 anak serigala putih, 2 agak besar putih keemasan, 3 roh emas setinggi tuannya. Menghadap +x, telapak di y = 0.
import * as T from './lib/three.module.js';
/** Wujud roh: badan emas tembus cahaya (tepi lebih terang), mata tetap menyala. Lapisan kedalaman dulu supaya sambungan bola tidak terlihat. */
function jadiRoh(isi, mata) {
  const roh = new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'varying vec3 vn; varying vec3 vp; varying float vy; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.); vn = normalize(normalMatrix * normal); vp = p.xyz; vy = (modelMatrix * vec4(position, 1.)).y; gl_Position = projectionMatrix * p; }', fragmentShader: 'varying vec3 vn; varying vec3 vp; varying float vy; void main(){ float tepi = pow(1. - abs(dot(normalize(vn), normalize(-vp))), 1.6); vec3 c = mix(vec3(1., .82, .22), vec3(1., 1., .86), tepi); float a = (.62 + .38 * tepi) * (.93 + .07 * sin(vy * .35)) * smoothstep(62., 120., vy); gl_FragColor = vec4(c, a); }' });
  const dalam = new T.MeshBasicMaterial({ colorWrite: false }), daftar = []; isi.traverse((m) => { if (m.isMesh && m.material !== mata) daftar.push(m); });
  for (const m of daftar) { const d = new T.Mesh(m.geometry, dalam); d.renderOrder = 5; m.add(d); m.material = roh; m.renderOrder = 6; }
}
export function serigalaKecil(bahan, n = 1) {
  const { sin, cos, PI, max, min } = Math, TAU = PI * 2, V = (q) => new T.Vector3(...q), akar = new T.Group(), isi = new T.Group(); akar.add(isi);
  const pilih = (a) => a[n - 1], bulu = bahan(pilih(['#eef0f6', '#fbedc4', '#ffd860']), { kasar: .82 }), muda = bahan(pilih(['#ffffff', '#fffaec', '#fff0b0']), { kasar: .85 }), tua = bahan(pilih(['#c3c9d8', '#e8bb4c', '#d9a32c']), { kasar: .75 }), ujung = bahan(pilih(['#dfe4f2', '#f6c65a', '#ffe070']), { kasar: .8 });
  const hitam = bahan('#1b1720', { kasar: .35 }), taring = bahan('#fffdf6', { kasar: .3 }), lidah = bahan('#c8505a', { kasar: .5 }), mata = bahan('#ffb428', { kasar: .1, nyala: '#ff7a14', kNyala: .9 }), emas = bahan('#eab53c', { kasar: .22, logam: .8 });
  /** Tabung mulus sepanjang titik P dengan jari-jari r(u); pipih = perbandingan tebal ke samping. */
  const urat = (P, r, b, p = isi, pipih = 1, m = 14, nn = 22) => { const kv = new T.CatmullRomCurve3(P.map(V)), F = kv.computeFrenetFrames(nn, false), Q = [], I = []; for (let i = 0; i <= nn; i++) { const u = i / nn, c = kv.getPointAt(u), R = max(.05, r(u)); for (let j = 0; j <= m; j++) { const a = j / m * TAU, x = F.normals[i].x * cos(a) + F.binormals[i].x * sin(a), y = F.normals[i].y * cos(a) + F.binormals[i].y * sin(a), z = F.normals[i].z * cos(a) + F.binormals[i].z * sin(a); Q.push(c.x + x * R, c.y + y * R, c.z + z * R * pipih); if (i < nn && j < m) { const o = i * (m + 1) + j; I.push(o, o + 1, o + m + 1, o + m + 1, o + 1, o + m + 2); } } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(Q, 3)); g.setIndex(I); g.computeVertexNormals(); const M = new T.Mesh(g, b); p.add(M); return M; };
  const bola = (x, y, z, sx, sy, sz, b, p = isi) => { const m = new T.Mesh(new T.SphereGeometry(1, 20, 14).scale(sx, sy, sz), b); m.position.set(x, y, z); p.add(m); return m; };
  /** Helai bulu runcing melengkung dari pangkal a ke ujung c. */
  const helai = (a, c, tebal, b, p = isi, lekuk = 2.2) => urat([a, [(a[0] + c[0]) / 2, (a[1] + c[1]) / 2 + lekuk, (a[2] + c[2]) / 2], c], (u) => tebal * (1 - u) ** .8 * (.55 + .45 * min(1, u * 4)), b, p, .7, 8, 8);
  const anak = n === 1;
  // badan: pinggul ramping, dada dalam
  urat([[-20, 29, 0], [-12, 31, 0], [-2, 29, 0], [8, 30, 0], [14, 33, 0]], (u) => 3 + 8.6 * sin(PI * (.14 + u * .76)) + 2.4 * u, bulu, isi, .82, 20, 26);
  // kaki panjang: depan lurus dengan satu cakar terangkat, belakang bersiku
  const kaki = (P, z, tebal) => { urat(P.map(([x, y]) => [x, y, z]), (u) => tebal * (1 - u) ** 1.5 + 1.75, bulu, isi, .85); const [x, y] = P[P.length - 1]; bola(x + 1.6, y - .2, z, 3.6, 2.2, 2.7, muda); for (const s of [-1, 0, 1]) bola(x + 4.4, y - .8, z + s * 1.5, 1.2, 1.1, .8, muda); };
  kaki([[8, 30], [10, 18], [10, 9], [11, 2.2]], 5.6, 4.2); kaki([[8, 30], [13, 19], [20, 15], [17, 7]], -5.6, 4.2);
  for (const [s, gs] of [[1, 0], [-1, 6]]) kaki([[-15, 30], [-9 + gs * .4, 19], [-19 + gs, 10], [-14 + gs, 2.2]], s * 5.4, 6.4);
  // ekor mengembang, naik tinggi di belakang
  const ek = new T.Group(); ek.position.set(-20, 31, 0); isi.add(ek);
  urat([[0, 0, 0], [-10, 1, 0], [-18, 9, 0], [-20, 21, 0], [-16, 32, 0], [-19, 42, 0]], (u) => 2.2 + 8 * sin(PI * min(1, u * .9)) ** 1.3 * (u < .85 ? 1 : (1 - u) / .15), muda, ek, .7, 18, 30);
  for (const [x, y, dx, dy] of [[-12, 0, -11, 1], [-21, 9, -10, 6], [-25, 20, -7, 10], [-23, 30, -4, 11], [-13, 27, 6, 10], [-12, 17, 6, 8]]) for (const s of [1, -1]) helai([x, y, s * 3.4], [x + dx, y + dy, s * 1.4], 3.4, x < -20 ? ujung : muda, ek);
  // surai dada dan tengkuk: lapisan helai runcing
  const R = n === 1 ? .62 : n === 2 ? .85 : 1;
  bola(12, 33, 0, 8.6, 11, 9.4, muda);
  for (let lap = 0; lap < 3; lap++) for (let i = 0; i < 13; i++) { const a = (i + (lap % 2) * .5) / 13 * TAU, ca = cos(a), sa = sin(a), pa = [15 - lap * 5.2 - 2 * max(0, -ca), 36 + ca * (7.6 + lap * .7) + lap * 1.4, sa * (7.4 + lap * .5)], pj = (8 + lap * 2 + 5 * max(0, -ca)) * R; helai(pa, [pa[0] - pj * (.45 + .4 * max(0, ca)), pa[1] + ca * pj * .55 - pj * .42, pa[2] + sa * pj * .42], 4.4 * (.7 + .3 * R), (i + lap) % 4 ? bulu : muda, isi, 1.4); }
  // kepala
  const kp = new T.Group(); kp.position.set(17, 45, 0); if (anak) kp.scale.setScalar(1.22); isi.add(kp);
  urat([[-7, -9, 0], [-2, -2, 0], [2, 1, 0]], (u) => 8 - 1.5 * u, bulu, kp);
  bola(2, 2, 0, 8.6, 8, 8.4, bulu, kp);
  urat([[5, 2, 0], [12, .2, 0], [19.5, -.2, 0]], (u) => 5.4 - 3.2 * u, bulu, kp, .92);
  urat([[6, -1.6, 0], [12, -2.4, 0], [18, -2.2, 0]], (u) => 4 - 2.6 * u, muda, kp, .95);
  urat([[5, -4.6, 0], [11, -6.8, 0], [16, -6.6, 0]], (u) => 3 - 1.9 * u, muda, kp, .9);
  urat([[7, -4, 0], [12, -5, 0], [15, -4.8, 0]], (u) => 1.6 - u, lidah, kp, 1.4);
  bola(20.2, .6, 0, 2.1, 1.8, 2.3, hitam, kp);
  for (const s of [1, -1]) { urat([[19, -2.4, s * 1.2], [13, -3.4, s * 3.4], [7, -3.2, s * 4.6]], () => .45, hitam, kp);
    for (const [x, t] of [[15.6, 2.6], [11.6, 1.6]]) { const g = new T.Mesh(new T.ConeGeometry(.6, t, 8), taring); g.position.set(x, -3.2 - t / 2 + .4, s * 2.3); g.rotation.x = PI; kp.add(g); }
    const e = bola(9.1, 3.8, s * 6, 2.5, 1.35, 1.5, mata, kp); e.rotation.set(0, s * .5, .3); bola(10.4, 3.9, s * 6.9, .45, 1.15, .45, hitam, kp);
    urat([[6, 5, s * 7.2], [9.4, 6.2, s * 6.8], [13, 4.2, s * 4.6]], (u) => 1 - .5 * u, hitam, kp);
    const tl = new T.Group(); tl.position.set(-.5, 8, s * 5); tl.rotation.set(s * .34, 0, .16); kp.add(tl);
    urat([[0, 0, 0], [-.6, 7, 0], [-2.4, 14, 0]], (u) => 4.6 * (1 - u) ** .9, bulu, tl, .65, 12, 14);
    urat([[1.6, .6, 0], [1.2, 6, 0], [-1.2, 11.6, 0]], (u) => 2.7 * (1 - u) ** .9, hitam, tl, .65, 10, 12);
    for (const [a, c, t] of [[[2, -2, s * 7], [-9, -7, s * 12], 3.6], [[4, -4, s * 5.6], [-4, -12, s * 9], 3.2], [[-2, 3, s * 7.6], [-13, 2, s * 10], 3]]) helai(a, c, t, muda, kp); }
  for (const [x, y, x2, y2] of [[2, 9, -9, 11], [-2, 7, -14, 6], [-4, 3, -15, -1]]) helai([x, y, 0], [x2, y2, 0], 3.8, bulu, kp);
  if (n >= 2) { const k = new T.Mesh(new T.TorusGeometry(8.6, .9, 8, 34), emas); k.position.set(16, 37.5, 0); k.rotation.set(PI / 2, -.75, 0); k.rotation.order = 'YXZ'; isi.add(k); bola(24, 30, 0, 1.8, 2.6, 1.8, emas); }
  isi.scale.setScalar(pilih([.52, .72, 1.75]));
  if (n >= 3) jadiRoh(isi, mata);
  return { grup: akar, atur(t, H, lantai = 0, tampil = true) { akar.visible = tampil; if (n >= 3) akar.position.set(H.x - 80, lantai + 72 + 4 * sin(t * 1.4), 10); else akar.position.set(H.x - 4 - n * 7, lantai, 36 + n * 11); ek.rotation.x = .2 * sin(t * 3.4); ek.rotation.z = .07 * sin(t * 2.1); kp.rotation.y = -.34 + .12 * sin(t * .9); kp.rotation.z = .05 * sin(t * 1.7); isi.position.y = .5 * sin(t * 2.6); } };
}
