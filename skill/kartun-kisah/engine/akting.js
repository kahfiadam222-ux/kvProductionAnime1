// Akting: gerak tokoh di luar laga. Pose kunci dengan ancang-ancang, hentakan, lalu tahan. Langkah dihitung dari jarak tempuh, jadi telapak tidak pernah meluncur.
import { pose, campurPose, luwes, jepit, campur, halus } from './petarung.js';
import { lari } from './gerak80.js'; import { lariAnime, LANGKAH } from './lari_anime.js';
const { sin, cos, PI, max, min, abs, floor, hypot } = Math;
const P = (o) => pose({ zl: 13, zr: 13, jl: 'lemas', jr: 'lemas', ...o });
/** Satu telapak: fase f; terangkat dan maju saat cos f > 0, menapak lurus ke belakang selebihnya. */
export const telapak = (f, L, angkat = 9) => { const u = ((f + PI / 2) / (2 * PI) % 1 + 1) % 1; return u < .5 ? [-L * cos(u * 2 * PI), angkat * sin(u * 2 * PI)] : [L * (1 - (u - .5) * 4), 0]; };
export const AKTING = {
  tegak: P({ hy: 91.4, kl: [-9, 0], kr: [9, 0], tl: [-14, 84], tr: [14, 84], alis: .3 }),
  santai: P({ hy: 82, kl: [-12, 0], kr: [18, 0], tl: [-18, 80], tr: [14, 92], pd: .15, alis: -.2, mulut: .15 }),
  ancang: P({ hy: 70, hx: -6, cd: .20, kl: [-26, 0], kr: [20, 0], tl: [-34, 88], tr: [-20, 84], pd: .3, alis: .6 }),
  sapa: P({ hy: 84, cd: -.06, kl: [-14, 0], kr: [15, 0], tl: [-20, 80], tr: [32, 158], zr: 24, jr: 'buka', alis: -.5, mulut: .7, kp: .06 }),
  sapa2: P({ hy: 83, cd: -.04, kl: [-14, 0], kr: [15, 0], tl: [-20, 80], tr: [16, 162], zr: 28, jr: 'buka', alis: -.5, mulut: .7, kp: -.02 }),
  tunjuk: P({ hy: 77, hx: 6, cd: .16, kl: [-28, 0], kr: [24, 0], tl: [-30, 92], tr: [60, 126], jr: 'tunjuk', pd: .4, alis: .8, mulut: .7 }),
  tunjukBalik: P({ hy: 78, hx: -4, cd: -.02, kl: [-26, 0], kr: [22, 0], tl: [-52, 120], tr: [16, 96], jl: 'tunjuk', pd: -.5, alis: .7, mulut: .6 }),
  pikir: P({ hy: 81, hx: -2, cd: .06, kl: [-16, 0], kr: [18, 0], tl: [20, 104], tr: [17, 134], zl: 2, zr: 5, jr: 'siap', kp: -.10, alis: .7 }),
  paham: P({ hy: 85, cd: -.08, kl: [-14, 0], kr: [14, 0], tl: [-22, 84], tr: [8, 160], zr: 35, er: [-.1, -.6, 1, .9], jr: 'tunjuk', kp: .10, alis: -.6, mulut: .8, mata: 1.15 }),
  dengar: P({ hy: 80, hx: 4, cd: .16, kl: [-18, 0], kr: [18, 0], tl: [-14, 82], tr: [19, 142], zr: 16, jr: 'buka', kp: -.06, alis: .1 }),
  lerai: P({ hy: 74, cd: .02, kl: [-28, 0], kr: [28, 0], tl: [-54, 122], tr: [54, 124], jl: 'buka', jr: 'buka', alis: .7, mulut: .8 }),
  jabat: P({ hy: 80, hx: 4, cd: .12, kl: [-22, 0], kr: [20, 0], tl: [-20, 84], tr: [48, 102], jr: 'ulur', alis: -.4, mulut: .4 }),
  karung: P({ hy: 78, cd: -.05, kl: [-18, 0], kr: [18, 0], tl: [38, 92], tr: [29, 90], zl: 8, zr: 13, jl: 'buka', jr: 'buka', alis: .2 }),
  karungAyun: P({ hy: 66, hx: -12, cd: .16, kl: [-36, 0], kr: [22, 0], tl: [12, 70], tr: [3, 68], zl: 8, zr: 13, pd: .35, jl: 'buka', jr: 'buka', alis: .7 }),
  lempar: P({ hy: 82, hx: 12, cd: .16, kl: [-38, 0], kr: [26, 0], tl: [58, 118], tr: [54, 113], zl: 10, zr: 13, pd: -.2, jl: 'buka', jr: 'buka', alis: .2, mulut: .7 }),
  siapTangkap: P({ hy: 76, cd: .06, kl: [-24, 0], kr: [22, 0], tl: [44, 106], tr: [40, 102], zl: 9, zr: 13, jl: 'buka', jr: 'buka', alis: -.3, mulut: .4 }),
  tangkap: P({ hy: 64, hx: -9, cd: -.06, kl: [-34, 0], kr: [22, 0], tl: [30, 84], tr: [22, 81], zl: 8, zr: 13, jl: 'buka', jr: 'buka', alis: -.3, mulut: .8 }),
  jongkok: P({ hx: -4, hy: 38, cd: .36, kp: -.15, kl: [-30, 0], kr: [20, 0], tl: [6, 58], tr: [38, 22], jr: 'siap', alis: .7 }),
  duduk: P({ hx: -4, hy: 44, cd: .10, kl: [-26, 0], kr: [24, 0], tl: [22, 62], tr: [26, 64], alis: .1 }),
  riang: P({ hy: 80, ay: 24, cd: -.08, kl: [-16, 14], kr: [12, 22], tl: [-26, 160], tr: [30, 164], jl: 'kepal', jr: 'kepal', alis: -.7, mulut: 1 }),
  tepuk: P({ hy: 82, kl: [-14, 0], kr: [14, 0], tl: [30, 120], tr: [34, 122], zl: 13, zr: 13, jl: 'buka', jr: 'buka', alis: -.5, mulut: .6 }),
  tepuk2: P({ hy: 81, kl: [-14, 0], kr: [14, 0], tl: [32, 120], tr: [34, 120], zl: 2, zr: 2, jl: 'buka', jr: 'buka', alis: -.5, mulut: .8 }),
  rem: P({ hy: 62, hx: -14, cd: -.22, kl: [-36, 0], kr: [36, 0], tl: [-46, 116], tr: [34, 124], jl: 'kembang', jr: 'kembang', kp: .1, alis: .4, mulut: .4 }),
  kaget: P({ hy: 80, hx: -10, cd: -.20, kl: [-30, 0], kr: [12, 0], tl: [24, 126], tr: [32, 122], jl: 'kembang', jr: 'kembang', kp: .12, alis: -.9, mulut: .9, senyum: -.5, mata: 1.25 }),
  tahanDiri: P({ hy: 80, hx: -4, cd: -.06, kl: [-22, 0], kr: [16, 0], tl: [36, 112], tr: [42, 108], jl: 'buka', jr: 'buka', alis: -.8, mulut: .7, senyum: -.5 }),
  lesu: P({ hy: 91.4, kl: [-9, 0], kr: [9, 0], cd: .02, kp: -.3, tl: [-13, 83], tr: [13, 83], alis: -.9, senyum: -.9, mata: .4 }),
  heran: P({ hy: 91.4, kl: [-9, 0], kr: [9, 0], tl: [-15, 85], tr: [15, 85], alis: -.9, mulut: .5, senyum: -.3, mata: 1.25 }),
  tengadah: P({ hy: 83, cd: -.14, kp: .34, kl: [-16, 0], kr: [16, 0], tl: [-20, 78], tr: [20, 80], alis: -.6, mulut: .5, senyum: 0, mata: 1.2 }),
  tegap: P({ hy: 80, hx: 2, cd: .04, kl: [-28, 0], kr: [22, 0], tl: [-26, 84], tr: [24, 86], jl: 'kepal', jr: 'kepal', kp: -.06, alis: 1 }),
  sibak: P({ hy: 81, cd: -.06, kl: [-24, 0], kr: [18, 0], tl: [-54, 122], tr: [20, 96], jl: 'kembang', pd: -.45, alis: .6 }),
  pinggang: P({ hy: 91.4, kl: [-9, 0], kr: [9, 0], tl: [-13, 85], tr: [13, 85], alis: .1 }),
  hormat: P({ hy: 78, cd: .30, kp: -.12, kl: [-16, 0], kr: [12, 0], tl: [18, 108], tr: [20, 106], zl: 3, zr: 3, jl: 'buka', jr: 'buka', alis: -.2, mata: .3 }),
  anggun: P({ hy: 84, cd: -.03, kl: [-9, 0], kr: [10, 0], tl: [14, 92], tr: [16, 90], zl: 4, zr: 4, alis: -.2, mulut: .2 }),
  belai: P({ hy: 83, cd: .02, kl: [-11, 0], kr: [14, 0], tl: [12, 92], tr: [36, 106], zl: 5, zr: 30, jr: 'ulur', alis: -.4, mulut: .3 }),
  baca: P({ hy: 91.4, cd: 0, kp: -.22, kl: [-9, 0], kr: [9, 0], tl: [30, 122], tr: [32, 120], zl: 15, zr: 15, jl: 'genggam', jr: 'genggam', alis: .3 }),
  kacamata: P({ hy: 83, cd: .02, kp: -.06, kl: [-15, 0], kr: [15, 0], tl: [-16, 80], tr: [12, 146], zr: 23, er: [.1, -.7, 1, .9], jr: 'tunjuk', alis: .6 }),
  paluAtas: P({ hy: 80, hx: -4, cd: -.12, kl: [-26, 0], kr: [22, 0], tl: [32, 96], tr: [4, 152], th: 2.1, alis: .8, mulut: .3 }),
  paluKena: P({ hy: 64, hx: 8, cd: .40, kl: [-34, 0], kr: [26, 0], tl: [36, 72], tr: [48, 76], th: -.35, alis: 1, mulut: .7 }),
  cicip: P({ hy: 84, cd: -.08, kp: .06, kl: [-14, 0], kr: [14, 0], tl: [-18, 82], tr: [22, 137], th: 2.6, alis: -.4, mata: .3 }),
  bungaUlur: P({ hy: 78, hx: 6, cd: .18, kl: [-24, 0], kr: [22, 0], tl: [-20, 84], tr: [54, 116], jr: 'genggam', alis: -.6, mulut: .6 }),
  bungaDada: P({ hy: 82, cd: 0, kl: [-14, 0], kr: [14, 0], tl: [-16, 80], tr: [24, 110], jr: 'genggam', alis: -.4, mulut: .2 }),
  tolakHalus: P({ hy: 81, hx: -5, cd: -.08, kl: [-20, 0], kr: [12, 0], tl: [-14, 82], tr: [34, 122], jr: 'buka', kp: -.1, alis: -.5 }),
  geleng: P({ hy: 80, hx: -2, cd: .08, kl: [-18, 0], kr: [18, 0], tl: [-24, 90], tr: [26, 92], jl: 'buka', jr: 'buka', kp: -.2, alis: -.6, mulut: .4, senyum: -.4 }),
  sinis: P({ hy: 82, cd: -.10, kp: .08, kl: [-20, 0], kr: [16, 0], tl: [22, 106], tr: [24, 100], zl: -8, zr: -8, pd: .2, alis: 1, mulut: .1 }),
  gulung: P({ hy: 52, cd: .8, kp: .5, kl: [14, 30], kr: [22, 36], tl: [28, 58], tr: [30, 64], jl: 'kepal', jr: 'kepal' }),
  mendarat: P({ hy: 36, cd: .50, kp: .15, kl: [-32, 0], kr: [22, 0], tl: [-40, 72], tr: [30, 8], zr: 20, jr: 'tumpu', jl: 'ulur', alis: .8 }),
};
const nilai = (J, t) => { if (t <= J[0][0]) return J[0][1]; for (let i = 1; i < J.length; i++) if (t < J[i][0]) { const u = (t - J[i - 1][0]) / (J[i][0] - J[i - 1][0]), m = J[i][2]; return campur(J[i - 1][1], J[i][1], m === 'cepat' ? 1 - (1 - u) ** 3 : m === 'lurus' ? u : m === 'jatuh' ? u * u : m === 'naik' ? 1 - (1 - u) ** 2 : u * u * (3 - 2 * u)); } return J[J.length - 1][1]; };
/** laku: [[t, nama pose, gerak, ubahan]]; pindah: [[t, meter, gerak]] menggeser badan dari x; lompat: [[t, meter, gerak]]; putar: [[t, radian, gerak]] (salto). */
export function siapLaku(o, r, dur) {
  const J = o.laku.map(([t, n, m, u]) => { if (typeof n === 'string' && !AKTING[n]) throw new Error('Pose akting tidak dikenal: ' + n + '. Pilihan: ' + Object.keys(AKTING).join(', ')); const b = typeof n === 'string' ? AKTING[n] : P(n); return [t, u ? { ...b, ...u } : { ...b }, m]; }), X = o.pindah, h = 1 / 96, S = [0], ar = o.arah || 1; for (let i = 1; i < J.length; i++) if (!(J[i][0] > J[i - 1][0])) throw new Error(`laku harus urut waktu: ${o.laku[i - 1]} lalu ${o.laku[i]}`);
  if (X) for (let t = h; t <= dur + 1; t += h) S.push(S[S.length - 1] + (nilai(X, t) - nilai(X, t - h)) * ar);
  const dx = (t) => (X ? nilai(X, t) : 0), y = (t) => (o.lompat ? nilai(o.lompat, t) : 0), jarak = (t) => S[max(0, min(S.length - 1, Math.round(t / h)))] || 0;
  const st = (t) => { t = max(0, t); const s = luwes(J, t, { id: o.tokoh, fase: r * 6, napas: .8, raut: o.raut }), n = 0; s.hy += .5 * n; s.cd += .008 * n; s.tl[1] += .5 * n; s.tr[1] += .5 * n; if (o.putar) s.r = nilai(o.putar, t);
    if (X && y(t) < .01 && !(o.seret || []).some(([a, b]) => t >= a && t < b)) { const v = (dx(t + .04) - dx(t - .04)) / .08 * ar, k = halus(.15, .55, abs(v)); if (k > .01) { let g; const lr = halus(1.5, 2.1, v); if (lr > .5) { g = o.lari ? lariAnime(jarak(t) / LANGKAH + (o.faseLari || 0), o.lari) : lari(jarak(t) / 1.91); if (o.barang) { g.tl = s.tl; g.tr = s.tr; } } else { const f = jarak(t) / 1.10 * 2 * PI, L = 27.5; g = { ...s, lurus: .8, hy: 81 + abs(cos(f)) * 2, kl: telapak(f, L), kr: telapak(f + PI, L), cd: s.cd + .05 * v }; if (!o.barang) { g.tl = [s.tl[0] * .3 - 20 * sin(f), 81]; g.tr = [s.tr[0] * .3 + 20 * sin(f), 82]; if (o.lari) { /* jalan ala anime: siku menekuk saat tangan maju, bahu melawan pinggul, kepala menyusul badan */ const n = sin(f - .35), m = sin(f - .7); g.tl = [-27 * n - 2, -27 * n + 14 + 16 * max(0, -m)]; g.tr = [27 * n - 2, 27 * n + 14 + 16 * max(0, m)]; g.pd = (s.pd || 0) + .20 * n; g.mr = (s.mr || 0) + .035 * n; g.kp = (s.kp || 0) + .05 * cos(2 * f - .9); g.hy = 82 + 3 * abs(cos(f)); } } } const w = campurPose(s, g, k); w.mata = s.mata; if (s.th !== undefined && o.lari !== 'pedang') w.th = s.th; return w; } } return s; };
  return { st, dx, y, cepat: (t) => { if (X && abs(dx(t + .02) - dx(t - .02)) / .04 > .5) return true; return J.some(([a, , m], i) => i && m === 'cepat' && t >= J[i - 1][0] - .02 && t < a + .12); } }; }
/** Titik karung yang dipeluk: bertumpu di kedua telapak. Kembalikan [x, y, sudut] cm di ruang tokoh. */
export function peluk(st, R, hr) { const T = (n, z) => [R[n][0] * cos(hr) + (n === 'tl' ? 1 : -1) * z * sin(hr), R[n][1]], A = T('tl', st.zl ?? 12), B = T('tr', st.zr ?? 12); return [(A[0] + B[0]) / 2 + 1, (A[1] + B[1]) / 2 + 13, max(-.35, min(.35, (A[1] - B[1]) * .02 - (st.cd || 0) * .5))]; }
/** Lemparan: dari tangan pelempar ke tangan penangkap, melengkung karena gravitasi, berputar sekali dan tiba tepat di sudut tangkapan. */
function lintasan(b, t) { const [t0, t1] = b.lempar, a = b._a ||= b._dari(t0), z = b._z ||= b._ke(t1), u = min(1, max(0, (t - t0) / (t1 - t0))), h = (b.busur ?? 24); return [campur(a[0], z[0], u), campur(a[1], z[1], u) + 4 * h * u * (1 - u), campur(a[2], z[2] - 2 * PI * (b.putaran ?? 1), u)]; }
/** Benda yang benar-benar menempel di tangan: [{jenis, dari, sampai, terbang: [t0, t1, dx, dy]}]. dx, dy dalam cm terhadap tokoh. */
export function gambarBarang(S, o, R, st, t, hr, garis, elip, lapis = 1) { const T = (n, z) => [R[n][0] * cos(hr) + (n === 'tl' ? 1 : -1) * z * sin(hr), R[n][1]], A = T('tl', st.zl ?? 12), B = T('tr', st.zr ?? 12);
  for (const b of [].concat(o.barang || [])) { const [t0, t1] = b.terbang || [1e9, 1e9]; if ((b.jenis === 'karung' && !(b.lempar && t >= b.lempar[0]) ? 0 : 1) !== lapis) continue; if (b.lempar && t >= b.lempar[1]) continue; if (t < (b.dari ?? -1) || t > (b.sampai ?? (b.terbang ? t1 : 1e9))) continue; let x = (A[0] + B[0]) / 2, y = (A[1] + B[1]) / 2, a = Math.atan2(B[1] - A[1], max(8, abs(B[0] - A[0]))) * .5; if (b.tangan === 'kanan' || b.jenis === 'bunga') [x, y] = B; if (t > t0) { b._0 ??= null; const u = (t - t0) / (t1 - t0); x = campur(b.asal?.[0] ?? 50, b.terbang[2], u); y = campur(b.asal?.[1] ?? 122, b.terbang[3], u) + 4 * (b.busur ?? 26) * u * (1 - u); a = -u * 5; }
    if (b.jenis === 'karung') [x, y, a] = b.lempar && t >= b.lempar[0] ? lintasan(b, t) : peluk(st, R, hr);
    if (b.jenis === 'karung') S.di([x, y], a, () => { S.isi(S.jl((q) => { q.moveTo(-19, 9); q.quadraticCurveTo(-23, -14, -12, -17); q.lineTo(12, -17); q.quadraticCurveTo(23, -14, 19, 9); q.quadraticCurveTo(9, 13, 6, 12); q.quadraticCurveTo(0, 21, -6, 12); q.quadraticCurveTo(-9, 13, -19, 9); q.closePath(); }), '#d2b67e', { x: 0, y: -2, lb: 2 }); garis(S.c, [[-6, 12], [6, 12]], 2, '#7c4f2a'); });
    else if (b.jenis === 'gulungan') { S.isi(S.jl((q) => { q.moveTo(A[0], A[1] + 13); q.lineTo(B[0], B[1] + 13); q.lineTo(B[0], B[1] - 11); q.lineTo(A[0], A[1] - 11); q.closePath(); }), '#efe2bd', { x, y, lb: 1.5 }); for (let i = 0; i < 4; i++) garis(S.c, [[campur(A[0], B[0], .18), campur(A[1], B[1], .18) + 8 - i * 5], [campur(A[0], B[0], i === 3 ? .55 : .82), campur(A[1], B[1], i === 3 ? .55 : .82) + 8 - i * 5]], .9, '#8a7050'); for (const q of [A, B]) garis(S.c, [[q[0], q[1] - 14], [q[0], q[1] + 16]], 2.6, '#7c4f2a'); }
    else if (b.jenis === 'bunga') S.di([x, y], (b.sudut ?? -.15) + (b.layu ? 1.9 * halus(b.layu, b.layu + .3, t) : 0), () => { garis(S.c, [[0, -5], [0, 20]], 1.8, '#4f8436'); for (let i = 0; i < 5; i++) { const q = i / 5 * 2 * PI; elip(S, 4.8 * cos(q), 24 + 4.8 * sin(q), 3.6, 3.6, '#e0484a'); } elip(S, 0, 24, 2.6, 2.6, '#ffd460'); });
    else throw new Error('Barang tidak dikenal: ' + b.jenis); } }
