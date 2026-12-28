// 50 gerakan latihan yang bisa dipakai semua tokoh lewat tokoh.rangkai, misalnya {"id":"kai","rangkai":"jalan_santai"}.
// Semua angka cm, menghadap +x. Tiap rangkaian berawal dan berakhir di sikap yang sama, jadi bisa diulang tanpa loncatan.
// Periksa dengan: node scripts/periksa_gerak.mjs
import { pose as P } from './petarung.js';
import { GERAK80 as G, RANGKAI } from './gerak80.js';
const { sin, cos, PI, max } = Math;

// ---------- JALAN: telapak menapak bergerak mundur rata, telapak yang berayun terangkat lalu maju. ----------
const kaki = (p, S, L, N) => { p = ((p % 1) + 1) % 1; if (p < N) return [S * (.5 - p / N), 0]; const u = (p - N) / (1 - N), v = u * u * (3 - 2 * u), m = S / N * (1 - N); return [-S / 2 + S * v - m * u * (1 - u) * (1 - 2 * u), L * sin(PI * u) ** 1.3]; };
/** S panjang langkah, L angkatan kaki, T detik satu siklus, N bagian menapak. Laju maju = S / (N * T) cm/dtk. */
const jalan = ({ S = 44, L = 13, T = 1.05, N = .6, hy = 88, naik = 1.4, ayun = 19, lengan = 67, tekukDepan = 4, cd = .06, lebar = 0, n = 3, ubah, ...o }) => {
  const J = [], K = 40;
  for (let i = 0; i <= n * K; i++) { const f = i / K, c = cos(2 * PI * f), c2 = cos(4 * PI * f), s = sin(2 * PI * f);
    const Y = hy - naik * c2, ay1 = (x) => { const th = Math.asin(x / lengan), r = lengan - tekukDepan * max(0, x) / max(1, ayun); return [43.5 * sin(cd) + r * sin(th), Y + 43.5 * cos(cd) - r * cos(th)]; }; const p = { hx: 0, hy: Y, cd, kp: .02 * c2, pd: -.12 * c, kr: kaki(f, S, L, N), kl: kaki(f + .5, S, L, N), zkl: lebar, zkr: lebar, tl: ay1(ayun * c), tr: ay1(-ayun * c), zl: 17, zr: 17, jl: 'lemas', jr: 'lemas', ...o };
    J.push([f * T, P(ubah ? ubah(p, f, c, s) : p), 'lurus']); }
  return J;
};
export const LAJU = {};
const J = (nama, o) => { LAJU[nama] = +(((o.S ?? 44) / ((o.N ?? .6) * (o.T ?? 1.05))) / 100 * (o.mundur ? -1 : 1)).toFixed(3); const r = jalan(o); return o.mundur ? r.map(([t], i) => [t, r[r.length - 1 - i][1], 'lurus']) : r; };

// ---------- DASAR ----------
/** Berdiri santai; semua gerak tangan berangkat dari sini. */
const B = P({ hx: 0, hy: 85, kl: [-7, 0], kr: [9, 0], zkl: 1, zkr: 1, tl: [-2, 61], tr: [4, 61], zl: 17, zr: 17, jl: 'lemas', jr: 'lemas', alis: .2 });
const b = (o = {}) => ({ ...B, ...o });
/** Kuda-kuda tarung. */
const C = { ...G['C-02'], hx: 0, tl: [56, 110], tr: [45, 101], bkl: .25, bkr: .25 }, c = (o = {}) => ({ ...C, ...o });
/** Rangkai dari B ke B: [[waktu, ubahan, gerak]]. */
const dari = (dasar) => (lama, isi) => [[0, dasar()], ...isi.map(([t, o, m]) => [t, dasar(o), m]), [lama, dasar()]];
const R = dari(b), T = dari(c);
/** Ulang dua ubahan bergantian. */
const bolak = (t0, dt, n, a, z) => [...Array(n)].map((_, i) => [t0 + i * dt, i % 2 ? z : a]);

export const GERAK50 = {
  // ---- BERJALAN (10)
  jalan_santai: J('jalan_santai', {}),
  jalan_cepat: J('jalan_cepat', { S: 50, L: 14, T: .8, hy: 87, naik: 1.6, cd: .1, ayun: 26, lengan: 63, tekukDepan: 9, hadap: 30 }),
  jalan_gagah: J('jalan_gagah', { S: 48, L: 17, T: 1.15, hy: 87.5, cd: -.03, ayun: 21, zl: 20, zr: 20, kp: -.03, jl: 'kepal', jr: 'kepal' }),
  jalan_mengendap: J('jalan_mengendap', { S: 50, L: 18, T: 1.6, N: .68, hy: 72, naik: 1, cd: .36, ayun: 7, zl: 20, zr: 20, jl: 'siap', jr: 'siap', ubah: (p) => ({ ...p, kp: -.24, tl: [p.tl[0] + 22, p.tl[1] + 18], tr: [p.tr[0] + 26, p.tr[1] + 18] }) }),
  jalan_mundur: J('jalan_mundur', { S: 38, L: 10, T: 1.15, mundur: true, hy: 88, ayun: 11, cd: .02 }),
  jalan_lelah: J('jalan_lelah', { S: 34, L: 7, T: 1.5, N: .66, hy: 85, naik: 2, cd: .18, ayun: 7, tekukDepan: 1, kp: -.28, alis: -.3, mata: .6 }),
  jalan_waspada: J('jalan_waspada', { S: 40, L: 11, T: 1.2, hy: 83, cd: .12, ayun: 4, ubah: (p, f) => ({ ...p, tl: [50 + 2 * cos(4 * PI * f), 108], tr: [42 - 2 * cos(4 * PI * f), 96], jl: 'siap', jr: 'siap', toleh: .5 * sin(2 * PI * f / 3) }) }),
  jalan_riang: J('jalan_riang', { S: 40, L: 19, T: .9, hy: 87, naik: 2.4, ayun: 30, lengan: 63, tekukDepan: 10, kp: -.06, mulut: .4, jl: 'buka', jr: 'buka' }),
  jalan_memikul: J('jalan_memikul', { S: 36, L: 8, T: 1.35, N: .66, hy: 83, cd: .16, naik: 1.8, ubah: (p, f) => ({ ...p, tl: [2, 124 - 1.5 * cos(4 * PI * f)], tr: [2, 122 - 1.5 * cos(4 * PI * f)], zl: 24, zr: 26, jl: 'genggam', jr: 'genggam', pd: -.05 * cos(2 * PI * f) }) }),
  lari_kecil: J('lari_kecil', { S: 50, L: 24, T: .68, N: .42, hy: 85, naik: 3, cd: .14, ayun: 20, lengan: 42, tekukDepan: 8, jl: 'kepal', jr: 'kepal', n: 5 }),

  // ---- TANGAN DAN TELAPAK (15)
  lambai: R(3.2, [[.35, { tr: [20, 118], zr: 24 }], [.7, { tr: [-8, 158], zr: 40, jr: 'buka', mulut: .5 }], ...bolak(.92, .22, 6, { tr: [-14, 160], zr: 48, jr: 'lambai', mulut: .4 }, { tr: [-2, 156], zr: 34, jr: 'lambai', mulut: .4 }), [2.5, { tr: [6, 144], zr: 34, jr: 'buka' }]]),
  salam: R(3.2, [[.6, { tr: [24, 108], tl: [24, 108], zr: 4, zl: 4, jr: 'buka', jl: 'buka' }], [1.1, { tr: [24, 112], tl: [24, 112], zr: 2, zl: 2, jr: 'buka', jl: 'buka', cd: .34, kp: -.3, mata: .3 }, 'pantul'], [1.9, { tr: [24, 112], tl: [24, 112], zr: 2, zl: 2, jr: 'buka', jl: 'buka', cd: .34, kp: -.3, mata: .3 }], [2.5, { tr: [20, 106], tl: [20, 106], zr: 6, zl: 6, jr: 'buka', jl: 'buka' }]]),
  tunjuk: R(2.8, [[.3, { tr: [12, 112], zr: 18, pd: -.18, jr: 'kepal' }], [.6, { tr: [56, 130], zr: 10, pd: .22, cd: .1, jr: 'tunjuk', alis: .8, KL: 0 }, 'cepat'], [1.7, { tr: [56, 131], zr: 10, pd: .22, cd: .1, jr: 'tunjuk', alis: .8 }], [2.2, { tr: [30, 108], zr: 16, jr: 'lemas' }]]),
  panggil: R(3, [[.5, { tr: [40, 116], zr: 20, jr: 'buka' }], ...bolak(.8, .28, 6, { tr: [42, 118], zr: 20, jr: 'panggil', mulut: .5 }, { tr: [32, 122], zr: 20, jr: 'buka' }), [2.55, { tr: [30, 106], zr: 18 }]]),
  sedekap: R(3.6, [[.45, { tr: [20, 104], tl: [20, 104], zr: 18, zl: 18 }], [.9, { tr: [17, 108], tl: [20, 101], zr: -9, zl: -9, jr: 'genggam', jl: 'genggam', cd: -.04, hy: 82 }, 'pantul'], [2.6, { tr: [17, 108], tl: [20, 101], zr: -9, zl: -9, jr: 'genggam', jl: 'genggam', cd: -.04, hy: 82, kp: -.06 }], [3.1, { tr: [22, 100], tl: [22, 100], zr: 16, zl: 16 }]]),
  pinggang: R(3.4, [[.4, { tr: [2, 100], tl: [2, 100], zr: 28, zl: 28 }], [.85, { tr: [3, 88], tl: [3, 88], zr: 17, zl: 17, jr: 'genggam', jl: 'genggam', cd: -.06, kp: -.05, hx: -2 }, 'pantul'], [2.5, { tr: [3, 88], tl: [3, 88], zr: 17, zl: 17, jr: 'genggam', jl: 'genggam', cd: -.06, hx: 3, mr: .05 }], [3, { tr: [6, 92], tl: [4, 92], zr: 24, zl: 24 }]]),
  tepuk: R(3, [[.45, { tr: [30, 112], tl: [30, 112], zr: 14, zl: 14, jr: 'buka', jl: 'buka' }], ...bolak(.66, .17, 9, { tr: [31, 113], tl: [31, 113], zr: 2, zl: 2, jr: 'buka', jl: 'buka', mulut: .6 }, { tr: [30, 112], tl: [30, 112], zr: 14, zl: 14, jr: 'buka', jl: 'buka', mulut: .4 }), [2.4, { tr: [26, 102], tl: [26, 102], zr: 14, zl: 14 }]]),
  angkat_bahu: R(2.6, [[.35, { hy: 81, cd: .06 }], [.75, { tr: [26, 108], tl: [24, 108], zr: 32, zl: 32, jr: 'tawar', jl: 'tawar', kp: .14, hy: 84, mr: .07, mulut: .3 }, 'pantul'], [1.5, { tr: [26, 110], tl: [24, 110], zr: 33, zl: 33, jr: 'tawar', jl: 'tawar', kp: .14, mr: .07 }]]),
  garuk_kepala: R(3.2, [[.4, { tr: [24, 124], zr: 26 }], [.8, { tr: [4, 158], zr: 24, jr: 'cakar', kp: -.12 }], ...bolak(1.05, .2, 7, { tr: [1, 162], zr: 23, jr: 'cakar', kp: -.14, alis: -.3 }, { tr: [8, 157], zr: 24, jr: 'cakar', kp: -.1, alis: -.3 }), [2.65, { tr: [22, 126], zr: 24 }]]),
  pandang_jauh: R(3.6, [[.4, { tr: [28, 126], zr: 20 }], [.85, { tr: [24, 154], zr: 12, jr: 'buka', cd: .14, kp: .02, hx: 4, alis: .9 }], [1.7, { tr: [24, 154], zr: 12, jr: 'buka', cd: .14, hx: 4, pd: .3, alis: .9 }], [2.7, { tr: [24, 154], zr: 12, jr: 'buka', cd: .14, hx: 4, pd: -.3, alis: .9 }], [3.15, { tr: [26, 118], zr: 20 }]]),
  ulur_tangan: R(3, [[.4, { tr: [14, 92], zr: 16, pd: -.12 }], [1, { tr: [52, 104], zr: 8, cd: .2, pd: .18, jr: 'ulur', mulut: .3, kp: -.04 }, 'pantul'], [2.1, { tr: [52, 104], zr: 8, cd: .2, pd: .18, jr: 'ulur' }], [2.6, { tr: [24, 92], zr: 14 }]]),
  tekad: R(2.8, [[.35, { tr: [30, 100], zr: 16, jr: 'buka' }], [.8, { tr: [28, 118], zr: 8, jr: 'kepal', cd: .08, alis: 1, kp: -.08 }, 'cepat'], [1.9, { tr: [28, 119], zr: 8, jr: 'kepal', cd: .08, alis: 1, kp: -.08 }], [2.35, { tr: [24, 100], zr: 16, jr: 'lemas' }]]),
  regang: R(4, [[.6, { tr: [32, 112], tl: [32, 112], zr: 6, zl: 6, jr: 'kembang', jl: 'kembang' }], [1.5, { tr: [6, 181], tl: [6, 181], zr: 14, zl: 14, jr: 'kembang', jl: 'kembang', cd: -.12, kp: .2, hy: 84, mata: .2 }], [2.3, { tr: [6, 182], tl: [6, 182], zr: 14, zl: 14, jr: 'kembang', jl: 'kembang', cd: -.14, mr: .14, mata: .2 }], [2.9, { tr: [6, 182], tl: [6, 182], zr: 14, zl: 14, jr: 'kembang', jl: 'kembang', cd: -.14, mr: -.14, mata: .2 }], [3.5, { tr: [34, 108], tl: [34, 108], zr: 30, zl: 30 }]]),
  tadah: R(3.6, [[.6, { tr: [28, 96], tl: [28, 96], zr: 12, zl: 12, jr: 'lemas', jl: 'lemas' }], [1.2, { tr: [36, 108], tl: [36, 108], zr: 7, zl: 7, jr: 'tadah', jl: 'tadah', kp: -.24, cd: .08 }], [2.4, { tr: [36, 111], tl: [36, 111], zr: 7, zl: 7, jr: 'mangkuk', jl: 'mangkuk', kp: -.26, cd: .08 }], [3, { tr: [28, 98], tl: [28, 98], zr: 14, zl: 14 }]]),
  lentur_jari: (() => { const B2 = b({ tr: [34, 114], tl: [34, 114], zr: 18, zl: 18, kp: -.14 }), L = ['buka', 'kepal', 'kembang', 'mangkuk', 'tunjuk', 'cakar', 'segel', 'genggam', 'tadah', 'raih', 'siap', 'buka']; return [[0, b()], ...L.map((h, i) => [.6 + i * .42, { ...B2, jr: h, jl: h }]), [6.3, b()]]; })(),

  // ---- KAKI DAN BADAN (10)
  jongkok: R(3.4, [[.3, { hy: 84, tr: [0, 84], tl: [-8, 82] }], [1.05, { hy: 44, cd: .42, hx: -6, kp: -.16, tr: [40, 66], tl: [36, 66], bkl: .25, bkr: .25 }, 'pantul'], [2.1, { hy: 43, cd: .42, hx: -6, kp: -.1, tr: [40, 66], tl: [36, 66], bkl: .25, bkr: .25 }], [2.85, { hy: 80, cd: .08 }]]),
  berlutut: R(4, [[.5, { hy: 74, cd: .14, kl: [-30, 0], kr: [18, 0] }], [1.3, { hy: 46, cd: .1, kl: [-44, 0], kr: [26, 0], tr: [26, 66], tl: [4, 62] }], [2.5, { hy: 45, cd: .18, kl: [-44, 0], kr: [26, 0], tr: [26, 66], tl: [4, 62], kp: -.3, mata: .4 }], [3.3, { hy: 70, cd: .2, kl: [-26, 0], kr: [20, 0] }]]),
  angkat_lutut: R(3.4, [[.35, { hx: -3, mr: -.04, hy: 82 }], [.8, { kr: [20, 44], hy: 83, tl: [22, 108], tr: [-14, 92] }], [1.25, { kr: [11, 0], hy: 82 }], [1.7, { hx: 3, mr: .04, hy: 82 }], [2.15, { kl: [10, 44], hy: 83, tr: [24, 108], tl: [-16, 92] }], [2.6, { kl: [-9, 0], hy: 82 }]]),
  kuda_kuda: R(3.6, [[.5, { hy: 74, zkl: 14, zkr: 14 }], [1, { hy: 58, zkl: 24, zkr: 24, bkl: .75, bkr: .75, tr: [22, 100], tl: [22, 100], zr: 26, zl: 26, jr: 'kepal', jl: 'kepal', alis: .9 }, 'pantul'], [2.4, { hy: 59, zkl: 24, zkr: 24, bkl: .75, bkr: .75, tr: [46, 112], tl: [46, 112], zr: 10, zl: 10, jr: 'buka', jl: 'buka', alis: .9 }], [3.05, { hy: 76, zkl: 10, zkr: 10 }]]),
  lompat_tempat: R(3, [[.45, { hy: 60, cd: .28, tr: [-22, 92], tl: [-24, 90] }], [.62, { hy: 84, cd: .02, kl: [-9, 0], kr: [11, 0], tr: [22, 130], tl: [18, 128] }, 'cepat'], [.98, { hy: 82, ay: 34, kl: [-6, 20], kr: [8, 26], tr: [14, 164], tl: [12, 162], zr: 22, zl: 22, mulut: .6 }, 'naik'], [1.36, { hy: 80, ay: 0, tr: [28, 116], tl: [24, 114], zr: 22, zl: 22 }, 'turun'], [1.56, { hy: 60, cd: .3, tr: [30, 82], tl: [26, 80] }], [2.25, { hy: 83 }]]),
  jinjit: R(3.4, [[.45, { hy: 81 }], [1.15, { hy: 85, ay: 5, tkl: .55, tkr: .55, tr: [2, 92], tl: [-6, 90], zr: 24, zl: 24, jr: 'kembang', jl: 'kembang', kp: .08 }], [2.3, { hy: 85, ay: 5, tkl: .55, tkr: .55, tr: [4, 96], tl: [-4, 94], zr: 27, zl: 27, jr: 'kembang', jl: 'kembang', kp: .08 }], [2.95, { hy: 82 }]]),
  membungkuk: R(3.6, [[.3, { cd: -.04, hy: 83 }], [1.15, { hx: -10, hy: 80, cd: .95, kp: -.2, tr: [32, 62], tl: [28, 62], mata: .3 }], [2.2, { hx: -10, hy: 80, cd: .98, kp: -.2, tr: [34, 61], tl: [30, 61], mata: .3 }], [3, { hy: 83, cd: .1 }]]),
  ayun_kaki: R(3.4, [[.5, { hx: -4, hy: 82, tr: [10, 116], tl: [10, 116], zr: 34, zl: 34 }], [.95, { kr: [-24, 16], cd: .14, tr: [24, 112], tl: [-6, 108], zr: 34, zl: 34 }], [1.45, { kr: [46, 46], naikR: .7, cd: -.16, tr: [-6, 108], tl: [24, 112], zr: 34, zl: 34 }, 'pantul'], [1.95, { kr: [-20, 18], cd: .12, tr: [22, 112], tl: [-4, 108], zr: 34, zl: 34 }], [2.45, { kr: [34, 30], cd: -.1, zr: 30, zl: 30, tr: [6, 108], tl: [6, 108] }], [2.9, { kr: [11, 0], tr: [8, 90], tl: [-2, 88] }]]),
  pijak_mantap: R(2.8, [[.55, { hx: -5, hy: 82, mr: -.06, kr: [18, 34], tr: [24, 112], tl: [-12, 96], jr: 'kepal', jl: 'kepal' }], [.72, { hx: 8, hy: 66, kr: [34, 0], cd: .18, tr: [30, 92], tl: [-18, 90], jr: 'kepal', jl: 'kepal', alis: 1, mulut: .6 }, 'hentak'], [1.6, { hx: 8, hy: 68, kr: [34, 0], cd: .16, tr: [28, 94], tl: [-16, 90], jr: 'kepal', jl: 'kepal', alis: 1 }], [2.05, { hx: 3, hy: 80, kr: [24, 14] }]]),
  lunge: R(3.8, [[.4, { hx: -4, hy: 80, kr: [20, 14] }], [1, { hx: 8, hy: 56, kl: [-36, 0], kr: [44, 0], cd: .06, tr: [34, 96], tl: [30, 96], zr: 6, zl: 6, jr: 'genggam', jl: 'genggam' }], [2.2, { hx: 12, hy: 52, kl: [-36, 0], kr: [44, 0], cd: -.02, tr: [24, 160], tl: [22, 160], zr: 14, zl: 14, jr: 'buka', jl: 'buka', kp: .1 }], [3.1, { hx: 2, hy: 78, kr: [26, 12] }]]),

  // ---- TARUNG (15)
  jab: T(1.9, [[.4, { hx: -3, pd: .14, hy: 67 }], [.52, { tl: [84, 116], zl: 4, cd: .22, pd: -.40, hx: 5 }, 'cepat'], [.72, { pd: -.18, tl: [66, 113], hx: 2 }], [1.05, {}], [1.4, { hy: 66 }]]),
  silang: T(2.1, [[.42, { hx: -4, pd: -.28, hy: 66 }], [.58, { tr: [86, 114], zr: 4, cd: .30, pd: .48, hx: 9, mulut: .7 }, 'cepat'], [.86, { tr: [44, 114], pd: .22, hx: 5 }], [1.2, {}], [1.6, { hy: 66 }]]),
  kait: T(2.1, [[.45, { pd: .3, hy: 64, tl: [22, 108], zl: 24 }], [.63, { tl: [44, 120], tr: [20, 114], zl: 4, cd: .16, pd: -.55, el: [0, .3, 1, .9], mulut: .6, hx: 3 }, 'cepat'], [.95, { pd: -.25, tl: [32, 114] }], [1.4, {}]]),
  uppercut: T(2.2, [[.5, { hy: 56, cd: .34, tr: [18, 80], pd: -.3 }], [.68, { hy: 76, cd: -.08, tr: [38, 144], zr: 6, pd: .4, hx: 5, mulut: .8, kp: .08 }, 'cepat'], [.98, { hy: 74, tr: [34, 136], pd: .28 }], [1.5, {}]]),
  siku: T(2.1, [[.45, { hx: -4, pd: -.35, tr: [16, 114], zr: 24 }], [.62, { hx: 14, cd: .3, pd: .6, tr: [28, 116], zr: -2, mulut: .7 }, 'cepat'], [.95, { hx: 9, pd: .3, tr: [28, 114], zr: 10 }], [1.45, {}]]),
  lutut: T(2.3, [[.45, { hx: -5, hy: 72, tr: [40, 126], tl: [42, 130] }], [.68, { hx: 6, hy: 82, cd: -.24, kr: [40, 62], tr: [30, 100], tl: [32, 102], tkr: .2, mulut: .8 }, 'cepat'], [.95, { hx: 5, hy: 82, cd: -.2, kr: [38, 58], tr: [28, 104], tl: [32, 106] }], [1.35, { kr: [20, 0], hy: 68 }]]),
  tendang_depan: T(2.4, [[.42, { hx: -8, hy: 72, pd: -.1 }], [.66, { hx: -6, hy: 82, cd: -.14, kr: [30, 60], naikR: .5 }], [.82, { hx: -2, hy: 82, cd: -.34, kr: [72, 78], naikR: 1.1, tl: [28, 118], tr: [-6, 104], mulut: .8 }, 'cepat'], [1.06, { hx: -5, hy: 82, cd: -.2, kr: [34, 58], naikR: .5 }], [1.45, { kr: [20, 0], hy: 68 }]]),
  tendang_samping: T(2.6, [[.45, { hx: -10, hy: 72, pd: -.2 }], [.72, { hx: -8, hy: 80, cd: -.24, kr: [24, 66], naikR: .5, mr: -.08 }], [.9, { hx: -5, hy: 80, cd: -.48, kp: .2, kr: [68, 74], naikR: 1.1, tl: [14, 118], tr: [28, 110], zl: 14, mulut: .8, mr: -.14 }, 'cepat'], [1.16, { hx: -7, hy: 80, cd: -.3, kr: [30, 62], naikR: .5, mr: -.07 }], [1.6, { kr: [20, 0], hy: 68 }]]),
  tendang_tinggi: T(3, [[.5, { hx: -8, hy: 70, pd: -.35 }], [.8, { hx: -5, hy: 81, cd: -.2, kr: [26, 70], naikR: .6, pd: .1 }], [1.0, { hx: -4, hy: 82, cd: -.40, kp: .15, kr: [56, 122], naikR: 1.5, tl: [26, 122], tr: [-22, 106], pd: .35, mulut: .9 }, 'cepat'], [1.3, { hx: -6, hy: 81, cd: -.24, kr: [28, 66], naikR: .6, pd: .15 }], [1.8, { kr: [20, 0], hy: 68 }]]),
  tangkis_atas: T(2, [[.35, { hy: 66, tl: [28, 112] }], [.52, { hy: 64, cd: .08, tl: [30, 162], tr: [24, 108], zl: 2, kp: -.08, alis: 1, el: [.2, -.4, 1, .6] }, 'cepat'], [1.05, { hy: 62, tl: [29, 160], zl: 2 }], [1.5, {}]]),
  tangkis_bawah: T(2, [[.35, { tr: [30, 116], zr: -2, pd: -.2 }], [.54, { hy: 62, cd: .22, tr: [44, 76], zr: 22, pd: .3, mulut: .5 }, 'cepat'], [1.05, { hy: 62, cd: .22, tr: [42, 78], zr: 22, pd: .25 }], [1.5, {}]]),
  elak_belakang: T(2, [[.3, { hx: 3, hy: 70 }], [.52, { hx: -18, hy: 66, cd: -.34, kp: -.16, tl: [20, 118], tr: [14, 110], mulut: .4 }, 'cepat'], [.9, { hx: -16, hy: 66, cd: -.28, kp: -.12, tl: [22, 118], tr: [16, 110] }], [1.45, {}]]),
  elak_runduk: T(2.3, [[.35, { hy: 70 }], [.58, { hx: -4, hy: 44, cd: .42, kp: -.22, tl: [34, 90], tr: [30, 84], pd: -.3 }, 'cepat'], [.92, { hx: 6, hy: 44, cd: .46, kp: -.2, tl: [44, 90], tr: [40, 84], pd: .25 }], [1.5, {}]]),
  dorong_telapak: T(2.6, [[.55, { hx: -9, hy: 64, cd: -.04, tr: [2, 100], tl: [2, 96], zr: 14, zl: 14, jr: 'siap', jl: 'siap' }], [.78, { hx: 12, hy: 62, cd: .28, tr: [60, 112], tl: [58, 108], zr: 8, zl: 8, jr: 'tadah', jl: 'tadah', mulut: .9 }, 'cepat'], [1.45, { hx: 11, hy: 62, cd: .26, tr: [59, 112], tl: [57, 108], zr: 8, zl: 8, jr: 'tadah', jl: 'tadah' }], [2, {}]]),
  kombinasi: T(4.2, [[.35, { hx: -3, pd: .14 }], [.47, { tl: [82, 116], zl: 4, cd: .22, pd: -.40, hx: 5 }, 'cepat'], [.66, { pd: -.15 }], [.8, { tr: [86, 114], zr: 4, cd: .30, pd: .48, hx: 9, mulut: .7 }, 'cepat'], [1.04, { pd: .2, hx: 6 }], [1.24, { tl: [44, 120], zl: 4, pd: -.55, el: [0, .3, 1, .9], hx: 6 }, 'cepat'], [1.55, { pd: -.2 }], [1.85, { hx: -5, hy: 72 }], [2.1, { hx: -4, hy: 82, cd: -.1, kr: [30, 60], naikR: .5 }], [2.28, { hx: -2, hy: 82, cd: -.34, kr: [70, 78], naikR: 1.1, tr: [-6, 104], mulut: .9 }, 'cepat'], [2.55, { hy: 82, cd: -.2, kr: [34, 56], naikR: .5 }], [2.95, { kr: [20, 0], hy: 68 }], [3.5, { hy: 66 }]]),
};
// Tinggi pinggul dinaikkan ke ukuran manusia (lutut nyaris lurus saat berdiri). Tangan ikut naik bersama badan. Jongkok dan runduk tetap rendah.
const peta = (T, x) => { if (x <= T[0][0]) return x + T[0][1] - T[0][0]; for (let i = 1; i < T.length; i++) if (x <= T[i][0]) return T[i - 1][1] + (T[i][1] - T[i - 1][1]) * (x - T[i - 1][0]) / (T[i][0] - T[i - 1][0]); return T.at(-1)[1] + x - T.at(-1)[0]; };
const SANTAI = [[46, 46], [58, 61], [66, 74], [76, 83], [80, 87], [85, 89.5]], TARUNG = [[44, 48], [56, 70], [62, 78], [68, 83], [72, 84.5], [76, 86], [82, 88]];
const BERTARUNG = ['jab', 'silang', 'kait', 'uppercut', 'siku', 'lutut', 'tendang_depan', 'tendang_samping', 'tendang_tinggi', 'tangkis_atas', 'tangkis_bawah', 'elak_belakang', 'elak_runduk', 'dorong_telapak', 'kombinasi'];
for (const [n, J] of Object.entries(GERAK50)) if (!LAJU[n]) for (const k of J) { const p = k[1], hy = peta(BERTARUNG.includes(n) ? TARUNG : SANTAI, p.hy), d = hy - p.hy, naik = (q) => (q[1] > 40 ? [q[0], q[1] + d, ...q.slice(2)] : q); k[1] = { ...p, hy, tl: naik(p.tl), tr: naik(p.tr) }; }

// Siku memakai arah yang halus di semua sudut (lengan tidak terlipat rapat), dan tangan kiri tidak tersedot ke gagang senjata. Latihan ini tangan kosong: senjata disimpan (simpan: 1).
for (const q of Object.values(GERAK50)) for (const k of q) { delete k[1].KL; k[1] = { bebasL: 1, sikuHalus: 1, simpan: 1, ...k[1] }; }
Object.assign(RANGKAI, GERAK50);
