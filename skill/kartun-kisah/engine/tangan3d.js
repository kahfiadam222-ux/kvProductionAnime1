// Tangan 3D: telapak dan lima jari beruas dalam satu jaring, dengan pose bernama yang bisa dicampur.
// Ruang tangan: x pergelangan -> buku jari, y sisi jempol, z punggung tangan. Tangan kiri dicerminkan lewat skala y.
import * as T from './lib/three.module.js';
import { jepit, campur } from './petarung.js';
const { sin, cos, PI, max, min, abs, atan2 } = Math, V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), D = PI / 180, halus = (a, b, x) => { const t = jepit((x - a) / (b - a)); return t * t * (3 - 2 * t); };

// Pose: j = [telunjuk, tengah, manis, kelingking] masing-masing [tekuk pangkal, tekuk tengah, sebar], p = jempol [buka, silang, tekuk], a = pergelangan [putar, tengadah, miring]. Derajat.
// putar + = telapak menghadap atas, - = telapak menghadap bawah; tengadah + = punggung tangan mendekat ke lengan.
const J = (j, p, a = [0, 0, 0]) => [...j.flat(), ...p, ...a], sama = (a, b, sb = [7, 2, -3, -9]) => sb.map((s) => [a, b, s]);
export const TANGAN = {
  lemas: J([[16, 24, 5], [22, 30, 1], [28, 36, -3], [32, 40, -7]], [38, 35, 14], [-12, -6, 0]),
  siap: J([[14, 38, 8], [22, 44, 2], [30, 50, -4], [36, 54, -10]], [48, 30, 20], [-10, 10, 0]),
  kepal: J(sama(82, 98, [1, 0, -1, -2]), [42, 78, 58]),
  genggam: J([[56, 76, 2], [60, 78, 0], [64, 80, -1], [68, 80, -3]], [40, 82, 42]),
  // sesuai lembar acuan: menjulur, memanggil, terbuka, menadah, mencakar, menawarkan, menampung, bertumpu, mengulur, menunjuk, melambai, mengembang, meraih
  jangkau: J([[6, 10, 12], [14, 16, 4], [22, 22, -5], [30, 26, -14]], [58, 46, 8], [-60, -22, 0]),
  panggil: J([[24, 26, 5], [30, 30, 1], [36, 34, -3], [42, 36, -8]], [62, 10, 6], [70, 26, 0]),
  buka: J([[2, 8, 4], [2, 9, 1], [4, 10, -3], [6, 12, -7]], [58, 14, 4], [10, 38, 0]),
  tadah: J([[8, 16, 9], [12, 20, 3], [16, 24, -4], [20, 28, -12]], [66, 4, 6], [88, 10, 0]),
  cakar: J([[-6, 58, 14], [-2, 62, 5], [2, 62, -6], [6, 58, -17]], [60, 48, 38], [-70, 26, 0]),
  tawar: J([[0, 14, 7], [6, 20, 2], [14, 26, -3], [22, 32, -9]], [62, 6, 0], [48, 24, 0]),
  mangkuk: J([[34, 34, 6], [36, 36, 2], [38, 36, -3], [42, 38, -9]], [70, 8, 10], [90, 6, 0]),
  tumpu: J([[-14, 24, 16], [-12, 26, 5], [-10, 26, -7], [-8, 24, -19]], [66, 40, 12], [-80, 58, 0]),
  ulur: J([[-4, 6, 9], [2, 10, 3], [10, 16, -3], [18, 24, -10]], [44, 26, 6], [-30, 8, -6]),
  tunjuk: J([[0, 4, 2], [62, 88, 0], [70, 92, -1], [74, 92, -3]], [52, 30, 10], [-20, 4, 0]),
  lambai: J([[10, 22, 8], [20, 30, 2], [32, 38, -4], [42, 44, -10]], [54, 20, 16], [20, 20, 0]),
  kembang: J([[-10, 4, 22], [-8, 4, 7], [-8, 5, -8], [-6, 6, -25]], [74, 8, -4], [-6, 34, 0]),
  /** Telapak terbuka lebar menghadap depan, kelima jari mekar (Dalang). */
  mekar: J([[2, 10, 30], [10, 16, 4], [8, 18, -18], [4, 18, -46]], [70, 4, 4], [-90, 16, -16]),
  raih: J([[-8, 26, 19], [-4, 24, 6], [0, 26, -8], [6, 30, -23]], [72, 24, 10], [-40, 30, 0]),
  segel: J([[0, 3, 1], [0, 3, -1], [74, 94, -1], [78, 94, -3]], [40, 74, 50], [0, 6, 0]),
};
/** Nama pose, hasil campuran {a, b, k}, atau 18 angka -> 18 angka. */
export function uraiJari(q, bawaan = 'lemas') { if (q === undefined || q === null) q = bawaan; if (typeof q === 'string') { if (!TANGAN[q]) throw new Error(`Pose tangan tidak dikenal: ${q}. Pilihan: ${Object.keys(TANGAN).join(', ')}`); return TANGAN[q]; } if (Array.isArray(q)) return q; const a = uraiJari(q.a, bawaan), b = uraiJari(q.b, bawaan); return a.map((v, i) => campur(v, b[i], q.k)); }

export const JARI = [[6.1, 2.35, .05, 5.7, .98], [6.45, .80, .22, 6.4, 1.02], [6.2, -.78, .12, 5.9, .98], [5.6, -2.25, -.12, 4.6, .86]], M = 9, RP = 11, MP = 18;
const TITIK_GENGGAM = V(5.2, 0, -2.35);
export class Tangan { constructor(bh, bhKuku) { this.nr = 15; const nr = this.nr, N = (RP + 2) * MP + 5 * (nr * M), I = [], cincin = (o, r, m) => { for (let i = 0; i < r - 1; i++) for (let j = 0; j < m; j++) { const a = o + i * m + j, b = o + i * m + (j + 1) % m; I.push(a, b, a + m, b, b + m, a + m); } }; cincin(0, RP + 2, MP); for (let k = 0; k < 5; k++) cincin((RP + 2) * MP + k * nr * M, nr, M); this.pos = new Float32Array(N * 3); this.g = new T.BufferGeometry(); this.g.setAttribute('position', new T.BufferAttribute(this.pos, 3)); this.g.setAttribute('uv', new T.BufferAttribute(new Float32Array(N * 2), 2)); { const C = new Float32Array(N * 3).fill(1), o0 = (RP + 2) * MP; for (let f = 0; f < 5; f++) for (let i = 0; i < nr; i++) for (let j = 0; j < M; j++) { const k = o0 + (f * nr + i) * M + j, w = abs(sin(j / M * PI * 2)) ** 5 * (1 - i / nr * .6) * (f === 4 ? .5 : 1); C[k * 3] = 1 - .08 * w; C[k * 3 + 1] = 1 - .17 * w; C[k * 3 + 2] = 1 - .19 * w; } this.g.setAttribute('color', new T.BufferAttribute(C, 3)); } this.g.setIndex(I); this.mesh = new T.Mesh(this.g, bh); this.mesh.frustumCulled = false; this.G = new T.Group(); this.G.add(this.mesh); this.kuku = bhKuku ? [0, 1, 2, 3, 4].map((k) => { const m = new T.Mesh(new T.SphereGeometry(1, 10, 8), bhKuku); m.scale.set(k ? .50 : .60, k ? .38 : .48, .12); this.G.add(m); return m; }) : []; this.kunci = ''; }
  atur(q) { const kn = q.map((v) => v.toFixed(1)).join(); if (kn === this.kunci) return; this.kunci = kn; const { pos } = this; let k = 0; const taruh = (x, y, z) => { pos[k++] = x; pos[k++] = y; pos[k++] = z; };
    // telapak: lonjong pipih, melebar ke buku jari, bukit jempol dan sisi kelingking menonjol; ikut mencekung saat jari menekuk
    const tk = (q[0] + q[3] + q[6] + q[9]) / 4, ck = halus(5, 80, tk), sl = q[13] / 90; for (let i = -1; i <= RP; i++) { const u = jepit(i / (RP - 1)), tutup = i < 0 || i === RP ? .02 : 1, x = -1.0 + 7.5 * u, uj = (1 - .55 * halus(.80, 1, u) ** 1.5) * tutup, hy = campur(1.85, 2.98, halus(0, .62, u)) * (u > .8 ? campur(1, .93, (u - .8) / .2) : 1) * (tutup < 1 ? .02 : 1), hz = campur(1.38, 1.02, u) * uj * (u < .1 ? .9 : 1); for (let j = 0; j < MP; j++) { const a = j / MP * PI * 2, c = cos(a), s = sin(a), e = .78; let y = Math.sign(c) * abs(c) ** e * hy, z = Math.sign(s) * abs(s) ** e * hz; const bj = Math.exp(-(((u - .36) / .24) ** 2)) * halus(-.2, .8, c) * tutup, bk = Math.exp(-(((u - .38) / .30) ** 2)) * halus(.1, .9, -c) * tutup; if (s < .3) { z -= bj * (.55 + .4 * sl); z -= bk * .22; } y += bj * .45 * (1 - .4 * sl); y -= bk * .2; z -= ck * .5 * (y / 3.2) ** 2; taruh(x, y, z); } }
    const { nr } = this, tabung = (P, R, atas, kuku) => { for (let i = 0; i < nr; i++) { const t = P[min(nr - 1, i + 1)].clone().sub(P[max(0, i - 1)]).normalize(), U = atas.clone().sub(t.clone().multiplyScalar(atas.dot(t))).normalize(), W = t.clone().cross(U); for (let j = 0; j < M; j++) { const a = j / M * PI * 2, c = cos(a) * R[i], s = sin(a) * R[i]; taruh(P[i].x + U.x * c + W.x * s, P[i].y + U.y * c + W.y * s, P[i].z + U.z * c + W.z * s); } } if (kuku) { const t = P[nr - 1].clone().sub(P[nr - 4]).normalize(), U = atas.clone().sub(t.clone().multiplyScalar(atas.dot(t))).normalize(), r = R[nr - 5]; kuku.position.copy(P[nr - 4]).addScaledVector(t, -.05).addScaledVector(U, r * .90); kuku.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(t, U.clone().cross(t), U)); } };
    // tulang -> titik halus: sudut sendi dibulatkan, ujung jari membulat
    const susur = (o, arah, pj, r) => { const S = [o.clone()]; for (let i = 0; i < 3; i++) S.push(S[i].clone().addScaledVector(arah[i], pj[i])); const L = (a, b, k) => S[a].clone().lerp(S[b], k), sudut = (i, k) => { const A = L(i, i - 1, .26), B = L(i, i + 1, .26); return A.lerp(S[i], .5).lerp(S[i].clone().lerp(B, .5), k); }; const P = [L(0, 1, 0), L(0, 1, .4), L(0, 1, .74), sudut(1, .5), L(1, 2, .26), L(1, 2, .5), L(1, 2, .74), sudut(2, .5), L(2, 3, .26)], z = pj[2], e = (d) => S[2].clone().addScaledVector(arah[2], z - d * r); P.push(L(2, 3, .40), e(.95), e(.62), e(.30), e(.09), e(0)); return [P, [1.02, 1, .96, 1.03, .95, .92, .91, .97, .89, .88, .86, .74, .54, .30, .04].map((v) => v * r)]; };
    for (let f = 0; f < 4; f++) { const [x, y, z, pj, r] = JARI[f], c1 = q[f * 3] * D, c2 = q[f * 3 + 1] * D, sb = q[f * 3 + 2] * D * (1 - .8 * halus(30, 80, q[f * 3])), h = (c) => V(cos(c) * cos(sb), cos(c) * sin(sb), -sin(c)); const [P, R] = susur(V(x, y, z), [h(c1), h(c1 + c2), h(c1 + c2 * 1.68)], [pj * .45, pj * .30, pj * .25 + .3], r), pk = V(4.3, y * .9, z); P[0] = pk; P[1] = V(x, y, z).lerp(P[2], .22); tabung(P, R.map((v) => v * .80), V(sin(min(c1 + c2, 3)), 0, cos(min(c1 + c2, 3))).lerp(V(0, 0, 1), .001), this.kuku[f + 1]); }
    // jempol: tiga ruas dari bukit jempol, menyilang ke depan telapak
    { const [bk, sl, tk] = q.slice(12, 15).map((v) => v * D), d0 = V(cos(bk), sin(bk) * cos(sl), -sin(bk) * sin(sl)), n = V(.55, -.9, -.12 - .5 * sin(sl)), b = n.sub(d0.clone().multiplyScalar(n.dot(d0))).normalize(), h = (c) => d0.clone().multiplyScalar(cos(c)).addScaledVector(b, sin(c)); const [P, R] = susur(V(1.3, 1.9, -.75), [d0, h(tk * .7), h(tk * 1.5)], [2.7, 2.2, 2.0], 1.16); tabung(P, R.map((v) => v * .82), b.clone().multiplyScalar(-1).addScaledVector(V(0, 0, 1), .35), this.kuku[0]); }
    this.g.attributes.position.needsUpdate = true; this.g.computeVertexNormals(); }
  /** Lima titik ujung jari di ruang akar tokoh: telunjuk, tengah, manis, kelingking, jempol. */
  ujung(G) { G.updateMatrix(); const p = this.pos; return [0, 1, 2, 3, 4].map((f) => { const o = ((RP + 2) * MP + (f * this.nr + this.nr - 2) * M) * 3; let x = 0, y = 0, z = 0; for (let j = 0; j < M; j++) { x += p[o + j * 3]; y += p[o + j * 3 + 1]; z += p[o + j * 3 + 2]; } return V(x / M, y / M, z / M).applyMatrix4(G.matrix); }); }
}
/** Arah tangan bebas: a = arah lengan bawah, s = sisi (1 kanan, -1 kiri), q = 18 angka pose. Hasil {X, D}: arah jari dan punggung tangan. */
export function arahBebas(a, s, q, keluar = null) { let D0 = (keluar || V(0, 0, s)).clone(); D0.sub(a.clone().multiplyScalar(D0.dot(a))); if (D0.lengthSq() < .02) D0 = V(0, 1, 0).sub(a.clone().multiplyScalar(a.y)); D0.normalize(); const jm = D0.clone().cross(a).multiplyScalar(s), [pt, tg, mr] = q.slice(15).map((v) => v * D); const D1 = D0.clone().multiplyScalar(cos(pt)).addScaledVector(jm, -sin(pt)), J1 = jm.clone().multiplyScalar(cos(pt)).addScaledVector(D0, sin(pt)); const X = a.clone().multiplyScalar(cos(tg)).addScaledVector(D1, sin(tg)), D2 = D1.multiplyScalar(cos(tg)).addScaledVector(a, -sin(tg)); X.multiplyScalar(cos(mr)).addScaledVector(J1, sin(mr)).normalize(); return { X, D: D2 }; }
/** Arah tangan menggenggam batang ber-arah G (ke mata senjata, sisi jempol): pergelangan menekuk sejauh wajar, lalu lengan memutar bila bilah turun melewati lengan. */
export function arahGenggam(a, G, s) { const ap = a.dot(G), q = a.clone().addScaledVector(G, -ap), r = q.length(), ps = jepit(Math.acos(jepit(ap, -1, 1)), 60 * D, 120 * D); // jari menyeberangi batang searah lengan bawah; bila lengan sejajar batang, telapak membuka ke sisi luar
  const Z = V(0, 0, s).addScaledVector(G, -s * G.z); if (r > 1e-6) q.multiplyScalar(1 / r); q.multiplyScalar(halus(.02, .42, r)).addScaledVector(Z, .55 * (1 - halus(.05, .5, r))); if (q.lengthSq() < 1e-6) q.copy(Z); q.normalize(); const X = G.clone().multiplyScalar(cos(ps)).addScaledVector(q, sin(ps)).normalize(), T1 = G.clone().sub(X.clone().multiplyScalar(G.dot(X))).normalize(), D1 = X.clone().cross(T1).multiplyScalar(s); return { X, D: D1 }; }
/** Pasang grup tangan supaya titik genggam (w = 1) atau tengah telapak (w = 0) jatuh di p. Mengembalikan letak pergelangan. */
export function pasangTangan(G, p, X, D1, s, w, z = 1, tk = TITIK_GENGGAM) { const Y = D1.clone().cross(X).normalize(), Z = X.clone().cross(Y), m = new T.Matrix4().makeBasis(X, Y, Z); G.quaternion.setFromRotationMatrix(m); G.scale.set(z, z * s, z); const o = V(campur(4.4, tk.x, w), 0, campur(0, tk.z, w)).multiplyScalar(z).applyMatrix4(m); G.position.copy(p).sub(o); return G.position.clone(); }
void max; void min;
