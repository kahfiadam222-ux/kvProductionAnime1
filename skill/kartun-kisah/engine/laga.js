// Laga lincah: jurus tangan kosong orang biasa (Kai), elakan, pentalan jauh, kamera berpotongan, dan jejak anggota badan.
// Prinsip: ancang-ancang singkat, serangan 2-4 frame, badan memutar lebih dulu, sisa tenaga melewati sasaran, lalu langsung menyambung ke gerak berikutnya.
import { POSE, pose as P, campur, jepit, halus } from './petarung.js';
import { GERAK80, lari } from './gerak80.js';
import { GAYA, REAKSI, POSE2, BILAH, nilai, tempat, keadaan } from './jurus.js';
const { sin, cos, PI, abs, max, min, hypot, floor } = Math, TAU = PI * 2, G = GERAK80, K = { jl: 'kepal', jr: 'kepal' };
const L = (o) => P({ alis: 1, pd: 0, zl: 12, zr: 12, ...K, ...o });
BILAH.null = BILAH.undefined = BILAH.kosong = [0, 16];
Object.assign(POSE2, {
  kJaga: L({ hx: -3, hy: 70, cd: .18, kp: -.06, kl: [-28, 0], kr: [22, 0], tl: [32, 116], tr: [22, 106], pd: .12 }),
  kSelip: L({ hx: 4, hy: 50, cd: .52, kp: .12, kl: [-38, 0], kr: [30, 0], tl: [38, 88], tr: [26, 84], pd: .45 }),
  kLiuk: L({ hx: -6, hy: 52, cd: -.10, kp: .22, kl: [-40, 0], kr: [26, 0], tl: [22, 98], tr: [8, 92], pd: -.5 }),
  kJab: L({ hx: 9, hy: 68, cd: .28, kl: [-42, 0], kr: [32, 0], tl: [70, 116], tr: [18, 108], pd: -.55, mulut: .3 }),
  kSilang: L({ hx: 17, hy: 63, cd: .42, kp: -.1, kl: [-58, 0], kr: [40, 0], tl: [6, 100], tr: [76, 112], pd: .65, mulut: .7 }),
  kKait: L({ hx: 12, hy: 64, cd: .12, kl: [-46, 0], kr: [36, 0], tl: [56, 124], tr: [6, 104], pd: -.85, mulut: .6 }),
  kSiku: L({ hx: 14, hy: 66, cd: .30, kl: [-44, 0], kr: [38, 0], tl: [-10, 96], tr: [38, 122], pd: .7, mulut: .6 }),
  kLutut: L({ hx: 10, hy: 88, cd: -.10, kl: [-24, 0], kr: [38, 74], tl: [28, 118], tr: [-20, 92], pd: .3, mulut: .8 }),
  kNaik: L({ hx: 10, hy: 92, cd: -.24, kp: .2, kl: [-26, 8], kr: [26, 4], tl: [-20, 88], tr: [38, 166], pd: .4, mulut: 1 }),
  kTekuk: L({ hx: 0, hy: 60, cd: .10, kl: [-22, 0], kr: [20, 36], tl: [24, 112], tr: [6, 100], pd: -.7 }),
  kTendangTinggi: L({ hx: -2, hy: 84, cd: -.55, kp: .3, kl: [-8, 0], kr: [66, 128], tl: [22, 118], tr: [-44, 100], pd: -.3, mulut: .9 }),
  kTendangLurus: L({ hx: 2, hy: 78, cd: -.60, kp: .35, kl: [-22, 20], kr: [80, 86], tl: [18, 112], tr: [-42, 104], pd: -.35, mulut: .9 }),
  kTendangBelakang: L({ hx: 4, hy: 72, cd: -.85, kp: .4, kl: [-18, 0], kr: [78, 98], tl: [-46, 58], tr: [-34, 40], mulut: .9 }),
  // tendangan memutar: lutut diangkat menyamping dulu, baru punggung kaki dilecutkan mendatar
  kLipatPutar: L({ hx: 0, hy: 80, cd: -.22, kp: .12, kl: [-10, 0], kr: [22, 78], tl: [26, 116], tr: [10, 108], pd: -.45, alis: 1 }),
  kDollyo: L({ hx: 0, hy: 82, cd: -.50, kp: .32, kl: [-12, 0], kr: [80, 106], tl: [24, 116], tr: [-40, 88], pd: -.25, mulut: .8 }),
  kPutarLutut: L({ hx: 0, hy: 82, cd: -.06, kp: .10, kl: [20, 58], kr: [-12, 6], tl: [36, 122], tr: [-34, 112], pd: .5, mulut: .3 }),
  kPutarUdara: L({ hx: 0, hy: 82, cd: -.14, kp: .10, kl: [4, 40], kr: [16, 62], tl: [22, 108], tr: [16, 104], pd: -.3, mulut: .4 }),
  kDolke: L({ hx: 0, hy: 84, cd: -.62, kp: .42, kl: [-6, 40], kr: [82, 108], tl: [16, 114], tr: [-50, 92], pd: -.3, mulut: 1 }),
  kTerbang: L({ hx: 0, hy: 80, cd: -.70, kp: .45, kl: [6, 66], kr: [84, 76], tl: [20, 122], tr: [-50, 112], pd: -.3, mulut: 1 }),
  kDuaKaki: L({ hx: 0, hy: 78, cd: -.95, kp: .5, kl: [74, 94], kr: [76, 82], tl: [-34, 112], tr: [-40, 96], mulut: .8 }),
  kGulung: L({ hx: 0, hy: 60, cd: .85, kp: .5, kl: [18, 34], kr: [26, 40], tl: [32, 62], tr: [36, 70] }),
  kBentang: L({ hx: 0, hy: 78, cd: .05, kp: -.1, kl: [-44, 30], kr: [34, 46], tl: [-52, 126], tr: [52, 128], jl: 'kembang', jr: 'kembang' }),
  kTumitAngkat: L({ hx: 0, hy: 80, cd: -.30, kp: -.1, kl: [-18, 26], kr: [34, 158], tl: [-40, 116], tr: [30, 112], mulut: .7 }),
  kTumitJatuh: L({ hx: 4, hy: 62, cd: .22, kp: -.25, kl: [-30, 12], kr: [66, 46], tl: [-44, 104], tr: [-20, 118], mulut: 1 }),
  kSeluncur: L({ hx: 0, hy: 21, cd: -.72, kp: .45, kl: [22, 12], kr: [76, 7], tl: [-46, 8], tr: [16, 60], zl: 26, jl: 'tumpu', jr: 'siap' }),
  kBangkit: L({ hx: 4, hy: 46, cd: .40, kl: [-26, 0], kr: [22, 0], tl: [-14, 40], tr: [34, 62], pd: -.5 }),
  kMendarat: L({ hx: 0, hy: 33, cd: .58, kp: .25, kl: [-40, 0], kr: [22, 0], tl: [-42, 62], tr: [32, 7], zr: 20, jr: 'tumpu', jl: 'ulur' }),
  kLenting: L({ hx: -8, hy: 54, cd: -1.18, kp: .35, kl: [-8, 0], kr: [34, 0], tl: [-62, 62], tr: [-40, 84], jl: 'ulur', jr: 'ulur', mata: 1.2 }),
  kTumpu: L({ hx: 0, hy: 58, cd: 1.5, kl: [-46, 88], kr: [-30, 104], tl: [30, 8], tr: [38, 8], jl: 'tumpu', jr: 'tumpu' }),
  kTepis: L({ hx: 4, hy: 66, cd: .06, kl: [-34, 0], kr: [28, 0], tl: [44, 132], tr: [14, 104], pd: -.4, jl: 'buka' }),
  kTenang: L({ hx: 0, hy: 83, cd: .02, kl: [-15, 0], kr: [14, 0], tl: [-14, 80], tr: [18, 80], jl: 'lemas', jr: 'lemas', alis: .7 }),
  kKacamata: L({ hx: 0, hy: 82, cd: .05, kp: -.12, kl: [-18, 0], kr: [14, 0], tl: [-14, 80], tr: [22, 141], jl: 'lemas', jr: 'tunjuk', alis: .8 }),
  // lawan
  pLayang: L({ hx: 0, hy: 70, cd: .95, kp: .5, kl: [52, 74], kr: [62, 58], tl: [54, 104], tr: [60, 88], jl: 'raih', jr: 'raih', alis: -.7, mulut: 1, mata: .3 }),
  pLipat: L({ hx: -8, hy: 72, cd: .80, kp: .35, kl: [-16, 0], kr: [22, 0], tl: [48, 74], tr: [54, 66], alis: -.7, mulut: 1 }),
  pSeret: L({ hx: 0, hy: 17, cd: -1.35, kp: .2, kl: [52, 18], kr: [44, 44], tl: [-30, 30], tr: [-44, 50], jl: 'raih', jr: 'raih', alis: -.8, mulut: .6, mata: .3 }),
  pTumbang: L({ hx: 0, hy: 12, cd: -1.52, kp: .05, kl: [58, 4], kr: [46, 12], tl: [-26, 7], tr: [-52, 7], jl: 'lemas', jr: 'lemas', alis: -.5, mata: .1 }),
});
const larian = (t0, t1, T = .40, o = {}) => { const J = [], n = Math.ceil((t1 - t0) / .035); for (let i = 0; i <= n; i++) { const t = t0 + (t1 - t0) * i / n; J.push([t, lari(((t - t0) / T) % 1, { cd: .62, hy: 66, pd: 0, ...o }), i ? 'lurus' : 'cepat']); } return J; };
const debu = (t, x, o = {}) => ({ j: 'kepulan', t, x, y: .05, ...o });
/** hadap: [[t, derajat, gerak]] memutar badan sungguhan (3D). sapuan: [[t0, t1, anggota, kuat]] meninggalkan jejak. */
GAYA.kai = { nama: 'Lincah', irama: 'pancing, selip, meledak', siaga: 'kJaga', jurus: {
  /** Selip ke dalam, lalu jab, silang, kait, dan pukulan naik dalam setengah detik. */
  rentet: ({ D }) => ({ lama: 1.35, pose: [[0, 'kJaga'], [.10, 'kSelip', 'cepat'], [.20, 'kLiuk', 'lembut'], [.27, 'kJab', 'cepat'], [.34, 'kSelip', 'lurus', { hy: 60, pd: -.1 }], [.40, 'kSilang', 'cepat'], [.48, 'kLiuk', 'lurus', { hy: 60 }], [.54, 'kKait', 'cepat'], [.66, 'kSelip', 'lembut', { hy: 44, pd: -.6 }], [.72, 'kSelip', 'lurus', { hy: 42, pd: -.7 }], [.78, 'kNaik', 'cepat'], [1.02, 'kNaik', 'lurus', { hy: 88 }], [1.35, 'kJaga', 'lembut']],
    x: [[0, 0], [.12, (D - .8) * .45, 'cepat'], [.27, D - .84, 'cepat'], [.40, D - .80], [.54, D - .74], [.78, D - .60, 'cepat']], y: [[0, 0], [.72, 0], [.86, .22, 'naik'], [1.04, 0, 'jatuh']], hadap: [[0, 34], [.20, 62], [.27, 14, 'cepat'], [.40, 48, 'cepat'], [.54, 4, 'cepat'], [.72, 70], [.78, 20, 'cepat'], [1.35, 34]],
    sapuan: [[.22, .28, 'tl', .7], [.35, .41, 'tr', .9], [.49, .55, 'tl', .9], [.72, .84, 'tr', 1.3]], efek: [debu(.02, -.1), { j: 'tekan', t: .27, x: D - .16, y: 1.18, z: .45 }, { j: 'tekan', t: .40, x: D - .12, y: 1.14, z: .6 }, { j: 'tekan', t: .54, x: D - .10, y: 1.28, z: .6 }, { j: 'tekan', t: .78, x: D - .10, y: 1.5, z: 1.2 }, debu(.74, D - .6, { n: 10 })], kena: [[.27, 'pukul', .4, .05], [.40, 'pukul', .55, .07], [.54, 'pukul', .6, .06], [.78, 'pukul', 1.35, .9]] }),
  /** Berlari, meluncur di bawah serangan, bangkit di belakang lawan, tendangan balik. */
  gelincir: ({ D }) => ({ lama: 1.55, pose: [...larian(0, .30, .36), [.40, 'kSeluncur', 'cepat'], [.72, 'kSeluncur', 'lurus', { cd: -.60 }], [.84, 'kBangkit', 'cepat'], [.92, 'kTekuk', 'cepat', { hy: 54 }], [.98, 'kTendangBelakang', 'cepat'], [1.16, 'kTendangBelakang', 'lurus', { kr: [74, 94] }], [1.32, 'kTekuk', 'lembut'], [1.55, 'kJaga', 'lembut']],
    x: [[0, 0], [.30, (D - .2) * .52, 'masuk'], [.70, D + .80, 'lurus'], [.86, D + .98, 'cepat'], [.98, D + .86, 'cepat']], arah: [[0, 1], [.80, -1]], hadap: [[0, 24], [.40, 46], [.79, 46], [.80, 150], [.98, 30, 'cepat'], [1.55, 34]],
    sapuan: [[.92, 1.00, 'kr', 1.2]], efek: [debu(.02, -.1, { n: 12 }), { j: 'gesek', t: .36, lama: .46, x0: D * .55, x1: D + .82 }, debu(.38, D * .55), debu(.56, D + .2), debu(.74, D + .85, { n: 12 }), { j: 'tekan', t: .98, x: D + .14, y: 1.02, z: 1 }], kena: [[.98, 'tendang', 1.25, .9]] }),
  /** Satu langkah, melompat memutar penuh, tumit menyambar kepala. */
  putarTumit: ({ D }) => ({ lama: 1.25, pose: [[0, 'kJaga'], [.10, 'kSelip', 'cepat', { hy: 56 }], [.22, 'kTekuk', 'lurus', { pd: .7 }], [.36, 'kTekuk', 'lurus', { hy: 74, kl: [-10, 24], pd: -.5 }], [.44, 'kTendangTinggi', 'cepat', { kl: [-10, 34] }], [.62, 'kTendangTinggi', 'lurus', { kr: [48, 104], kl: [-16, 14] }], [.78, 'kMendarat', 'cepat'], [1.0, 'kMendarat'], [1.25, 'kJaga', 'lembut']],
    x: [[0, 0], [.14, (D - .8) * .4, 'cepat'], [.44, D - .82, 'lurus'], [.78, D - .74, 'cepat']], y: [[0, 0], [.16, 0], [.42, .46, 'naik'], [.76, 0, 'jatuh']], hadap: [[0, 34], [.12, -10, 'cepat'], [.44, 384, 'masuk'], [.70, 470, 'cepat'], [.90, 394, 'lembut'], [.901, 34, 'lurus']],
    sapuan: [[.30, .56, 'kr', 1.4]], efek: [debu(.15, .3, { n: 10 }), { j: 'tekan', t: .44, x: D - .10, y: 1.72, z: 1.1 }, debu(.77, D - .74, { n: 12 })], kena: [[.44, 'tendang', 1.25, 1]] }),
  /** Dollyo chagi: tendangan memutar sambil menapak, lutut naik lalu punggung kaki melecut ke rusuk, langsung ditarik. */
  dollyoChagi: ({ D }) => ({ lama: .62, pose: [[0, 'kJaga'], [.08, 'kSelip', 'cepat', { hy: 64, pd: .5 }], [.17, 'kLipatPutar', 'cepat'], [.24, 'kDollyo', 'cepat'], [.32, 'kDollyo', 'lurus', { kr: [76, 98] }], [.42, 'kLipatPutar', 'cepat'], [.62, 'kJaga', 'lembut']],
    x: [[0, 0], [.24, D - .78, 'cepat']], hadap: [[0, 34], [.08, -16, 'cepat'], [.17, 66, 'cepat'], [.24, 16, 'cepat'], [.34, 8], [.62, 34]],
    sapuan: [[.17, .27, 'kr', 1.0]], efek: [debu(.06, .1, { n: 8 }), { j: 'tekan', t: .24, x: D - .10, y: 1.08, z: .8 }], kena: [[.24, 'tendang', .8, .25]] }),
  /** Dolke chagi (tendangan tornado): kaki depan jadi poros, lutut pertama mengayun untuk memutar badan, lepas landas, putar penuh di udara, lalu kaki tolakan melecut mendatar ke kepala. */
  dolkeChagi: ({ D }) => ({ lama: 1.45, pose: [[0, 'kJaga'], [.12, 'kSelip', 'cepat', { hy: 58, pd: .8 }], [.26, 'kPutarLutut', 'cepat'], [.36, 'kPutarLutut', 'lurus', { kl: [16, 66] }], [.47, 'kPutarUdara', 'lembut'], [.56, 'kDolke', 'cepat'], [.68, 'kDolke', 'lurus', { kr: [70, 90], kl: [-12, 22] }], [.86, 'kMendarat', 'cepat'], [1.12, 'kMendarat'], [1.45, 'kJaga', 'lembut']],
    x: [[0, 0], [.14, (D - .84) * .25, 'cepat'], [.56, D - .84, 'lurus'], [.86, D - .72, 'cepat']], y: [[0, 0], [.24, 0], [.48, .50, 'naik'], [.58, .48], [.85, 0, 'jatuh']], hadap: [[0, 34], [.12, -24, 'cepat'], [.54, 370, 'lurus'], [.66, 380, 'lurus'], [.82, 440, 'lembut'], [1.02, 394, 'lembut'], [1.021, 34, 'lurus']],
    sapuan: [[.22, .36, 'kl', .7], [.44, .66, 'kr', 1.6]], efek: [debu(.12, .1, { n: 12 }), debu(.24, .25, { n: 14, R: .34 }), { j: 'tekan', t: .56, x: D - .10, y: 1.56, z: 1.4 }, debu(.86, D - .72, { n: 14 })], kena: [[.56, 'tendang', 1.4, 1]] }),
  /** Berlari, menjejak dada lawan dengan dua kaki, lalu salto mundur menjauh. */
  pijakDada: ({ D }) => ({ lama: 1.6, pose: [...larian(0, .32, .36), [.38, 'kTekuk', 'cepat', { hy: 52 }], [.52, 'kDuaKaki', 'cepat'], [.62, 'kDuaKaki', 'lurus', { kl: [56, 84], kr: [58, 72] }], [.72, 'kGulung', 'cepat'], [.96, 'kGulung'], [1.06, 'kBentang', 'lembut'], [1.16, 'kMendarat', 'cepat'], [1.38, 'kMendarat'], [1.6, 'kJaga', 'lembut']],
    x: [[0, 0], [.34, D - 1.35, 'masuk'], [.52, D - .82, 'lurus'], [.60, D - .82], [1.14, D - 2.15, 'lurus'], [1.3, D - 2.25, 'cepat']], y: [[0, 0], [.38, 0], [.52, .34, 'naik'], [.60, .38], [.84, 1.02, 'naik'], [1.14, 0, 'jatuh']], r: [[0, 0], [.60, 0], [1.08, TAU, 'lurus'], [1.0801, 0]], hadap: [[0, 24], [.52, 30], [1.6, 34]],
    sapuan: [[.44, .55, 'kr', 1.1]], efek: [debu(.02, -.1, { n: 12 }), debu(.38, D - 1.3, { n: 10 }), { j: 'tekan', t: .52, x: D - .12, y: 1.25, z: 1.25 }, debu(1.15, D - 2.2, { n: 14 })], kena: [[.52, 'tendang', 1.3, 1.1]] }),
  /** Kejar jauh lalu tendangan terbang. */
  kejar: ({ D }) => { const l = min(.75, .26 + D * .085); return { lama: l + 1.15, pose: [...larian(0, l, .34), [l + .06, 'kTekuk', 'cepat', { hy: 50 }], [l + .20, 'kTerbang', 'cepat'], [l + .44, 'kTerbang', 'lurus', { kr: [78, 70] }], [l + .60, 'kMendarat', 'cepat'], [l + .85, 'kMendarat'], [l + 1.15, 'kJaga', 'lembut']],
    x: [[0, 0], [l, D - 1.7, 'masuk'], [l + .24, D - .84, 'lurus'], [l + .56, D + .1, 'lurus'], [l + .75, D + .45, 'cepat']], y: [[0, 0], [l + .06, 0], [l + .24, .62, 'naik'], [l + .56, 0, 'jatuh']], hadap: [[0, 24], [l + .24, 40, 'lembut'], [l + 1.15, 34]], sapuan: [[l + .08, l + .34, 'kr', 1.3]], efek: [debu(.02, -.1, { n: 14 }), debu(.17, D * .16), debu(.34, D * .36), debu(l + .05, D - 1.6, { n: 12 }), { j: 'tekan', t: l + .24, x: D - .1, y: 1.38, z: 1.2 }, debu(l + .58, D + .1, { n: 14 })], kena: [[l + .24, 'tendang', 1.3, 1.2]] }; },
  /** Penutup: melompat tinggi, salto ke depan, tumit jatuh dari atas. */
  terbangTumit: ({ D }) => ({ lama: 2.0, pose: [[0, 'kJaga'], [.16, 'kSelip', 'cepat', { hy: 40 }], [.22, 'kSelip', 'lurus', { hy: 37 }], [.32, 'kBentang', 'cepat'], [.46, 'kGulung', 'cepat'], [.78, 'kGulung'], [.90, 'kTumitAngkat', 'cepat'], [1.02, 'kTumitAngkat', 'lurus', { kr: [26, 162] }], [1.10, 'kTumitJatuh', 'cepat'], [1.20, 'kMendarat', 'cepat'], [1.65, 'kMendarat'], [2.0, 'kJaga', 'lembut']],
    x: [[0, 0], [.22, .04], [1.10, D - .78, 'lurus'], [1.25, D - .70, 'cepat']], y: [[0, 0], [.22, 0], [.72, 1.95, 'naik'], [.94, 1.72, 'lembut'], [1.12, .12, 'jatuh'], [1.18, 0, 'jatuh']], r: [[0, 0], [.40, 0], [.88, -TAU, 'lurus'], [.8801, 0]], hadap: [[0, 34], [.9, 30], [2, 34]],
    sapuan: [[.96, 1.13, 'kr', 1.7]], efek: [debu(.22, 0, { n: 16, R: .34 }), { j: 'tekan', t: 1.10, x: D - .06, y: 1.1, z: 1.7 }, { j: 'retak', t: 1.13, x: D, R: 1.35, unsur: 'tanah' }, debu(1.14, D - .4, { n: 18, R: .42 }), debu(1.16, D + .5, { n: 16, R: .4 })], kena: [[1.10, 'tendang', 1.5, .4]] }),
  /** Menepis lengan lawan, siku ke dada, lutut ke perut. */
  tepisBalas: ({ D }) => ({ lama: 1.0, pose: [[0, 'kJaga'], [.07, 'kTepis', 'cepat'], [.16, 'kSelip', 'lurus', { hy: 60 }], [.23, 'kSiku', 'cepat'], [.36, 'kTekuk', 'lurus', { hy: 64 }], [.43, 'kLutut', 'cepat'], [.62, 'kLutut', 'lurus', { hy: 84 }], [1.0, 'kJaga', 'lembut']],
    x: [[0, 0], [.10, .05, 'cepat'], [.23, D - .58, 'cepat'], [.43, D - .50, 'cepat']], hadap: [[0, 34], [.07, 6, 'cepat'], [.16, -16], [.23, 58, 'cepat'], [.43, 26, 'cepat'], [1, 34]], sapuan: [[.03, .09, 'tl', .7], [.17, .25, 'sr', .9], [.37, .45, 'lr', 1.1]], efek: [{ j: 'tekan', t: .23, x: D - .14, y: 1.2, z: .7 }, { j: 'tekan', t: .43, x: D - .12, y: 1.0, z: 1 }], kena: [[.23, 'pukul', .7, .06], [.43, 'tendang', 1.1, .7]] }),
  /** Usai: berdiri, menata napas, membetulkan kacamata. */
  usai: () => ({ lama: 2.4, pose: [[0, 'kMendarat'], [.35, 'kMendarat', 'lurus', { hy: 35 }], [.95, 'kTenang', 'lembut'], [1.25, 'kKacamata', 'lembut'], [1.75, 'kKacamata', 'lurus', { tr: [23, 143] }], [2.4, 'kTenang', 'lembut']], hadap: [[0, 40], [.95, 52], [2.4, 40]] }),
}, elak: 'elakLiuk', tangkis: 'elakLiuk' };
const siap = (q) => q;
Object.assign(REAKSI, {
  // elakan: nama memuat "elak"/"salto" supaya mesin tahu serangan tidak kena
  elakLiuk: () => siap({ lama: .42, pose: [[0, 'kJaga'], [.06, 'kLiuk', 'cepat'], [.20, 'kSelip', 'lembut', { hy: 46 }], [.42, 'kJaga', 'lembut']], x: [[0, 0], [.10, -.10, 'cepat'], [.30, .02]], hadap: [[0, 34], [.08, 76, 'cepat'], [.22, -4], [.42, 34]] }),
  elakLenting: () => siap({ lama: .95, mundur: .08, pose: [[0, 'kJaga'], [.09, 'kLenting', 'cepat'], [.40, 'kLenting', 'lurus', { cd: -1.24 }], [.56, 'kSelip', 'cepat'], [.95, 'kJaga', 'lembut']], x: [[0, 0], [.10, -.12, 'cepat']] }),
  elakGuling: () => siap({ lama: .95, mundur: .10, efek: [debu(.10, -.2), debu(.46, -1.1), debu(.62, -1.4)], pose: [[0, 'kJaga'], [.08, 'kSelip', 'cepat', { hy: 40 }], [.18, 'kGulung', 'cepat', { hy: 34 }], [.50, 'kGulung', 'lurus', { hy: 32 }], [.60, 'kMendarat', 'cepat'], [.95, 'kJaga', 'lembut']], x: [[0, 0], [.08, 0], [.56, -1.35, 'lurus'], [.72, -1.5, 'cepat']], r: [[0, 0], [.10, 0], [.54, TAU, 'lurus'], [.5401, 0]] }),
  saltoTinggi: () => siap({ lama: 1.05, mundur: .16, efek: [debu(.10, 0, { n: 12 }), debu(.82, -1.1, { n: 14 })], pose: [[0, 'kJaga'], [.08, 'kSelip', 'cepat', { hy: 42 }], [.18, 'kBentang', 'cepat'], [.30, 'kGulung', 'cepat'], [.56, 'kGulung'], [.70, 'kBentang', 'lembut'], [.82, 'kMendarat', 'cepat'], [1.05, 'kJaga', 'lembut']], x: [[0, 0], [.10, 0], [.80, -1.1, 'lurus'], [.92, -1.2, 'cepat']], y: [[0, 0], [.10, 0], [.44, 1.35, 'naik'], [.80, 0, 'jatuh']], r: [[0, 0], [.16, 0], [.70, TAU, 'lurus'], [.7001, 0]] }),
  elakTangan: () => siap({ lama: 1.05, mundur: .12, efek: [debu(.36, -.7), debu(.70, -1.5, { n: 12 })], pose: [[0, 'kJaga'], [.10, 'kSelip', 'cepat', { cd: -.3, hy: 48, tl: [-52, 70], tr: [-46, 74] }], [.30, 'kTumpu', 'cepat', { cd: -1.4, tl: [-34, 8], tr: [-42, 8], kl: [26, 92], kr: [40, 108] }], [.52, 'kTumpu', 'lurus', { cd: -1.4, tl: [-34, 8], tr: [-42, 8], kl: [-6, 120], kr: [6, 126] }], [.72, 'kMendarat', 'cepat'], [1.05, 'kJaga', 'lembut']], x: [[0, 0], [.10, 0], [.70, -1.45, 'lurus'], [.86, -1.6, 'cepat']], y: [[0, 0], [.52, 0], [.62, .20, 'naik'], [.72, 0, 'jatuh']], r: [[0, 0], [.44, 0], [.66, 2.2, 'lurus'], [.72, 0, 'cepat']] }),
  /** Terlipat di titik kena, terlempar berputar, memantul, menyeret debu, lalu diam. */
  terpentalJauh: (k, d, J = 1 + 2.6 * d) => siap({ lama: 2.4, pose: [[0, 'pLipat', 'cepat'], [.05, 'pLipat', 'cepat'], [.14, 'pLayang', 'cepat'], [.44, 'pLayang'], [.56, 'pSeret', 'cepat'], [.70, 'pLayang', 'lembut', { hy: 40, cd: -.6 }], [.84, 'pSeret', 'cepat'], [1.25, 'pSeret', 'lurus', { cd: -1.45 }], [1.6, 'pTumbang', 'lembut'], [2.4, 'pTumbang']],
    x: [[0, 0], [.03, -.05, 'lurus'], [.54, -J * .62, 'lurus'], [.82, -J * .84, 'lurus'], [1.35, -J, 'cepat']], y: [[0, 0], [.05, .06], [.28, .62 * min(1.3, k), 'naik'], [.55, 0, 'jatuh'], [.68, .26, 'naik'], [.82, 0, 'jatuh']], r: [[0, 0], [.08, .1], [.52, 1.0, 'lurus'], [.56, .1, 'cepat'], [.82, TAU, 'lurus'], [.8201, 0]],
    efek: [debu(.55, -J * .62, { n: 16, R: .36 }), { j: 'retak', t: .55, x: -J * .62, R: .6, unsur: 'tanah' }, debu(.83, -J * .84, { n: 14 }), { j: 'gesek', t: .84, lama: .42, x0: -J * .84, x1: -J }, debu(1.0, -J * .92)] }),
  /** Terangkat ke udara dengan badan memutar, jatuh terhempas. */
  terbangPutar: (k, d) => siap({ lama: 2.2, pose: [[0, 'pLipat'], [.05, 'pLipat', 'cepat', { cd: -.5, kp: .5 }], [.16, 'pLayang', 'cepat', { cd: -.4 }], [.62, 'pLayang', 'lembut', { cd: .2 }], [.76, 'pSeret', 'cepat'], [.92, 'pSeret', 'lurus', { hy: 24 }], [1.1, 'pTumbang', 'cepat'], [2.2, 'pTumbang']],
    x: [[0, 0], [.76, -d * 1.6 - .5, 'lurus'], [1.15, -d * 1.9 - .7, 'cepat']], y: [[0, 0], [.36, 1.25 * min(1.3, k), 'naik'], [.76, 0, 'jatuh'], [.85, .13, 'naik'], [.94, 0, 'jatuh']], r: [[0, 0], [.05, 0], [.74, TAU * 1.0, 'lurus'], [.7401, 0]], hadap: [[0, 24], [.74, 260, 'lurus'], [.7401, 24]], efek: [debu(.77, -d * 1.6 - .5, { n: 18, R: .4 }), { j: 'retak', t: .77, x: -d * 1.6 - .5, R: .8, unsur: 'tanah' }] }),
  /** Dihantam dari atas: langsung ke tanah. */
  dihantam: () => siap({ lama: 2.4, pose: [[0, 'pLipat'], [.06, 'pLipat', 'cepat', { hy: 36, cd: 1.3 }], [.12, 'pSeret', 'cepat', { cd: -1.1 }], [.26, 'pSeret', 'lurus', { hy: 32 }], [.44, 'pTumbang', 'cepat'], [2.4, 'pTumbang']], x: [[0, 0], [.5, -.35, 'cepat']], y: [[0, 0], [.08, 0], [.20, .20, 'naik'], [.36, 0, 'jatuh']] }),
  goyah: (k, d) => siap({ lama: .4, pose: [[0, 'siaga'], [.04, 'terhuyung', 'cepat', { cd: -.2 - .25 * k, kp: .35 * k, pd: .4 }], [.18, 'terhuyung', 'lurus', { cd: -.1, kp: .1 }], [.4, 'tahan', 'lembut']], x: [[0, 0], [.10, -d, 'cepat']], hadap: [[0, 24], [.05, -14, 'cepat'], [.4, 24]] }),
});

// ---------- JEJAK ANGGOTA BADAN ----------
const titik = (p, f, t, n) => { const R = p.rangka(keadaan(f, t)), q = tempat(f, t), z = p.z * (f.s || 1) / 100, v = R[n]; return [q.x + q.arah * z * v[0], q.y + z * v[1]]; };
/** Sabit halus di belakang tinju atau tumit, meruncing dan cepat hilang. */
export function jejakLincah(c, g, o, t, W) { const f = o.f, lama = .10; for (const [a, b, n, k] of f.sapuan || []) { if (t < a || t > b + lama) continue; const S = [], N = 20; for (let i = 0; i <= N; i++) { const s = min(b, t - lama + lama * i / N); if (s >= a) S.push(titik(o.p, f, s, n)); } if (S.length < 4) continue; const m = S.length - 1, pudar = 1 - halus(b, b + lama, t);
  for (const [ctx, w, lb, al] of [[g, W[1], .075, .26], [g, W[2], .040, .42], [c, W[3], .018, .55], [g, W[3], .010, .8]]) { ctx.save(); ctx.globalAlpha = al * pudar * min(1, k); ctx.fillStyle = w; ctx.beginPath(); const T = S.map((p, i) => { const q = S[max(0, i - 1)], r = S[min(m, i + 1)], dx = r[0] - q[0], dy = r[1] - q[1], d = hypot(dx, dy) + 1e-6, h = lb * k * (i / m) ** 1.5; return [p, [-dy / d * h, dx / d * h]]; }); T.forEach(([p, e], i) => (i ? ctx.lineTo(p[0] + e[0], p[1] + e[1]) : ctx.moveTo(p[0], p[1]))); for (let i = m; i >= 0; i--) ctx.lineTo(T[i][0][0] - T[i][1][0], T[i][0][1] - T[i][1][1]); ctx.closePath(); ctx.fill(); ctx.restore(); } } }

// ---------- KAMERA BIDIK ----------
const TINGGI = { mata: 1.52, kepala: 1.42, dada: 1.18, badan: .95, kaki: .35 };
/** Kamera mengejar (kejar 0..1): mengitari petarung bolak-balik, berganti sisi di tiap benturan, tanpa potongan. Kembalikan sudut kamera (radian) menurut waktu aksi. */
export function putarKejar(kena, kuat = 1) { const H = []; for (const k of kena) if (k.balas && (!H.length || k.t - H.at(-1) > .30)) H.push(k.t); const M = H.map((_, i) => (i % 2 ? -1 : 1) * (.62 + .38 * Math.abs(sin(i * 12.99 + 1.3)))); return (t) => { let v = -.7; for (let i = 0; i < H.length; i++) { const u = jepit((t - H[i] + .13) / .50); if (u <= 0) break; v = campur(v, M[i], u * u * u * (u * (u * 6 - 15) + 10)); } return .25 * kuat * (v + .10 * sin(t * 1.7)); }; }
/** bidik: [{t, ikut:'kiri'|'kanan'|'dua', ke:'mata'|'kepala'|'dada'|'badan'|'kaki', lebar:[a,b], dx:[a,b], dy, miring:[a,b], pandang, ayun, pakai:'cambuk'}]
 *  Tiap bidikan berlaku sampai bidikan berikutnya. t memakai waktu aksi, jadi potongan tetap pas walau ada jeda hantaman. */
export function kameraBidik(B, F, akhir) { const dua = (q, i) => (Array.isArray(q) ? q[i] : q), J = {}, blok = B.map((b, i) => (i && !b.potong ? null : i)); for (let i = 1; i < blok.length; i++) blok[i] ??= blok[i - 1];
  // jejak petarung dihaluskan sekali, supaya kamera tidak ikut bergetar mengikuti tiap langkah
  for (const n of ['kiri', 'kanan']) if (F[n]) { const h = 1 / 60, A = []; for (let t = -.3; t <= akhir + .5; t += h) { const q = tempat(F[n], Math.max(0, t)); A.push([q.x, q.y]); } const G = [...Array(19)].map((_, k) => Math.exp(-(((k - 9) / 5) ** 2))), sm = A.map((_, i) => { let x = 0, y = 0, w = 0; G.forEach((g, k) => { const q = A[min(A.length - 1, max(0, i + k - 9))]; x += q[0] * g; y += q[1] * g; w += g; }); return [x / w, y / w]; }); J[n] = (t) => { const u = min(sm.length - 1.001, max(0, (t + .3) / h)), a = floor(u), k = u - a; return [campur(sm[a][0], sm[a + 1][0], k), campur(sm[a][1], sm[a + 1][1], k)]; }; }
  const satu = (i, t, nyata) => { const b = B[i], t1 = B[i + 1]?.t ?? akhir, u = jepit((t - b.t) / max(.05, t1 - b.t)), e = b.gerak === 'cepat' ? 1 - (1 - u) ** 3 : b.gerak === 'masuk' ? u * u : u, v = (k, d) => campur(dua(b[k], 0) ?? d, dua(b[k], 1) ?? d, e); let p, lb = v('lebar', 3.6); const A = J.kiri?.(t), C = J.kanan?.(t); if (b.ikut === 'kiri' || !C) p = A; else if (b.ikut === 'kanan' || !A) p = C; else { p = [(A[0] + C[0]) / 2, (A[1] + C[1]) / 2 * .8]; if (!b.kunci) lb = max(lb, abs(A[0] - C[0]) + 1.45, max(A[1], C[1]) * .75 + 2.1); }
    const h = b.ayun ?? .5, y0 = TINGGI[b.ke || 'badan'] ?? b.ke; return { x: p[0] + v('dx', 0) + h * .020 * lb / 3 * (sin(nyata * 3.1) + .5 * sin(nyata * 7.3)), y: max(lb * (b.bawah ?? .47), p[1] + y0 + v('dy', 0)) + h * .016 * lb / 3 * (cos(nyata * 2.7) + .5 * sin(nyata * 6.1)), lebar: lb, miring: v('miring', 0) + h * .007 * sin(nyata * 2.2), kabur: b.kabur || 0, pandang: v('pandang', .10), maju: v('maju', 0) }; };
  return (t, nyata) => { let i = B.length - 1; while (i > 0 && B[i].t > t + 1e-6) i--; const b = B[i]; let c = satu(i, t, nyata); const al = b.alir ?? .34, u = (t - b.t) / al; if (i && !b.potong && u < 1) { const q = satu(i - 1, t, nyata), k = u * u * u * (u * (u * 6 - 15) + 10); for (const n in c) c[n] = n === 'lebar' ? Math.exp(campur(Math.log(q[n]), Math.log(c[n]), k)) : campur(q[n], c[n], k); } return { ...c, naik: 0, bidikan: blok[i], umur: t - b.t, cambuk: b.pakai === 'cambuk' ? max(0, 1 - (t - b.t) / .10) : 0 }; }; }
/** Jejak asap gelap di sekeliling lawan yang masih siluet, supaya bentuknya tetap samar saat bergerak. */
export function asapSiluet(c, o, t) { for (let i = 0; i < 22; i++) { const u = (t * 1.6 + i / 22 * 3.7) % 1, s = t - u * .42; if (s < 0) continue; const [x, y] = titik(o.p, o.f, s, ['kep', 'B', 'tl', 'tr', 'll', 'lr', 'H', 'kl', 'kr', 'sl', 'sr'][i % 11]), r = (.13 + .15 * u) * (1 - u * .5), a = .85 * (1 - u) * min(1, u * 6), X = x + .06 * sin(i * 9 + t * 4), Y = y + u * .20; const G2 = c.createRadialGradient(X, Y, 0, X, Y, r); G2.addColorStop(0, `rgba(10,7,16,${a})`); G2.addColorStop(1, 'rgba(10,7,16,0)'); c.fillStyle = G2; c.fillRect(X - r, Y - r, r * 2, r * 2); } }
export const W_KAI = ['#2c4a86', '#7fb4ff', '#dcebff', '#ffffff'];
