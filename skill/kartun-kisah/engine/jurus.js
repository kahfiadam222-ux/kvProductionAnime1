// Gaya bertarung tiap petarung: irama, langkah, jarak, dan efeknya mengikuti senjata dan unsurnya.
// Satu jurus ditulis dari sudut pandang penyerang: menghadap +x, mulai di x = 0, lawan ada di x = D (meter). susun() merangkainya menjadi duel di dunia nyata.
import { TOKOH, POSE, luwes, sentakSihir, pose as P, jalur, campur, campurPose, jepit, halus } from './petarung.js';
import { UNSUR, REAKSI_DAMPAK, ROH_PETARUNG } from './dampak.js';
import { SARUNG } from './senjata2d.js';
import { DUA_TANGAN } from './koreo.js';
import { LINCAH, REAKSI_LINCAH } from './lincah.js'; import { KELEBAT } from './kelebat.js';
const PI = Math.PI, TAU = PI * 2;
/** Jangkauan bilah dari genggaman (cm): [pangkal, ujung]. sudut = bilah tidak lurus dengan gagang (sabit). */
export const BILAH = { golok: [18, 94], trisula: [60, 98], katana: [14, 91], bilahKembar: [16, 98], tombakArus: [66, 128], kipas: [14, 42], palu: [62, 108], tombak: [60, 112], sabit: [30, 92, -.86], tongkat: [30, 90], kapak: [40, 108], rapier: [10, 97], jian: [12, 98], keris: [10, 57], tinju: [0, 18], cambuk: [14, 100], benang: [2, 14], cermin: [20, 114], busur: [0, 30] };

// ---------- POSE KHUSUS ----------
export const POSE2 = {
  /** Pose acuan: menyentuh tepi caping (Salju), melipat tangan (Liuk), berdiri penjaga (Rimba), bertumpu tongkat (Malam), dua bilah rendah (Upas), tunduk siaga (Baja). */
  caping: P({ hx: 0, hy: 83, cd: -.10, kp: .10, kl: [-8, 0], kr: [12, 0], zkl: 3, zkr: 4, tl: [20, 160], tr: [16, 80], zl: 32, zr: 27, el: [-.1, -.2, 1, 1], er: [-.6, 0, .5, 1], th: 1.5, alis: .15, mata: .62, simpan: 1, jl: 'siap', jr: 'kepal', tembusL: 1, tembusR: 1 }),
  lipatTangan: P({ hx: 0, hy: 82, cd: 0, kp: -.10, kl: [-4, 0], kr: [4, 0], zkl: 11, zkr: 11, tl: [16.5, 110], tr: [19, 104], zl: -10, zr: -9, el: [.3, -.8, 1, 1], er: [.3, -.8, 1, 1], th: 1.5, alis: .85, mata: .62, simpan: 1, tembusL: 1, tembusR: 1 }),
  penjaga: P({ hx: 0, hy: 83, cd: .05, kp: -.22, kl: [-4, 0], kr: [6, 0], zkl: 1, zkr: 1, tl: [10, 78], tr: [10, 78], zl: 29, zr: 29, el: [-.7, 0, .9, 1], er: [-.7, 0, .9, 1], th: 1.5, alis: 1, mata: .7, simpan: 1 }),
  tongkatTegak: P({ hx: 0, hy: 83, cd: -.06, kp: .02, kl: [-6, 0], kr: [8, 0], tl: [10, 76], tr: [20, 94], zl: 30, zr: 40, el: [-.7, -.1, .6, 1], er: [-.5, -.2, 1, 1], th: 1.57, miring3: .04, alis: .5, mata: .5, jl: 'lemas' }),
  duaBilah: P({ hx: 0, hy: 47, cd: .16, kp: -.20, kl: [-34, 0], kr: [30, 0], zkl: 2, zkr: 26, bkr: 1.0, bkl: .3, tl: [30, 62], tr: [8, 150], zl: 2, zr: 24, el: [-.2, -.5, 1, 1], er: [-.5, .3, 1, 1], th: -.18, thl: -.55, miringR: 1.05, miringL: .95, alis: 1, mata: .8, tembusL: 1, tembusR: 1 }),
  /** Pose acuan kedua: lompat rendah dengan sabit di belakang (Malam), palu dihantam ke tanah (Wira), kipas di dagu (Surya), mengangkat topeng (Gema). */
  /** Lari ringan melayang: satu tangan di dada, lengan lain terayun ke belakang (Salju). */
  /** Berdiri menantang, kaki terbuka, kapak diacungkan ke samping (Kawah). */
  /** Api di atas telapak kiri, golok terkulai di tangan kanan (Bara). */
  panggilApi: P({ hx: 0, hy: 82, cd: -.05, kp: -.05, kl: [-6, 0], kr: [8, 0], zkl: 3, zkr: 4, tl: [26, 114], tr: [12, 76], zl: 27, zr: 25, el: [-.3, -.9, .7, 1], er: [-.6, -.3, .8, 1], th: -.62, miringR: .95, alis: .35, mata: .72, senyum: .5, jl: 'buka' }),
  /** Telapak kiri terjulur tinggi ke depan, benang cahaya menjuntai dari kelima jari, dagu tertunduk menatap tajam (Dalang). */
  juntaiBenang: P({ hx: 0, hy: 81, cd: .06, kp: -.16, kl: [-20, 0], kr: [14, 0], zkl: 4, zkr: 5, tl: [33, 157], tr: [-6, 80], zl: 31, zr: 22, el: [-.1, -1, .9, 1], er: [-.6, -.3, .7, 1], th: 0, alis: 1, mata: .52, senyum: -.5, jl: 'mekar', jr: 'lemas', besarL: .38, benangJari: 1, simpan: 1, tembusL: 1 }),
  /** Petani air: telapak kanan menadah di depan pinggang, kepala tertunduk di balik topi (Levin). */
  tadahAir: P({ hx: 0, hy: 83, cd: .03, kp: -.24, kl: [-9, 0], kr: [7, 0], zkl: 2, zkr: 3, tr: [39, 93], tl: [-7, 78], zr: 17, zl: 22, er: [-.7, -.5, .5, 1], el: [-.7, -.3, .6, 1], th: 0, alis: .3, mata: .5, simpan: 1, jr: 'tadah', jl: 'lemas', rohT: 1, roh: 1 }),
  /** Pendekar air: pedang terangkat di belakang kepala, bilah melintang turun di depan badan, dua jari tangan kiri di depan dada (Levin). */
  segelPedang: P({ hx: 0, hy: 78, cd: .14, kp: -.12, kl: [-25, 0], kr: [20, 0], zkl: 5, zkr: 6, bkr: .2, tr: [-16, 152], tl: [22, 116], zr: 30, zl: 8, er: [-.9, .3, .9, 1], el: [-.2, -.9, .9, 1], th: -.72, miringR: .10, alis: .7, mata: .5, jl: 'segel', tembusR: 1, tembusL: 1, roh: 1 }),
  /** Kipas angin (Naira): tendangan lurus ke langit, satu kipas di atas kepala, satu terbentang ke belakang. */
  tendangLangit: P({ hx: 0, hy: 82, cd: -.16, kp: .02, kl: [-3, 0], kr: [15, 164], zkl: 0, zkr: 21, bkr: .7, tl: [-14, 148], tr: [-46, 104], zl: 15, zr: 28, th: 2.6, thl: 1.9, miringR: .5, alis: .6, mata: .95, tembusL: 1 }),
  /** Berdiri di atas satu tangan: badan terbalik, satu kaki lurus ke langit, satu menekuk, kipas satunya terbuka. */
  tumpuTangan: P({ hx: 0, hy: 104, cd: 3.0, kp: -.26, kl: [-52, 146], kr: [24, 186], zkl: 10, zkr: 4, tl: [4, 5], tr: [44, 44], zl: 8, zr: 26, th: .55, thl: 2.05, miringR: .6, alis: .7, tembusL: 1, tembusR: 1 }),
  /** Kuda-kuda serigala: satu kaki menjulur jauh, lutut lain menekuk rendah, tangan depan hampir menyentuh tanah. */
  kudaSerigala: P({ hx: -10, hy: 40, cd: .30, kp: -.28, kl: [-42, 0], kr: [72, 0], zkl: 12, zkr: 6, bkl: .6, tl: [-46, 98], tr: [36, 26], zl: 26, zr: 24, th: .72, thl: 2.5, miringR: .5, miringL: .4, alis: .7, senyum: .3 }),
  /** Pose khas Emma: satu katana melintang di belakang kepala, satu menyilang di depan badan, kaki terbuka lebar, tertawa menantang. */
  jaringBenang: P({ hx: 0, hy: 75, cd: -.05, kp: .05, kl: [-5, 0], kr: [9, 0], zkl: 24, zkr: 28, tl: [7, 78], tr: [13, 92], zl: 35, zr: 44, jl: 'mekar', jr: 'mekar', simpan: 1, alis: .1, mata: 1.0, mulut: .22, th: 0 }),
  duaKatana: P({ hx: 0, hy: 74, cd: -.10, kp: .16, kl: [-6, 0], kr: [8, 0], zkl: 25, zkr: 27, tl: [-24, 141], tr: [22, 100], zl: 27, zr: 27, thl: .30, th: -1.05, miringL: -1.30, miringR: -.70, gulR: 1.25, tembusL: 1, alis: .55, mulut: .85, senyum: 1, mata: 1.05 }),
  // tiga pedang: yang ketiga digigit, dagu sedikit turun dan mata menatap ke depan
  siagaTiga: P({ hx: -2, hy: 68, cd: .14, kp: -.04, kl: [-38, 0], kr: [30, 0], zkl: 15, zkr: 15, tl: [28, 118], tr: [30, 82], zl: 30, zr: 28, thl: .95, th: -.45, miringL: .8, miringR: .8, alis: 1, mata: .8 }),
  // jongkok rendah lutut terbuka: satu bilah terangkat di belakang kepala, satu menyilang rendah di depan, satu digigit
  macanTiga: P({ hx: -4, hy: 44, cd: .30, kp: -.16, kl: [8, 0], kr: [6, 0], zkl: 30, zkr: 30, tl: [30, 58], tr: [-8, 126], zl: 2, zr: 40, thl: 1.25, th: 1.75, miringL: -1.12, miringR: -1.05, gulR: 1.25, alis: 1, mata: .75, tembusL: 1 }),
  silangTiga: P({ hx: -8, hy: 58, cd: .22, kp: -.10, kl: [-46, 0], kr: [30, 0], zkl: 14, zkr: 14, tl: [24, 104], tr: [22, 96], zl: -10, zr: -10, thl: 2.35, th: 2.1, miringL: -.55, miringR: -.55, alis: 1, mata: .7, tembusL: 1, tembusR: 1 }),
  bukaTiga: P({ hx: 14, hy: 56, cd: .32, kp: -.12, kl: [-54, 0], kr: [44, 0], zkl: 14, zkr: 14, tl: [22, 100], tr: [40, 98], zl: 46, zr: 44, thl: -.62, th: -.42, miringL: 1.0, miringR: 1.0, alis: 1, mata: .85 }),
  siagaKembar: P({ hx: -4, hy: 73, cd: .10, kp: -.04, kl: [-34, 0], kr: [28, 0], tl: [-14, 116], tr: [38, 98], zl: 24, zr: 14, thl: 2.5, th: .75, miringL: .5, miringR: .25, alis: .8, senyum: .5 }),
  tebasKanan: P({ hx: 8, hy: 66, cd: .20, kp: -.08, kl: [-42, 0], kr: [36, 0], tl: [-20, 126], tr: [48, 92], zl: 24, zr: -4, thl: 2.3, th: -.35, miringL: .4, miringR: -.5, gulL: .5, gulR: .6, pd: .35, alis: .9, mulut: .4 }),
  tebasKiri: P({ hx: 6, hy: 68, cd: .16, kp: -.06, kl: [-42, 0], kr: [36, 0], tl: [48, 94], tr: [-8, 128], zl: -4, zr: 24, thl: -.35, th: 2.2, miringL: -.5, miringR: .4, gulL: .6, gulR: .5, pd: -.35, alis: .9, mulut: .4 }),
  silangKembar: P({ hx: -10, hy: 66, cd: -.06, kp: .02, kl: [-40, 0], kr: [28, 0], tl: [22, 126], tr: [10, 118], zl: -6, zr: -6, thl: 2.3, th: 2.0, miringL: .5, miringR: .5, alis: 1, mulut: .1 }),
  bukaKembar: P({ hx: 14, hy: 58, cd: .30, kp: -.08, kl: [-52, 0], kr: [44, 0], tl: [30, 92], tr: [52, 96], zl: 42, zr: 40, thl: -.25, th: -.10, miringL: .75, miringR: .75, alis: 1, mulut: 1 }),
  topiUlar: P({ hx: 0, hy: 82, cd: -.12, kp: .06, kl: [-3, 0], kr: [16, 9], zkl: 1, zkr: 1, bkr: .3, tl: [9, 158], tr: [50, 101], zl: 15, zr: 27, el: [.2, -.2, 1, 1], er: [-.2, -.8, .6, 1], th: .1, alis: .2, mata: .24, senyum: 1.7, jl: 'lemas', jr: 'buka', lepasR: 1, tembusL: 1, tembusR: 1 }),
  /** Telapak menadah ke depan, meracik obat mutlak (Upas). */
  racik: P({ hx: 0, hy: 80, cd: .06, kp: -.08, kl: [-20, 0], kr: [18, 0], zkl: 3, zkr: 3, tl: [36, 112], tr: [40, 104], zl: 10, zr: 12, el: [-.2, -1, .8, 1], er: [-.2, -1, .8, 1], th: .2, alis: .3, mata: .5, senyum: 1.2, jl: 'siap', jr: 'siap', lepasR: 1 }),
  tantangMagma: P({ hx: 0, hy: 78, cd: -.12, kp: .04, kl: [-10, 0], kr: [24, 0], zkl: 15, zkr: 13, tl: [8, 78], tr: [16, 92], zl: 33, zr: 36, el: [-.7, 0, .8, 1], er: [-.6, -.1, 1, 1], th: 1.57, miringR: .42, alis: .45, mata: .92, mulut: .55, jl: 'siap', tembusL: 1, tembusR: 1 }),
  lariBunga: P({ hx: 0, hy: 84, cd: .20, kp: -.10, kl: [4, 0], kr: [-40, 26], zkl: -1, zkr: 2, tl: [22, 116], tr: [-40, 96], zl: 3, zr: 27, el: [-.1, -1, .5, 1], er: [-.6, .1, .6, 1], th: 1.5, alis: .55, mata: .86, mulut: .3, simpan: 1, jl: 'lemas', jr: 'lemas', tembusL: 1, tembusR: 1 }),
  sabitLayang: P({ hx: 0, hy: 94, cd: .50, kp: .02, kl: [4, 66], kr: [-14, 6], zkl: 2, zkr: -2, tl: [44, 146], tr: [-34, 112], zl: 16, zr: 26, el: [.6, -.9, .3, 1], er: [-1, .1, .6, 1], th: -.62, miringR: -.12, alis: .7, mata: .7, jl: 'lemas', tembusL: 1, tembusR: 1 }),
  hantamBumi: P({ hx: 0, hy: 80, cd: .55, kp: -.05, kl: [-62, 14], kr: [2, 50], zkl: 8, zkr: 14, bkr: .5, tr: [0, 142], tl: [20.5, 110], zr: 16, zl: 4, er: [-.8, .6, .8, 1], el: [-.2, -.3, 1, 1], th: -1.0, miringR: -.12, geser: 34, alis: 1, mata: .8, mulut: .5, tembusL: 1, tembusR: 1 }),
  kipasDagu: P({ hx: 0, hy: 84, cd: -.04, kp: .02, kl: [-3, 0], kr: [7, 0], zkl: -3, zkr: -4, tr: [24, 125], tl: [2, 79], zr: 4, zl: 24, er: [.1, -1, .30, 1], el: [-.6, -.1, .8, 1], th: 1.5, alis: .1, mata: .72, senyum: 1.1, simpan: 1, jr: 'genggam', jl: 'lemas', tembusL: 1, tembusR: 1 }),
  angkatTopeng: P({ hx: 0, hy: 84, cd: -.05, kp: .10, kl: [-7, 0], kr: [8, 0], zkl: -1, zkr: 2, tl: [21, 157], tr: [-4, 86], zl: 13, zr: 27, el: [.1, -.1, 1, 1], er: [-.8, -.2, .7, 1], th: 1.75, miringR: .22, toleh: -1.1, alis: .35, mata: .62, jl: 'lemas', tembusL: 1, tembusR: 1 }),
  tundukSiaga: P({ hx: 0, hy: 83, cd: .02, kp: -.40, kl: [-10, 0], kr: [14, 0], zkl: 6, zkr: 7, tl: [6, 77], tr: [12, 75], zl: 25, zr: 25, el: [-.9, 0, .45, 1], er: [-.9, 0, .45, 1], th: 1.5, alis: 1, mata: .55, simpan: 1, jl: 'kepal', jr: 'kepal' }),
  // iai: badan rendah, tangan di gagang, bilah masih di sarung
  iai: P({ hx: -8, hy: 60, cd: .44, kp: -.30, kl: [-50, 0], kr: [30, 0], tl: [-6, 72], tr: [17, 77], th: SARUNG, sl: -1, sr: -1, alis: 1, mata: .62, sarung: 1 }),
  /** Kuda-kuda petir: badan condong hampir mendatar, kaki belakang terjulur, gagang turun ke depan, sarung naik ke belakang. */
  kudaPetir: P({ hx: 0, hy: 59, cd: 1.20, kp: .42, kl: [-76, 0], kr: [36, 0], tl: [17, 55], tr: [36, 45], zl: 21, zr: -21, el: [-.75, .75, .35, 1], er: [.5, -.6, .6, 1], th: 2.64, sarungD: -.40, sl: -1, sr: -1, alis: 1, mata: .55, sarung: 1, tembusL: 1, tembusR: 1 }),
  iaiRapat: P({ hx: -2, hy: 52, cd: .60, kp: -.42, kl: [-54, 0], kr: [30, 0], tl: [0, 62], tr: [22, 66], th: SARUNG, sl: -1, sr: -1, alis: 1, mata: .9, sarung: 1 }),
  iaiLepas: P({ hx: 12, hy: 48, cd: .62, kp: -.50, kl: [-66, 0], kr: [38, 0], tl: [-34, 60], tr: [66, 66], th: -.04, alis: 1, mata: .8 }),
  iaiNaik: P({ hx: 8, hy: 74, cd: .10, kp: .10, kl: [-46, 0], kr: [38, 0], tl: [-30, 92], tr: [44, 138], th: 1.05, alis: 1, mulut: .2 }),
  iaiSilang: P({ hx: 6, hy: 58, cd: .40, kp: -.2, kl: [-56, 0], kr: [40, 0], tl: [-26, 70], tr: [40, 64], th: -.95, alis: 1 }),
  noto: P({ hx: -2, hy: 66, cd: .20, kp: -.30, kl: [-46, 0], kr: [28, 0], tl: [-8, 76], tr: [30, 96], th: 2.5, sl: -1, alis: .9, mata: .35 }),
  notoMasuk: P({ hx: -2, hy: 66, cd: .18, kp: -.34, kl: [-46, 0], kr: [28, 0], tl: [-8, 76], tr: [30, 84], th: SARUNG - .06, sl: -1, sr: -1, alis: .9, mata: .22 }),
  usai: P({ hx: 0, hy: 78, cd: .06, kp: -.16, kl: [-26, 0], kr: [18, 0], tl: [-8, 84], tr: [18, 88], th: SARUNG, sl: -1, sr: -1, alis: .8, mata: .7, sarung: 1 }),
  // ringan: kipas
  ringan: P({ hx: -2, hy: 83, cd: .02, kp: .02, kl: [-12, 6], kr: [16, 0], tl: [-30, 112], tr: [38, 104], th: .9, thl: 2.4, alis: .5 }),
  lipat: P({ hx: 0, hy: 72, cd: .30, kp: -.1, kl: [-20, 42], kr: [18, 40], tl: [-30, 86], tr: [34, 82], th: .4, thl: 2.6, alis: .8 }),
  layang: P({ hx: 0, hy: 84, cd: -.10, kp: -.25, kl: [-26, 26], kr: [18, 38], tl: [-42, 126], tr: [46, 118], th: .7, thl: 2.3, alis: .8 }),
  kibas: P({ hx: 6, hy: 74, cd: .30, kp: -.30, kl: [-34, 20], kr: [26, 30], tl: [18, 74], tr: [60, 88], th: -.45, thl: -.2, alis: 1, mulut: .4 }),
  kibasBalik: P({ hx: -2, hy: 78, cd: -.18, kp: .05, kl: [-26, 0], kr: [28, 0], tl: [38, 126], tr: [-20, 128], th: 2.2, thl: 1.2, alis: .9, mulut: .2 }),
  // golok: berat, maju terus
  pikul: P({ hx: -4, hy: 79, cd: .03, kp: -.04, kl: [-28, 0], kr: [24, 0], tl: [-20, 82], tr: [22, 112], th: 2.2, alis: 1 }),
  bacok1: P({ hx: 10, hy: 63, cd: .38, kp: -.22, kl: [-52, 0], kr: [44, 0], tl: [-26, 90], tr: [54, 70], th: -.78, alis: 1, mulut: .7 }),
  bacok2: P({ hx: 6, hy: 71, cd: -.04, kp: .05, kl: [-46, 0], kr: [42, 0], tl: [-32, 84], tr: [40, 134], th: 1.4, alis: 1, mulut: .5 }),
  putarAncang: P({ hx: 0, hy: 72, cd: .16, kl: [-24, 8], kr: [22, 0], tl: [14, 122], tr: [-6, 146], th: 2.9, alis: 1, mulut: .3 }),
  bacok3: P({ hx: 16, hy: 49, cd: .68, kp: -.45, kl: [-54, 0], kr: [44, 0], tl: [38, 58], tr: [58, 46], th: -.42, alis: 1, mulut: 1, dua: 1 }),
  // trisula: melingkar
  arus: P({ hx: -4, hy: 74, cd: .06, kl: [-34, 0], kr: [28, 0], tl: [10, 96], tr: [34, 102], th: 1.15, alis: .6, dua: 1 }),
  arusPutar: P({ hx: -8, hy: 72, cd: -.04, kl: [-36, 0], kr: [30, 0], tl: [-22, 112], tr: [42, 108], th: 1.15, alis: .8 }),
  ombak: P({ hx: 16, hy: 58, cd: .44, kp: -.28, kl: [-62, 0], kr: [46, 0], tl: [20, 88], tr: [60, 90], th: .05, alis: .9, mulut: .3, dua: 1 }),
  kaitAtas: P({ hx: 2, hy: 74, cd: -.14, kp: .08, kl: [-40, 0], kr: [34, 0], tl: [20, 110], tr: [40, 128], th: 1.25, alis: .8, dua: 1 }),
  // tombak: meluncur, satu titik
  luncur: P({ hx: -2, hy: 64, cd: .28, kp: -.14, kl: [-36, 0], kr: [26, 0], tl: [-2, 84], tr: [22, 86], th: .08, alis: .7, dua: 1 }),
  tusukJauh: P({ hx: 20, hy: 55, cd: .46, kp: -.28, kl: [-68, 0], kr: [46, 0], tl: [30, 92], tr: [70, 92], th: .02, alis: .9, dua: 1 }),
  // busur: jaga jarak
  busurLutut: P({ hx: -4, hy: 50, cd: .02, kp: -.04, kl: [-42, 0], kr: [28, 0], tl: [52, 96], tr: [0, 93], th: 0, alis: 1 }),
  busurLepas: P({ hx: -6, hy: 50, cd: -.04, kp: -.02, kl: [-42, 0], kr: [28, 0], tl: [53, 97], tr: [-20, 96], th: 0, sr: 1, alis: 1, lepas: 1 }),
  busurUdara: P({ hx: 0, hy: 84, cd: -.05, kp: -.3, kl: [-24, 40], kr: [16, 34], tl: [48, 112], tr: [-4, 118], th: -.3, alis: 1 }),
  // sabit: tenggelam lalu menyapu
  tenggelam: P({ hx: 0, hy: 82, cd: .08, kp: -.32, kl: [-12, 0], kr: [14, 0], tl: [10, 96], tr: [22, 104], th: 1.55, alis: .6, mata: .6, dua: 1 }),
  sapuAncang: P({ hx: -10, hy: 79, cd: -.26, kp: .1, kl: [-38, 0], kr: [30, 0], tl: [-6, 132], tr: [10, 144], th: 2.7, alis: 1, dua: 1 }),
  sapu: P({ hx: 12, hy: 60, cd: .40, kp: -.3, kl: [-54, 0], kr: [42, 0], tl: [30, 84], tr: [56, 82], th: -.30, alis: 1, mulut: .2, dua: 1 }),
  // tongkat: memantul dan bertumpu
  pusarTongkat: P({ hx: 0, hy: 80, cd: .05, kl: [-22, 0], kr: [22, 0], tl: [-24, 96], tr: [36, 112], th: 1.5, alis: .6 }),
  tumpu: P({ hx: 0, hy: 92, cd: .62, kp: -.2, kl: [-34, 62], kr: [6, 74], tl: [30, 116], tr: [40, 102], th: -1.30, alis: .8, dua: 1 }),
  hantamTongkat: P({ hx: 12, hy: 58, cd: .50, kp: -.35, kl: [-46, 0], kr: [38, 0], tl: [44, 66], tr: [54, 64], th: -.22, alis: 1, mulut: .7, dua: 1 }),
  // kapak: diseret, lalu dihantam ke atas
  seret: P({ hx: 6, hy: 72, cd: .36, kp: -.22, kl: [-38, 0], kr: [30, 0], tl: [24, 82], tr: [-20, 64], th: 3.72, alis: 1 }),
  seret2: P({ hx: 6, hy: 73, cd: .36, kp: -.22, kl: [10, 4], kr: [-14, 0], tl: [24, 82], tr: [-20, 64], th: 3.72, alis: 1 }),
  ayunBawah: P({ hx: 14, hy: 58, cd: .30, kp: -.1, kl: [-48, 0], kr: [40, 0], tl: [36, 62], tr: [40, 50], th: 5.30, alis: 1, mulut: .5, dua: 1 }),
  letusAtas: P({ hx: 2, hy: 82, cd: -.24, kp: .16, kl: [-42, 0], kr: [34, 0], tl: [14, 150], tr: [26, 158], th: 7.85, alis: 1, mulut: 1, dua: 1 }),
  // rapier: anggar
  anggar: P({ hx: -6, hy: 72, cd: -.05, kp: .02, kl: [-34, 0], kr: [30, 0], tl: [-44, 118], tr: [40, 104], th: .12, alis: .7 }),
  anggarTusuk: P({ hx: 4, hy: 69, cd: .16, kp: -.08, kl: [-42, 0], kr: [38, 0], tl: [-46, 110], tr: [62, 112], th: .02, alis: .9 }),
  terjang: P({ hx: 24, hy: 45, cd: .38, kp: -.28, kl: [-78, 0], kr: [54, 0], tl: [-40, 74], tr: [80, 90], th: .05, alis: 1 }),
  // keris: merayap, tusukan pendek
  rayap: P({ hx: -4, hy: 45, cd: .74, kp: -.55, kl: [-52, 0], kr: [30, 0], tl: [-32, 44], tr: [44, 52], th: .35, thl: 2.9, alis: .9, mata: .8 }),
  rayap2: P({ hx: 2, hy: 44, cd: .78, kp: -.58, kl: [-8, 0], kr: [-20, 4], tl: [-28, 46], tr: [46, 50], th: .35, thl: 2.9, alis: .9, mata: .8 }),
  tusukKa: P({ hx: 8, hy: 57, cd: .36, kp: -.24, kl: [-42, 0], kr: [32, 0], tl: [-8, 78], tr: [60, 90], th: .12, thl: .7, alis: 1 }),
  tusukKi: P({ hx: 11, hy: 55, cd: .42, kp: -.24, kl: [-40, 0], kr: [34, 0], tl: [60, 102], tr: [2, 82], th: .8, thl: .08, alis: 1 }),
  santaiUlar: P({ hx: 0, hy: 82, cd: -.04, kp: .02, kl: [-12, 0], kr: [14, 0], zkl: 2, zkr: 2, tl: [2, 80], tr: [30, 92], zl: 23, zr: 22, el: [-.7, -.2, .7, 1], er: [-.4, -.8, .6, 1], th: .1, alis: .3, mata: .5, senyum: 1.2, lepasR: 1 }),
  // tinju
  guard: P({ hx: -4, hy: 74, cd: .16, kp: -.12, kl: [-30, 0], kr: [26, 0], tl: [34, 114], tr: [20, 110], alis: 1 }),
  merunduk: P({ hx: 8, hy: 54, cd: .46, kp: -.3, kl: [-36, 0], kr: [30, 0], tl: [42, 82], tr: [28, 82], alis: 1 }),
  jab: P({ hx: 8, hy: 71, cd: .24, kp: -.12, kl: [-40, 0], kr: [34, 0], tl: [68, 114], tr: [16, 108], alis: 1, mulut: .3 }),
  silang: P({ hx: 16, hy: 66, cd: .40, kp: -.24, kl: [-54, 0], kr: [42, 0], tl: [6, 106], tr: [70, 110], alis: 1, mulut: .8 }),
  kait: P({ hx: 12, hy: 67, cd: .14, kp: -.1, kl: [-44, 0], kr: [40, 0], tl: [58, 122], tr: [14, 104], sl: -1, alis: 1, mulut: .6 }),
  uppercut: P({ hx: 8, hy: 88, cd: -.14, kp: .16, kl: [-30, 10], kr: [30, 0], tl: [-8, 100], tr: [42, 160], sr: 1, alis: 1, mulut: 1 }),
  // cambuk: menari dan melenting
  tari: P({ hx: -4, hy: 81, cd: -.07, kl: [-18, 0], kr: [18, 3], tl: [-38, 124], tr: [34, 96], th: .5, alis: .4 }),
  lenting: P({ hx: -8, hy: 64, cd: -1.02, kp: .22, kl: [-32, 0], kr: [30, 0], tl: [-72, 66], tr: [-30, 124], th: 2.3, alis: .5, mata: 1.1 }),
  lecut: P({ hx: 10, hy: 72, cd: .26, kp: -.12, kl: [-46, 0], kr: [38, 0], tl: [-38, 104], tr: [60, 112], th: .06, alis: .9 }),
  tarikBelit: P({ hx: -16, hy: 64, cd: -.34, kp: .1, kl: [-52, 0], kr: [22, 0], tl: [6, 92], tr: [2, 92], th: .25, alis: 1 }),
  // benang: nyaris tak bergerak
  isyarat: P({ hx: 0, hy: 85, cd: -.02, kp: .02, kl: [-12, 0], kr: [13, 0], tl: [-28, 92], tr: [40, 104], th: .7, thl: 2.4, alis: .5 }),
  isyaratNaik: P({ hx: 0, hy: 85, cd: -.06, kp: .06, kl: [-12, 0], kr: [13, 0], tl: [-32, 134], tr: [46, 144], th: 1.35, thl: 1.8, alis: .7 }),
  isyaratTurun: P({ hx: 0, hy: 83, cd: .06, kp: -.14, kl: [-14, 0], kr: [15, 0], tl: [-36, 80], tr: [52, 76], th: -.35, thl: 3.5, alis: .9 }),
  // umum
  boneka: P({ hx: 0, hy: 86, cd: .10, kp: -.45, kl: [-10, 10], kr: [8, 6], tl: [-34, 142], tr: [34, 136], th: -1.2, alis: -.5, mata: .3 }),
  beku: P({ hx: -10, hy: 72, cd: -.20, kp: .12, kl: [-36, 0], kr: [22, 0], tl: [-30, 112], tr: [28, 112], th: 2.2, alis: -.4, mulut: .4, mata: 1.1 }),
  condongBelakang: P({ hx: -14, hy: 70, cd: -.52, kp: .30, kl: [-40, 0], kr: [30, 0], tl: [-46, 88], tr: [8, 120], th: 2.0, alis: .6, mata: 1.1 }),
  jatuhTelentang: P({ hx: 0, hy: 60, cd: -.30, kp: .35, kl: [16, 70], kr: [36, 58], tl: [-34, 112], tr: [30, 118], th: 2.4, alis: -.6, mulut: 1, mata: .35 }),
  mendarat: P({ hx: 0, hy: 50, cd: .36, kp: -.2, kl: [-34, 0], kr: [30, 0], tl: [-34, 60], tr: [38, 62], th: .4, alis: 1 }),
};
export const pose = (n) => { const q = typeof n === 'string' ? POSE2[n] || POSE[n] : n; if (!q) throw new Error('Pose tidak dikenal: ' + n); return q; };

// ---------- JALUR NILAI: [[t, nilai, gerak]] ----------
const MUD = { cepat: (k) => 1 - (1 - k) ** 4, lurus: (k) => k, masuk: (k) => k * k * k, lembut: (k) => k * k * (3 - 2 * k), jatuh: (k) => k * k, naik: (k) => 1 - (1 - k) * (1 - k), langsung: (k) => (k >= 1 ? 1 : 0) };
export const nilai = (J, t) => { if (!J.length) return 0; if (t <= J[0][0]) return J[0][1]; for (let i = 1; i < J.length; i++) if (t < J[i][0]) { const [a, p] = J[i - 1], [b, q, m] = J[i]; return p + (q - p) * MUD[m || 'lembut']((t - a) / (b - a)); } return J[J.length - 1][1]; };
const tangga = (J, t) => { let v = J[0][1]; for (const q of J) if (q[0] <= t + 1e-6) v = q[1]; return v; };
// unsur yang dilepas dari tubuh tokoh, dan seberapa kuat badannya tersentak
const SIHIR = { sabitAngin: .8, setrum: .6, himpun: .7, panah: .5, kolam: .8, jerat: .8, belit: .7, asap: .4, rayapan: .9, racunKerja: .5, racunMutlak: 1, obatMutlak: .8, pilar: 1.2, mekarEs: 1, kristal: .8, jalurEs: .8, kembar: .7, gelegar: 1.2, cincinAir: .7, belahMagma: 1.3, tali: .6, sabitTerbang: .8, tekan: 1 };
/** Potong jalur di t: nilai saat itu dikunci, sisanya dibuang. Jurus baru selalu menang atas jurus yang belum selesai. */
const potong = (J, t, ambil) => { const v = ambil(J, t); while (J.length && J[J.length - 1][0] >= t - 1e-6) J.pop(); J.push([t, v]); };

// ---------- GAYA ----------
// jurus(K) -> { lama, pose:[[t, nama|pose, gerak, ubahan]], x, y, r:[[t, nilai, gerak]], tampak, kena:[[t, jenis, kuat, dorong]], tebas:[[t0, t1, kuat]], efek:[...] }
// K = { D: jarak lawan, z: skala }. x maju ke arah lawan. Balik badan: arah:[[t, 1|-1]] (1 = tetap menghadap arah awal).
export const GAYA = {
  guntur: { nama: 'Iai kilat', irama: 'diam, meledak, diam', siaga: 'iai',
    jurus: {
      /** Satu tebasan menembus lawan. Garisnya baru menyala saat pedang kembali ke sarung. */
      sekali: ({ D }) => ({ lama: 1.95, pose: [[0, 'iai', 'lembut'], [.30, 'kudaPetir', 'lembut'], [.53, 'kudaPetir'], [.56, 'iaiLepas', 'cepat'], [1.02, 'iaiLepas', 'lurus', { hy: 50, hx: 9 }], [1.30, 'noto', 'lembut'], [1.46, 'notoMasuk', 'lembut'], [1.60, 'usai', 'cepat'], [1.95, 'usai']], x: [[0, 0], [.52, .02], [.585, D + 1.02, 'lurus'], [.95, D + 1.24, 'cepat']], tampak: [[0, 1], [.515, 1], [.53, 0, 'lurus'], [.57, 0], [.585, 1, 'lurus']], sarung: 1,
        efek: [{ j: 'setrum', t: .08, lama: .44, x: -.18, y: .62, kuat: .5 }, { j: 'lesat', t: .515, x0: 0, y0: .82, x1: D + 1.02, y1: .74, lama: .34 }, { j: 'garis', t: .555, nyala: 1.60, x: D, y: 1.02, a: .16, L: 1.9 }, { j: 'klik', t: 1.58 }], kena: [[1.60, 'tebas', 1, .5]] }),
      /** Rentetan: tiga sambaran bolak-balik, badannya hanya terlihat sekejap di tiap ujung. */
      rentet: ({ D }) => ({ lama: 2.10, pose: [[0, 'iai'], [.24, 'kudaPetir', 'lembut'], [.39, 'kudaPetir'], [.42, 'iaiLepas', 'cepat'], [.52, 'iaiLepas'], [.555, 'iaiNaik', 'cepat'], [.64, 'iaiNaik'], [.675, 'iaiSilang', 'cepat'], [.76, 'iaiSilang'], [.80, 'iaiLepas', 'cepat'], [1.20, 'iaiLepas', 'lurus', { hy: 50, hx: 9 }], [1.46, 'noto', 'lembut'], [1.60, 'notoMasuk', 'lembut'], [1.74, 'usai', 'cepat'], [2.1, 'usai']],
        x: [[0, 0], [.38, .02], [.42, D + .85, 'lurus'], [.52, D + .92, 'cepat'], [.555, D - .62, 'lurus'], [.64, D - .66, 'cepat'], [.675, D + .55, 'lurus'], [.76, D + .60, 'cepat'], [.80, D - 1.30, 'lurus'], [1.15, D - 1.52, 'cepat']], y: [[0, 0], [.52, 0], [.555, .62, 'lurus'], [.64, .70], [.675, .95, 'lurus'], [.76, .92], [.80, 0, 'lurus']], arah: [[0, 1], [.52, -1], [.64, 1], [.76, -1]], tampak: [[0, 1], [.38, 1], [.385, 0, 'lurus'], [.415, 0], [.42, 1, 'lurus'], [.52, 1], [.525, 0, 'lurus'], [.55, 0], [.555, 1, 'lurus'], [.64, 1], [.645, 0, 'lurus'], [.67, 0], [.675, 1, 'lurus'], [.76, 1], [.765, 0, 'lurus'], [.795, 0], [.80, 1, 'lurus']], sarung: 1,
        efek: [{ j: 'setrum', t: .04, lama: .36, x: -.18, y: .62, kuat: .6 }, { j: 'lesat', t: .38, x0: 0, y0: .82, x1: D + .85, y1: .74, lama: .40 }, { j: 'lesat', t: .52, x0: D + .92, y0: .85, x1: D - .62, y1: 1.5, lama: .36 }, { j: 'lesat', t: .64, x0: D - .66, y0: 1.55, x1: D + .55, y1: 1.75, lama: .32 }, { j: 'lesat', t: .76, x0: D + .60, y0: 1.75, x1: D - 1.30, y1: .72, lama: .40 },
          { j: 'garis', t: .405, nyala: 1.74, x: D, y: 1.00, a: .14, L: 1.9 }, { j: 'garis', t: .54, nyala: 1.76, x: D, y: 1.15, a: -.46, L: 1.9 }, { j: 'garis', t: .66, nyala: 1.78, x: D, y: 1.35, a: .30, L: 1.7 }, { j: 'garis', t: .78, nyala: 1.80, x: D, y: 1.15, a: .60, L: 2.1 }, { j: 'klik', t: 1.72 }], kena: [[1.74, 'tebas', 1.2, .8]] }),
      /** Gaya tiga pedang (evolusi): dua di tangan, satu digigit. Lengan menyilang rendah, lalu menerjang dan ketiganya membelah sekaligus. */
      tigaTaring: ({ D }) => ({ lama: 1.75, pose: [[0, 'siagaTiga', 'lembut'], [.36, 'silangTiga', 'lembut'], [.50, 'silangTiga', 'lurus', { hy: 54 }], [.58, 'bukaTiga', 'cepat'], [1.10, 'bukaTiga', 'lurus', { hy: 52, hx: 16 }], [1.75, 'siagaTiga', 'lembut']], x: [[0, 0], [.48, -.05], [.59, D + .95, 'lurus'], [1.05, D + 1.18, 'cepat']], tebas: [[.49, .62, 1.4]], efek: [{ j: 'setrum', t: .10, lama: .40, x: -.18, y: .62, kuat: .5 }, { j: 'lesat', t: .50, x0: 0, y0: .82, x1: D + .95, y1: .74, lama: .34 }, { j: 'garis', t: .55, nyala: .60, x: D, y: 1.05, a: .5, L: 1.8 }, { j: 'garis', t: .56, nyala: .63, x: D, y: 1.05, a: -.5, L: 1.8 }, { j: 'garis', t: .57, nyala: .67, x: D, y: 1.35, a: .02, L: 1.9 }], kena: [[.60, 'tebas', 1.4, .8]] }),
      /** Dari jongkok rendah melompat tinggi, berputar di udara, lalu jatuh membelah dengan tiga bilah. */
      lompatMacan: ({ D }) => ({ lama: 2.0, pose: [[0, 'macanTiga', 'lembut'], [.34, 'macanTiga', 'lembut', { hy: 40 }], [.44, 'silangTiga', 'cepat', { hy: 78 }], [.72, 'silangTiga', 'lurus', { hy: 72 }], [.86, 'bukaTiga', 'cepat', { hy: 46 }], [1.24, 'bukaTiga', 'lurus', { hy: 45 }], [1.6, 'macanTiga', 'lembut'], [2.0, 'macanTiga']], x: [[0, 0], [.36, -.04], [.84, D - .80, 'lurus'], [1.2, D - .70, 'cepat']], y: [[0, 0], [.36, 0], [.60, 1.05, 'cepat'], [.70, 1.0], [.85, 0, 'lurus']], hadap: [[0, 60], [.40, 60], [.82, 384, 'lembut'], [1.3, 384], [1.7, 420, 'lembut'], [2.0, 420]], tebas: [[.40, .62, .8], [.72, .90, 1.5]], efek: [{ j: 'setrum', t: .06, lama: .32, x: -.1, y: .5, kuat: .6 }, { j: 'garis', t: .80, nyala: .86, x: D, y: 1.15, a: 1.1, L: 1.9 }, { j: 'garis', t: .82, nyala: .89, x: D, y: 1.05, a: -1.0, L: 1.9 }, { j: 'garis', t: .84, nyala: .93, x: D, y: .95, a: .05, L: 2.1 }, { j: 'retak', t: .86, x: D - .3, R: .8 }], kena: [[.87, 'tebas', 1.6, .9]] }),
      /** Berputar dua kali dengan tiga bilah terbentang. */
      pusarTiga: ({ D }) => ({ lama: 1.9, pose: [[0, 'siagaTiga', 'lembut'], [.30, 'silangTiga', 'lembut'], [.42, 'bukaTiga', 'cepat', { hy: 66, cd: .06 }], [1.02, 'bukaTiga', 'lurus', { hy: 62, cd: .06 }], [1.14, 'bukaTiga', 'cepat', { hy: 50 }], [1.40, 'bukaTiga', 'lurus', { hy: 50 }], [1.9, 'siagaTiga', 'lembut']], x: [[0, 0], [.30, .04], [1.05, D - .95, 'lembut'], [1.14, D - .85, 'cepat']], hadap: [[0, 24], [.32, 24], [1.10, 744, 'lembut'], [1.9, 744]], tebas: [[.40, 1.12, 1]], efek: [{ j: 'garis', t: .60, nyala: .64, x: D, y: 1.2, a: .2, L: 1.6 }, { j: 'garis', t: .86, nyala: .90, x: D, y: .95, a: -.25, L: 1.7 }, { j: 'garis', t: 1.10, nyala: 1.15, x: D, y: 1.08, a: .45, L: 1.9 }], kena: [[.62, 'tebas', .5, .1], [.88, 'tebas', .6, .1], [1.13, 'tebas', 1.2, .7]] }),
    }, elak: 'lesatMundur', tangkis: 'iaiNaik' },
  bayu: { nama: 'Tendangan serigala angin', irama: 'mengambang lalu melecut', siaga: 'ringan',
    jurus: {
      /** Turun rendah, berputar di atas tangan, mendarat, lalu tendangan lurus ke langit yang melempar sabit angin. */
      serigalaMenari: ({ D }) => ({ lama: 2.30, pose: [[0, 'ringan'], [.26, 'kudaSerigala', 'lembut'], [.40, 'kudaSerigala'], [.72, 'tumpuTangan', 'lembut'], [.96, 'tumpuTangan', 'lurus', { kl: [44, 150], kr: [-34, 168] }], [1.22, 'kudaSerigala', 'lembut'], [1.34, 'kudaSerigala'], [1.50, 'tendangLangit', 'cepat'], [1.86, 'tendangLangit'], [2.30, 'ringan', 'lembut']], x: [[0, 0], [.26, .10], [.96, (D - 1.0) * .6, 'lembut'], [1.34, D - 1.05, 'lembut'], [1.50, D - .80, 'cepat']], tebas: [[.74, .96, .8]], efek: [{ j: 'sabitAngin', t: 1.47, x0: D - .5, y0: .5, x1: D + .3, y1: 2.3, lama: .36, z: .75 }], kena: [[.90, 'tendang', .6, .25], [1.49, 'tendang', 1.2, .9]] }),
      /** Salto ke belakang melewati serangan, lalu mengibas sabit angin dari udara. */
      saltoKibas: ({ D }) => ({ lama: 1.35, pose: [[0, 'ringan'], [.10, 'mendarat', 'cepat', { th: .9, thl: 2.4 }], [.26, 'layang', 'cepat'], [.44, 'lipat', 'lembut'], [.62, 'layang', 'lembut'], [.72, 'kibasBalik', 'lembut', { kl: [-24, 30], kr: [20, 36] }], [.82, 'kibas', 'cepat'], [1.02, 'kibas'], [1.16, 'mendarat', 'cepat'], [1.35, 'ringan', 'lembut']], x: [[0, 0], [.10, 0], [.62, -.30, 'lurus'], [1.12, -.55, 'lurus']], y: [[0, 0], [.10, 0], [.46, 1.10, 'naik'], [.80, 1.02, 'lembut'], [1.12, 0, 'jatuh']], r: [[0, 0], [.14, 0], [.62, TAU, 'lembut'], [.6201, 0]],
        tebas: [[.72, .86, 1]], efek: [{ j: 'sabitAngin', t: .80, x0: .30, y0: 1.75, x1: D + .3, y1: .75, lama: .34, z: .62 }], kena: [[1.05, 'tebas', .7, .3]] }),
      /** Kibasan ganda dari tanah: dua sabit angin menyilang. */
      gandaKibas: ({ D }) => ({ lama: 1.10, pose: [[0, 'ringan'], [.18, 'kibasBalik', 'lembut'], [.27, 'kibas', 'cepat', { kl: [-40, 0], kr: [34, 0] }], [.44, 'kibasBalik', 'lembut'], [.53, 'kibas', 'cepat', { kl: [-40, 0], kr: [34, 0], th: .5, tr: [58, 116] }], [.80, 'kibas', 'lurus', { kl: [-40, 0], kr: [34, 0], th: .5, tr: [58, 116] }], [1.10, 'ringan', 'lembut']], x: [[0, 0], [.27, .18, 'cepat'], [.53, .34, 'cepat']], tebas: [[.18, .30, 1], [.44, .56, 1]], efek: [{ j: 'sabitAngin', t: .24, x0: .40, y0: 1.15, x1: D + .4, y1: 1.05, lama: .34, z: .55 }, { j: 'sabitAngin', t: .50, x0: .45, y0: 1.25, x1: D + .4, y1: 1.20, lama: .32, z: .70 }], kena: [[.52, 'tebas', .6, .2], [.76, 'tebas', .9, .45]] }),
    }, elak: 'saltoMundur', tangkis: 'kibasBalik' },
  bara: { nama: 'Bacokan berantai', irama: 'makin cepat', siaga: 'pikul',
    jurus: {
      /** Tiga bacokan, jeda di antaranya makin pendek. Yang terakhir berputar penuh dan jatuh dari atas. */
      rantai: ({ D }) => ({ lama: 1.75, pose: [[0, 'pikul'], [.24, 'ancang', 'lembut', { dua: 1 }], [.33, 'bacok1', 'cepat'], [.47, 'bacok1'], [.55, 'bacok2', 'cepat'], [.63, 'bacok2'], [.70, 'putarAncang', 'cepat'], [.74, 'putarAncang'], [.82, 'bacok3', 'cepat'], [1.28, 'bacok3'], [1.75, 'pikul', 'lembut']], x: [[0, 0], [.24, .10], [.35, (D - 1.05) * .55, 'cepat'], [.48, (D - 1.05) * .58], [.56, (D - 1.05) * .85, 'cepat'], [.66, D - 1.02], [.84, D - .88, 'cepat']], y: [[0, 0], [.64, 0], [.73, .30, 'naik'], [.82, 0, 'jatuh']], arah: [[0, 1], [.66, -1], [.72, 1]],
        tebas: [[.25, .36, .75], [.49, .58, .9], [.70, .84, 1.25]], efek: [{ j: 'retak', t: .82, x: D - .05, R: .8 }], kena: [[.32, 'tebas', .6, .22], [.54, 'tebas', .7, .2], [.81, 'tebas', 1.2, .75]] }),
      /** Golok diseret memercik di lantai, lalu ditarik ke atas. */
      seretApi: ({ D }) => ({ lama: 1.35, pose: [[0, 'pikul'], [.16, 'seret', 'lembut', { th: 3.55 }], [.30, 'seret2', 'lurus', { th: 3.55 }], [.42, 'seret', 'lurus', { th: 3.55 }], [.50, 'ayunBawah', 'cepat', { th: 5.2 }], [.58, 'bacok2', 'cepat', { th: 7.7 }], [.95, 'bacok2', 'lembut', { th: 7.75 }], [.951, 'bacok2', 'langsung', { th: 1.45 }], [1.35, 'pikul', 'lembut']], x: [[0, 0], [.14, .02], [.46, D - 1.1, 'lurus'], [.60, D - .92, 'cepat']], tebas: [[.16, .46, .35], [.46, .62, 1.2]], efek: [{ j: 'seretan', t: .16, lama: .32, x0: -.75, x1: D - 1.75 }], kena: [[.56, 'tebas', 1.1, .6]] }),
    }, elak: 'elak', tangkis: 'tangkis' },
  tirta: { nama: 'Arus balik', irama: 'tak pernah putus', siaga: 'arus',
    jurus: {
      /** Trisula berputar menelan serangan, lalu tenaganya dikembalikan sebagai satu tusukan ombak. */
      arusBalik: ({ D }) => ({ lama: 1.75, pose: [[0, 'arus'], [.10, 'arusPutar', 'lembut'], [.62, 'arusPutar', 'lurus', { th: 1.15 - TAU * 1.5 }], [.74, 'ombak', 'cepat', { th: .05 - TAU * 2 }], [1.02, 'ombak', 'lurus', { th: .05 - TAU * 2, hx: 20 }], [1.20, 'kaitAtas', 'lembut', { th: 1.25 - TAU * 2 }], [1.201, 'kaitAtas'], [1.75, 'arus', 'lembut']], x: [[0, 0], [.10, -.05], [.60, .12, 'lembut'], [.76, D - 1.42, 'cepat'], [1.0, D - 1.34]], tebas: [[.10, .62, .8], [.64, .80, 1.1]], efek: [{ j: 'cincinAir', t: .10, lama: .56, x: .46, y: 1.08 }], kena: [[.75, 'tusuk', 1, .55]] }),
      /** Dua sapuan melingkar yang menyambung tanpa henti. */
      pasang: ({ D }) => ({ lama: 1.55, pose: [[0, 'arus'], [.20, 'kaitAtas', 'lembut', { th: 2.2 }], [.36, 'ombak', 'lembut', { th: -.7, cd: .3, hy: 64 }], [.52, 'arusPutar', 'lembut', { th: -2.6 }], [.70, 'kaitAtas', 'lembut', { th: -4.3 }], [.86, 'ombak', 'lembut', { th: -6.8, cd: .34, hy: 62 }], [1.15, 'ombak', 'lembut', { th: -6.6, cd: .3, hy: 64 }], [1.151, 'ombak', 'langsung', { th: -.317, cd: .3, hy: 64 }], [1.55, 'arus', 'lembut']], x: [[0, 0], [.36, (D - 1.35) * .6, 'lembut'], [.86, D - 1.32, 'lembut']], tebas: [[.20, .40, 1], [.68, .92, 1.1]], kena: [[.33, 'tebas', .6, .25], [.83, 'tebas', .9, .5]] }),
    }, elak: 'elak', tangkis: 'tangkis' },
  wira: { nama: 'Hantam bumi', irama: 'lambat, berat', siaga: 'siaga',
    jurus: {
      /** Ancang panjang, lalu satu hantaman ke lantai: pilar batu bangkit berurutan sampai ke lawan. */
      pilar: ({ D }) => ({ lama: 2.15, pose: [[0, 'siaga', 'lembut', { dua: 1 }], [.58, 'tinggi', 'lembut', { dua: 1 }], [.72, 'tinggi', 'lurus', { dua: 1, hx: -11, hy: 80, th: 2.45 }], [.82, 'hantam', 'cepat', { th: -.66, tr: [52, 60], hy: 50, dua: 1 }], [1.55, 'hantam', 'lurus', { th: -.66, tr: [52, 60], hy: 51, dua: 1 }], [2.15, 'siaga', 'lembut', { dua: 1 }]], x: [[0, 0], [.70, -.04], [.82, .10, 'cepat']], tebas: [[.72, .83, .6]], efek: [{ j: 'gelegar', t: .81, x: 1.02, R: 2.1 }, { j: 'pilar', t: .87, x0: 1.25, x1: D + .18, n: 7, tinggi: 1.25 }], kena: [[1.02, 'hantam', 1.25, .7]] }),
      /** Sapuan penuh satu putaran, badan ikut terbawa beratnya. */
      sapuPalu: ({ D }) => ({ lama: 1.6, pose: [[0, 'siaga', 'lembut', { dua: 1 }], [.40, 'ancang', 'lembut', { dua: 1, th: 3.0, tr: [-16, 96] }], [.52, 'tebas', 'cepat', { dua: 1, th: -.1, hy: 66 }], [.60, 'ancang', 'lurus', { dua: 1, th: 3.0, tr: [-16, 96] }], [.74, 'tebas', 'cepat', { dua: 1, th: .05, hy: 64 }], [1.15, 'tebas', 'lurus', { dua: 1, th: .0, hy: 64 }], [1.6, 'siaga', 'lembut', { dua: 1 }]], x: [[0, 0], [.40, 0], [.56, (D - 1.2) * .7, 'cepat'], [.76, D - 1.12, 'cepat']], arah: [[0, 1], [.54, -1], [.62, 1]], tebas: [[.42, .56, .7], [.62, .78, 1]], kena: [[.50, 'hantam', .7, .25], [.73, 'hantam', 1.3, .9]] }),
    }, elak: 'tangkis', tangkis: 'tangkis' },
  salju: { nama: 'Satu titik', irama: 'luncur, henti, tusuk', siaga: 'luncur',
    jurus: {
      /** Meluncur tanpa melangkah, berhenti mati, lalu satu tusukan sejauh mungkin. */
      luncurTusuk: ({ D }) => ({ lama: 1.65, pose: [[0, 'luncur'], [.16, 'luncur', 'lembut', { hy: 56, cd: .36 }], [.60, 'luncur', 'lembut', { hy: 58, cd: .20, th: .04, tr: [8, 86] }], [.68, 'luncur', 'lurus', { hy: 60, cd: .14, th: .03, tr: [4, 86] }], [.74, 'tusukJauh', 'cepat'], [1.12, 'tusukJauh'], [1.65, 'luncur', 'lembut']], x: [[0, 0], [.14, -.03], [.60, D - 1.78, 'lembut'], [.68, D - 1.75], [.76, D - 1.55, 'cepat'], [1.12, D - 1.55], [1.60, D - 2.0, 'lembut']], tebas: [[.68, .80, 1]], efek: [{ j: 'jalurEs', t: .10, lama: .52, x0: -.2, x1: D - 1.35, habis: 1.9 }, { j: 'mekarEs', t: .745, x: D - .06, y: 1.0, habis: 1.8 }], kena: [[.745, 'tusuk', 1.05, .4]] }),
      /** Ujung tombak menyentuh lantai: barisan kristal menusuk naik ke arah lawan. */
      barisEs: ({ D }) => ({ lama: 1.6, pose: [[0, 'luncur'], [.26, 'tinggi', 'lembut', { th: 1.9, dua: 1 }], [.36, 'hantam', 'cepat', { th: -.62, tr: [46, 62], hy: 56, dua: 1 }], [1.05, 'hantam', 'lurus', { th: -.62, tr: [46, 62], hy: 57, dua: 1 }], [1.6, 'luncur', 'lembut']], x: [[0, 0], [.36, .08, 'cepat']], tebas: [[.26, .37, .7]], efek: [{ j: 'kristal', t: .37, x0: 1.2, x1: D + .12, n: 8, tinggi: 1.15, habis: 1.9 }], kena: [[.56, 'tusuk', 1, .5]] }),
    }, elak: 'luncurMundur', tangkis: 'tangkis' },
  surya: { nama: 'Panah jarak jauh', irama: 'hening, kilat', siaga: 'busurLutut',
    jurus: {
      /** Salto mundur mengambil jarak, mendarat berlutut, tiga panah dilepas sekaligus. */
      saltoPanah: ({ D }) => ({ lama: 1.75, pose: [[0, 'siaga', 'lembut', { th: 1.4 }], [.10, 'mendarat', 'cepat'], [.24, 'layang', 'cepat', { thl: undefined }], [.38, 'lipat', 'lembut', { thl: undefined }], [.56, 'busurUdara', 'lembut'], [.66, 'busurLutut', 'cepat', { hy: 46 }], [1.00, 'busurLutut', 'lembut', { tr: [-4, 93] }], [1.03, 'busurLepas', 'cepat'], [1.45, 'busurLepas'], [1.75, 'busurLutut', 'lembut']], x: [[0, 0], [.10, 0], [.62, -.62, 'lurus'], [.80, -.68, 'cepat']], y: [[0, 0], [.10, 0], [.36, .92, 'naik'], [.63, 0, 'jatuh']], r: [[0, 0], [.12, 0], [.56, TAU, 'lembut'], [.5601, 0]],
        efek: [{ j: 'himpun', t: .66, lama: .36, tangan: 1 }, { j: 'panah', t: 1.01, x0: -.12, y0: .94, x1: D, y1: 1.02, lama: .06, sebar: 3 }], kena: [[1.07, 'tembak', 1.1, .6]] }),
      /** Satu panah cepat dari berdiri. */
      satuPanah: ({ D }) => ({ lama: 1.1, pose: [[0, 'siaga', 'lembut', { th: 1.4 }], [.34, 'tarik', 'lembut', { tl: [54, 124], tr: [-3, 124] }], [.52, 'tarik', 'lurus', { tl: [54, 124], tr: [-5, 124] }], [.55, 'tarik', 'cepat', { tl: [55, 124], tr: [-18, 126], sr: 1, lepas: 1 }], [.90, 'tarik', 'lurus', { tl: [55, 124], tr: [-18, 125], sr: 1, lepas: 1 }], [1.1, 'siaga', 'lembut', { th: 1.4 }]], efek: [{ j: 'himpun', t: .22, lama: .30, tangan: 1 }, { j: 'panah', t: .53, x0: .52, y0: 1.24, x1: D, y1: 1.16, lama: .05, sebar: 1 }], kena: [[.58, 'tembak', .8, .35]] }),
    }, elak: 'saltoMundur', tangkis: 'elak' },
  malam: { nama: 'Tenggelam', irama: 'lenyap, sapu', siaga: 'tenggelam',
    jurus: {
      /** Tenggelam ke bayangannya sendiri, bangkit di belakang lawan, satu sapuan lebar. */
      dariBayangan: ({ D }) => ({ lama: 2.2, pose: [[0, 'tenggelam'], [.40, 'tenggelam', 'lembut', { kp: -.5, mata: .3 }], [.78, 'tenggelam'], [.98, 'sapuAncang', 'lembut'], [1.12, 'sapuAncang'], [1.21, 'sapu', 'cepat'], [1.65, 'sapu'], [2.2, 'tenggelam', 'lembut']], y: [[0, 0], [.10, 0], [.40, -2.1, 'masuk'], [.70, -2.1], [.92, 0, 'naik']], x: [[0, 0], [.42, 0], [.44, D + .98, 'lurus'], [1.12, D + .98], [1.24, D + .80, 'cepat']], arah: [[0, 1], [.43, -1]], tebas: [[1.12, 1.24, 1.2]], efek: [{ j: 'kolam', t: 0, lama: .62, x: 0, belakang: 1 }, { j: 'kolam', t: .50, lama: 1.0, x: D + .98, belakang: 1 }, { j: 'rayapan', t: .36, lama: .34, x0: 0, x1: D + .98, belakang: 1 }], kena: [[1.19, 'tebas', 1.25, .7]] }),
      /** Sapuan panjang dari jauh: sabit kegelapan merambat di udara. */
      sabitGelap: ({ D }) => ({ lama: 1.4, pose: [[0, 'tenggelam'], [.30, 'sapuAncang', 'lembut'], [.42, 'sapuAncang'], [.51, 'sapu', 'cepat'], [.95, 'sapu'], [1.4, 'tenggelam', 'lembut']], x: [[0, 0], [.42, 0], [.53, .24, 'cepat']], tebas: [[.42, .54, 1]], efek: [{ j: 'sabitTerbang', t: .49, x0: .8, y0: 1.05, x1: D + .1, y1: 1.05, lama: .24, z: .85 }], kena: [[.68, 'tebas', .9, .45]] }),
    }, elak: 'lebur', tangkis: 'tangkis' },
  rimba: { nama: 'Tongkat akar', irama: 'memantul', siaga: 'siaga',
    jurus: {
      /** Tongkat berputar sambil maju, bertumpu untuk melompat, akar lebih dulu menjegal kaki lawan. */
      tumpuLompat: ({ D }) => ({ lama: 1.75, pose: [[0, 'siaga', 'lembut', { dua: 1 }], [.10, 'pusarTongkat', 'lembut'], [.46, 'pusarTongkat', 'lurus', { th: 1.5 - TAU * 1.5 }], [.54, 'tumpu', 'cepat', { th: -1.30 - TAU }], [.68, 'tumpu', 'lembut', { th: -.9 - TAU, cd: .4 }], [.78, 'tinggi', 'cepat', { th: 2.0 - TAU, dua: 1, kl: [-30, 40], kr: [18, 46] }], [.88, 'hantamTongkat', 'cepat', { th: -.22 - TAU }], [1.25, 'hantamTongkat', 'lurus', { th: -.22 - TAU }], [1.2501, 'hantamTongkat', 'langsung'], [1.75, 'siaga', 'lembut', { dua: 1 }]], x: [[0, 0], [.46, (D - 1.2) * .5, 'lurus'], [.54, (D - 1.2) * .6], [.88, D - 1.12, 'lurus']], y: [[0, 0], [.14, 0], [.24, .10, 'naik'], [.34, 0, 'jatuh'], [.50, 0], [.70, .85, 'naik'], [.88, 0, 'jatuh']], tebas: [[.10, .46, .6], [.78, .90, 1]], efek: [{ j: 'jerat', t: .52, x: D, habis: 1.5 }], kena: [[.64, 'jerat', .4, .05], [.87, 'hantam', 1.1, .6]] }),
      /** Ujung tongkat mengetuk lantai, akar bangkit di bawah lawan. */
      akarNaik: ({ D }) => ({ lama: 1.55, pose: [[0, 'siaga', 'lembut', { dua: 1 }], [.24, 'tinggi', 'lembut', { th: 1.75, tr: [30, 128], dua: 1 }], [.34, 'rapal', 'cepat', { th: 1.56, tr: [44, 74], hy: 70, dua: 1 }], [1.05, 'rapal', 'lurus', { th: 1.56, tr: [44, 76], hy: 72, dua: 1 }], [1.55, 'siaga', 'lembut', { dua: 1 }]], efek: [{ j: 'jerat', t: .34, x: D, habis: 1.6, z: 1.35 }], kena: [[.58, 'jerat', .9, .15]] }),
    }, elak: 'elak', tangkis: 'tangkis' },
  kawah: { nama: 'Seret letus', irama: 'berat, lalu meletus', siaga: 'seret',
    jurus: {
      /** Kapak diseret meninggalkan garis lahar, lalu diayun dari bawah: lantai meletus di kaki lawan. */
      seretLetus: ({ D }) => ({ lama: 2.0, pose: [[0, 'seret'], [.20, 'seret2', 'lurus'], [.40, 'seret', 'lurus'], [.60, 'seret2', 'lurus'], [.76, 'seret', 'lurus'], [.84, 'ayunBawah', 'cepat'], [.94, 'letusAtas', 'cepat'], [1.40, 'letusAtas', 'lurus'], [1.4001, 'letusAtas', 'langsung', { th: 1.567 }], [2.0, 'seret', 'lembut', { th: 3.72 }]], x: [[0, 0], [.76, D - 1.18, 'lurus'], [.94, D - 1.02, 'cepat']], tebas: [[.0, .76, .4], [.78, .95, 1.3]], efek: [{ j: 'seretan', t: .02, lama: .78, x0: -.78, x1: D - 1.7, lahar: 1 }, { j: 'retak', t: .88, x: D - .1, R: 1.1 }], kena: [[.92, 'hantam', 1.3, .7]] }),
      /** Jurus evolusi: kapak dihunjam, tanah terbelah lurus ke arah lawan dan magma menyembur sepanjang belahan. */
      belahBumi: ({ D }) => ({ lama: 2.4, pose: [[0, 'siaga', 'lembut', { dua: 1 }], [.42, 'tinggi', 'lembut', { dua: 1 }], [.60, 'tinggi', 'lurus', { dua: 1, hy: 86, mulut: 1 }], [.70, 'hantam', 'cepat', { dua: 1, th: -.24, hy: 56 }], [1.7, 'hantam', 'lurus', { dua: 1, th: -.24, hy: 57 }], [2.4, 'siaga', 'lembut', { dua: 1 }]], x: [[0, 0], [.60, -.04], [.70, .10, 'cepat']], tebas: [[.60, .72, 1.4]], efek: [{ j: 'belahMagma', t: .70, x0: 1.0, x1: D + 1.0, k: 1.1 }], kena: [[.90, 'hantam', 1.6, 1.0]] }),
      /** Bacokan jatuh yang membelah lantai. */
      belah: ({ D }) => ({ lama: 1.55, pose: [[0, 'siaga', 'lembut', { dua: 1 }], [.38, 'tinggi', 'lembut', { dua: 1 }], [.48, 'tinggi', 'lurus', { dua: 1, hy: 84 }], [.57, 'hantam', 'cepat', { dua: 1, th: -.5 }], [1.1, 'hantam', 'lurus', { dua: 1, th: -.5 }], [1.55, 'siaga', 'lembut', { dua: 1 }]], x: [[0, 0], [.42, .05], [.57, D - 1.15, 'cepat']], tebas: [[.47, .60, 1.2]], efek: [{ j: 'retak', t: .57, x: D - .15, R: 1.0 }], kena: [[.56, 'hantam', 1.2, .5]] }),
    }, elak: 'tangkis', tangkis: 'tangkis' },
  mira: { nama: 'Tarian katana cermin', irama: 'pancing, silang, pecah', siaga: 'siagaKembar',
    jurus: {
      /** Menyilang di dada, membelah keluar dengan dua bilah, berputar, lalu tebasan kedua bersama bayangan cerminnya. */
      tarianCermin: ({ D }) => ({ lama: 2.15, pose: [[0, 'siagaKembar'], [.24, 'silangKembar', 'lembut'], [.34, 'silangKembar'], [.42, 'bukaKembar', 'cepat'], [.56, 'bukaKembar'], [.82, 'silangKembar', 'lembut', { hy: 76 }], [.90, 'silangKembar', 'lembut', { hy: 76 }], [.98, 'bukaKembar', 'cepat', { hy: 54 }], [1.30, 'bukaKembar', 'lembut', { hy: 54 }], [1.66, 'duaKatana', 'lembut'], [2.15, 'duaKatana']], x: [[0, 0], [.34, .05], [.43, (D - 1.05) * .7, 'cepat'], [.82, (D - 1.05) * .8, 'lembut'], [.99, D - .95, 'cepat']], hadap: [[0, 24], [.56, 24], [.90, 384, 'lembut'], [1.30, 384], [1.66, 440, 'lembut'], [2.15, 440]], tebas: [[.33, .45, 1], [.60, .80, .5], [.90, 1.0, 1.25]], efek: [{ j: 'kembar', t: .80, lama: .55, geser: [[-.55, .55, -.42], [.35, .95, -.72]] }, { j: 'garis', t: .40, nyala: .44, x: D, y: 1.05, a: .55, L: 1.7 }, { j: 'garis', t: .95, nyala: 1.0, x: D, y: 1.1, a: -.5, L: 1.9 }, { j: 'garis', t: .97, nyala: 1.04, x: D, y: 1.0, a: .5, L: 1.9 }], kena: [[.42, 'tebas', .6, .2], [.98, 'tebas', 1.2, .7]] }),
      /** Dua tebasan pancingan bergantian, lalu terjangan menyilang bersama dua bayangan cerminnya. */
      anggarCermin: ({ D }) => ({ lama: 1.6, pose: [[0, 'siagaKembar'], [.17, 'tebasKiri', 'cepat', { tr: [6, 108] }], [.33, 'tebasKanan', 'cepat'], [.48, 'silangKembar', 'lembut'], [.60, 'bukaKembar', 'cepat'], [1.05, 'bukaKembar'], [1.6, 'siagaKembar', 'lembut']], x: [[0, 0], [.17, .28, 'cepat'], [.27, .24], [.33, .48, 'cepat'], [.48, .44], [.61, D - 1.10, 'cepat'], [1.05, D - 1.06], [1.5, D - 1.5, 'lembut']], tebas: [[.10, .19, .7], [.25, .34, .7], [.50, .64, 1.1]], efek: [{ j: 'kembar', t: .47, lama: .55, geser: [[-.55, .55, -.42], [.35, .95, -.72]] }, { j: 'garis', t: .58, nyala: .62, x: D, y: 1.0, a: .55, L: 1.6 }, { j: 'garis', t: .60, nyala: .66, x: D, y: 1.08, a: -.55, L: 1.6 }], kena: [[.17, 'tebas', .35, .08], [.32, 'tebas', .4, .10], [.61, 'tebas', 1.1, .5]] }),
      /** Menepis dengan bilah menyilang, lalu langsung membelah balik. */
      balas: ({ D }) => ({ lama: 1.0, pose: [[0, 'siagaKembar'], [.10, 'silangKembar', 'cepat', { hy: 76 }], [.20, 'silangKembar', 'lembut', { hy: 64, cd: .04 }], [.31, 'bukaKembar', 'cepat'], [.62, 'bukaKembar'], [1.0, 'siagaKembar', 'lembut']], x: [[0, 0], [.10, -.08, 'cepat'], [.31, D - 1.08, 'cepat'], [.95, D - 1.4, 'lembut']], tebas: [[.02, .12, .7], [.21, .34, 1]], efek: [{ j: 'garis', t: .29, nyala: .32, x: D, y: 1.05, a: .5, L: 1.5 }, { j: 'garis', t: .30, nyala: .34, x: D, y: 1.05, a: -.5, L: 1.5 }], kena: [[.31, 'tebas', .9, .4]] }),
    }, elak: 'elak', tangkis: 'elak' },
  upas: { nama: 'Rantai ular', irama: 'santai, menyambar, menebar', siaga: 'santaiUlar',
    jurus: {
      /** Rantai ular keluar dari gerbang, menggigit dari jauh, menarik lawan, dan racunnya bekerja belakangan. */
      gigitUlar: ({ D }) => ({ lama: 2.0, pose: [[0, 'santaiUlar'], [.20, 'santaiUlar', 'lembut', { tr: [10, 128], cd: -.16 }], [.36, 'lecut', 'cepat', { tl: [6, 158], cd: .16, hy: 76 }], [.72, 'lecut', 'lurus', { tl: [6, 158], cd: .16, hy: 76 }], [.88, 'tarikBelit', 'cepat'], [1.05, 'tarikBelit'], [1.45, 'santaiUlar', 'lembut'], [2.0, 'santaiUlar']], x: [[0, 0], [.36, .06, 'cepat'], [.88, -.08, 'cepat']], efek: [{ j: 'belit', t: .40, lama: .55 }, { j: 'racunKerja', t: .95, lama: .8, x: D }], lecut: [[.24, .38, 1.0, { belit: 1 }]], kena: [[.38, 'lilit', .5, .02], [.86, 'tarik', .5, .8], [1.10, 'racun', .9, .15]] }),
      /** Racun mutlak: kabut dan genangan yang melayukan apa pun di sekitar lawan. */
      racunMutlak: ({ D }) => ({ lama: 2.2, pose: [[0, 'santaiUlar'], [.30, 'racik', 'lembut'], [.50, 'lecut', 'cepat', { cd: .1, hy: 76 }], [1.4, 'lecut', 'lurus', { cd: .1, hy: 76 }], [2.2, 'santaiUlar', 'lembut']], efek: [{ j: 'racunMutlak', t: .52, x: D, lama: 1.3 }, { j: 'racunKerja', t: .80, lama: .9, x: D }], lecut: [[.38, .52, 1.3, { belit: 1 }]], kena: [[.52, 'tusuk', .4, .02], [.95, 'racun', 1.2, .15]] }),
      /** Obat mutlak: racikan emas-hijau yang menyembuhkan luka apa pun, untuk diri sendiri atau kawan di x. */
      obatMutlak: ({ D, xObat = 0 }) => ({ lama: 2.2, pose: [[0, 'santaiUlar'], [.35, 'racik', 'lembut'], [1.6, 'racik', 'lurus'], [2.2, 'santaiUlar', 'lembut']], efek: [{ j: 'obatMutlak', t: .40, x: xObat, lama: 1.4 }], kena: [] }),
    }, elak: 'lebur', tangkis: 'elak' },
  baja: { nama: 'Satu dua tiga empat', irama: 'empat ketukan', siaga: 'guard',
    jurus: {
      /** Merunduk masuk, jab, silang, kait, lalu uppercut yang mengangkat lawan. */
      empat: ({ D }) => ({ lama: 1.7, pose: [[0, 'guard'], [.14, 'merunduk', 'cepat'], [.24, 'guard', 'lembut'], [.29, 'jab', 'cepat'], [.36, 'guard', 'lurus'], [.42, 'silang', 'cepat', { tl: [18, 100] }], [.52, 'guard', 'lurus', { cd: .05, tl: [44, 112] }], [.58, 'kait', 'cepat'], [.70, 'merunduk', 'lembut', { hy: 50 }], [.80, 'uppercut', 'cepat'], [1.20, 'uppercut', 'lurus', { hy: 86 }], [1.7, 'guard', 'lembut']], x: [[0, 0], [.14, .20, 'cepat'], [.28, D - .92, 'lembut'], [.42, D - .82, 'cepat'], [.58, D - .74, 'cepat'], [.80, D - .62, 'cepat']], y: [[0, 0], [.72, 0], [.86, .16, 'naik'], [1.05, 0, 'jatuh']], tebas: [[.25, .30, .7], [.37, .43, .8], [.53, .59, .8], [.71, .82, 1.3]], efek: [{ j: 'tekan', t: .285, x: D - .20, y: 1.16, z: .5 }, { j: 'tekan', t: .415, x: D - .10, y: 1.14, z: .65 }, { j: 'tekan', t: .575, x: D - .08, y: 1.24, z: .6 }, { j: 'tekan', t: .79, x: D - .12, y: 1.45, z: 1.15, a: 1.2 }, { j: 'retak', t: .74, x: D - .85, R: .6 }], kena: [[.285, 'pukul', .45, .05], [.415, 'pukul', .6, .06], [.575, 'pukul', .6, .06], [.79, 'pukul', 1.35, .55]] }),
    }, elak: 'merunduk', tangkis: 'tangkis' },
  liuk: { nama: 'Lilit tarik', irama: 'gelombang', siaga: 'tari',
    jurus: {
      /** Melenting menghindar, cambuk memanjang melilit lawan, menariknya, lalu berputar dan melecut. */
      lilitTarik: ({ D }) => ({ lama: 1.95, pose: [[0, 'tari'], [.14, 'lenting', 'cepat', { cd: -.3 }], [.30, 'lenting', 'lurus', { cd: -.28 }], [.44, 'lecut', 'cepat'], [.58, 'lecut'], [.74, 'tarikBelit', 'cepat'], [.86, 'tarikBelit'], [.96, 'lenting', 'lembut', { cd: -.4, hy: 74, tr: [-10, 150], tl: [-50, 90] }], [1.06, 'lecut', 'cepat', { tr: [58, 88], hy: 64, cd: .4, th: -.3 }], [1.45, 'lecut', 'lurus', { tr: [58, 88], hy: 64, cd: .4, th: -.3 }], [1.95, 'tari', 'lembut']], x: [[0, 0], [.14, -.12, 'cepat'], [.44, .06, 'cepat'], [.74, -.10, 'cepat'], [1.06, .10, 'cepat']], arah: [[0, 1], [.89, -1], [.96, 1]], efek: [{ j: 'belit', t: .47, lama: .39 }, { j: 'garis', t: 1.07, nyala: 1.09, x: D - .02, y: 1.05, a: -.5, L: 1.1 }], lecut: [[.33, .47, .86, { belit: 1 }], [.99, 1.09, 1.34, { retak: 1 }]], kena: [[.47, 'lilit', .3, 0], [.66, 'tarik', .5, .95], [1.09, 'tebas', 1.05, .6]] }),
    }, elak: 'lentingElak', tangkis: 'lentingElak' },
  dalang: { nama: 'Isyarat', irama: 'isyarat, lalu akibat', siaga: 'isyarat',
    jurus: {
      /** Tiga gerak jari: benang menempel, lawan terangkat, lalu dihempaskan. Dalangnya tidak beranjak. */
      tigaIsyarat: ({ D }) => ({ lama: 2.15, pose: [[0, 'isyarat'], [.22, 'isyarat', 'lembut', { tr: [48, 116], th: .4 }], [.46, 'isyarat', 'lurus', { tr: [48, 116], th: .4 }], [.60, 'isyaratNaik', 'cepat'], [1.10, 'isyaratNaik', 'lurus', { tr: [48, 148] }], [1.20, 'isyaratTurun', 'cepat'], [1.70, 'isyaratTurun'], [2.15, 'isyarat', 'lembut']], efek: [{ j: 'tali', t: .20, lama: 1.10 }, { j: 'retak', t: 1.32, x: D + .1, R: .9 }], kena: [[.58, 'angkat', .3, .1], [1.32, 'banting', 1.25, .1]], reaksi: ['bonekaNaik', 'bantingTurun'] }),
    }, elak: 'elak', tangkis: 'elak' },
  gema: { nama: 'Ulang terbalik', irama: 'mengikuti lawan', siaga: 'usaiCermin',
    jurus: { /** Mengulang jurus petarung lain dengan pedang cerminnya: {jurus:"tiru", dari:"bara", asal:"rantai"}. */
      tiru: (K) => { const g = GAYA[K.dari || 'bara'].jurus[K.asal || 'rantai'](K); return { ...g, efek: (g.efek || []).filter((e) => e.j !== 'klik') }; } }, elak: 'elak', tangkis: 'tangkis' },
};
POSE2.usaiCermin = P({ hx: 0, hy: 83, cd: .02, kp: -.06, kl: [-16, 0], kr: [16, 0], tl: [-22, 78], tr: [30, 80], th: -1.0, alis: .5 });

// ---------- REAKSI ----------
export const REAKSI = {
  kena: (k, d) => ({ lama: .75, pose: [[0, 'siaga'], [.06, 'terhuyung', 'cepat'], [.34, 'terhuyung'], [.70, 'tahan', 'lembut']], x: [[0, 0], [.30, -d, 'cepat']] }),
  terpental: (k, d) => ({ lama: 1.5, pose: [[0, 'siaga'], [.05, 'terhuyung', 'cepat'], [.18, 'jatuhTelentang', 'lembut'], [.52, 'jatuhTelentang'], [.66, 'berlutut', 'cepat'], [1.5, 'berlutut']], x: [[0, 0], [.55, -d * 1.6 - .5, 'naik'], [.9, -d * 1.6 - .72, 'cepat']], y: [[0, 0], [.24, .42 * k, 'naik'], [.55, 0, 'jatuh']], r: [[0, 0], [.05, 0], [.52, .55, 'lembut'], [.66, 0, 'cepat']] }),
  tangkis: (k, d) => ({ lama: .55, pose: [[0, 'siaga'], [.04, 'tahan', 'cepat'], [.40, 'tahan'], [.55, 'siaga', 'lembut']], x: [[0, 0], [.28, -d * .45, 'cepat']] }),
  elak: (k, d) => ({ lama: .6, pose: [[0, 'siaga'], [.10, 'condongBelakang', 'cepat'], [.34, 'condongBelakang'], [.6, 'siaga', 'lembut']], x: [[0, 0], [.12, -.22, 'cepat']] }),
  // terkunci di tempat (dilempar akar, dililit cambuk)
  jerat: (k, d) => ({ lama: .7, pose: [[0, 'siaga'], [.08, 'beku', 'cepat'], [.70, 'beku', 'lurus', { hx: -12 }]], x: [[0, 0], [.2, -d, 'cepat']] }),
  tertarik: (k, d) => ({ lama: .7, pose: [[0, 'siaga'], [.06, 'beku', 'cepat', { cd: .3, kp: .2 }], [.36, 'terhuyung', 'lembut', { cd: .35, hx: 6 }], [.7, 'tahan', 'lembut']], x: [[0, 0], [.30, d, 'cepat']] }),
  bonekaNaik: () => ({ lama: 1.0, pose: [[0, 'siaga'], [.10, 'boneka', 'cepat'], [.55, 'boneka', 'lembut', { cd: -.1 }], [1.0, 'boneka', 'lembut', { cd: .12 }]], x: [[0, 0], [.4, .12, 'lembut']], y: [[0, 0], [.32, 1.05, 'naik'], [.62, .98, 'lembut'], [1.0, 1.06, 'lembut']], r: [[0, 0], [.3, -.14, 'lembut'], [.6, .12, 'lembut'], [1.0, -.08, 'lembut']] }),
  bantingTurun: (k, d) => ({ lama: 1.4, mundur: .12, pose: [[0, 'boneka'], [.12, 'jatuhTelentang', 'cepat', { hy: 40 }], [.40, 'jatuhTelentang', 'lurus', { hy: 34 }], [.62, 'berlutut', 'lembut'], [1.4, 'berlutut']], y: [[0, 0], [.12, 0, 'jatuh'], [.22, .16, 'naik'], [.34, 0, 'jatuh']], r: [[0, 0], [.12, .7, 'cepat'], [.40, .6], [.62, 0, 'lembut']] }),
  terangkat: (k, d) => ({ lama: 1.6, pose: [[0, 'siaga'], [.05, 'terhuyung', 'cepat', { kp: .4 }], [.20, 'jatuhTelentang', 'lembut'], [.66, 'jatuhTelentang'], [.80, 'berlutut', 'cepat'], [1.6, 'berlutut']], x: [[0, 0], [.72, -d - .35, 'lurus'], [1.0, -d - .5, 'cepat']], y: [[0, 0], [.32, .95 * Math.min(1.25, k), 'naik'], [.72, 0, 'jatuh']], r: [[0, 0], [.05, 0], [.66, 1.0, 'lembut'], [.80, 0, 'cepat']] }),
  luncurMundur: () => ({ lama: .7, pose: [[0, 'luncur'], [.08, 'luncur', 'cepat', { cd: -.1, hy: 60 }], [.45, 'luncur', 'lurus', { cd: -.06, hy: 62 }], [.7, 'luncur', 'lembut']], x: [[0, 0], [.42, -.80, 'cepat']] }),
  lebur: () => ({ lama: .75, efek: [{ j: 'asap', t: .02, x: 0, y: .75 }, { j: 'asap', t: .42, x: -.70, y: .75 }], pose: [[0, 'siaga'], [.75, 'siaga']], tampak: [[0, 1], [.05, 0, 'lurus'], [.42, 0], [.50, 1, 'lurus']], x: [[0, 0], [.06, 0], [.40, -.70, 'lurus']] }),
  merunduk: () => ({ lama: .5, pose: [[0, 'guard'], [.07, 'merunduk', 'cepat', { hy: 48 }], [.28, 'merunduk', 'lurus', { hy: 48 }], [.5, 'guard', 'lembut']] }),
  lentingElak: () => ({ lama: .7, pose: [[0, 'tari'], [.08, 'lenting', 'cepat'], [.36, 'lenting', 'lurus', { cd: -.92 }], [.7, 'tari', 'lembut']], x: [[0, 0], [.10, -.08, 'cepat']] }),
  balik: () => ({ lama: .3, pose: [[0, 'siaga'], [.3, 'siaga', 'lembut']] }),
  saltoMundur: () => ({ lama: .75, pose: [[0, 'ringan'], [.06, 'mendarat', 'cepat'], [.18, 'layang', 'cepat'], [.34, 'lipat', 'lembut'], [.52, 'layang', 'lembut'], [.62, 'mendarat', 'cepat'], [.75, 'ringan', 'lembut']], x: [[0, 0], [.08, 0], [.60, -.75, 'lurus']], y: [[0, 0], [.08, 0], [.34, .85, 'naik'], [.60, 0, 'jatuh']], r: [[0, 0], [.10, 0], [.54, TAU, 'lembut'], [.5401, 0]] }),
};

// ---------- PENYUSUN DUEL ----------
const BAWAAN = { jerat: 'jerat', lilit: 'jerat', tarik: 'tertarik', racun: 'kena' };
Object.assign(REAKSI, REAKSI_DAMPAK, REAKSI_LINCAH); for (const id in LINCAH) if (GAYA[id]) Object.assign(GAYA[id].jurus, LINCAH[id]); for (const id in KELEBAT) if (GAYA[id]) GAYA[id].jurus.kelebat = KELEBAT[id];
/** lakon = { kiri:{id, x, bentuk}, kanan:{...}, urut:[{t, siapa, jurus, balas, ...}], durasi }.
 *  Hasil: { kiri, kanan: jalur tiap tokoh, efek:[...dunia], kena:[...] }. Gerak yang sama selalu memberi hasil yang sama. */
export function susun(lakon) { const F = {}, efek = [], kenaL = []; for (const s of ['kiri', 'kanan']) { const q = lakon[s]; if (!q) continue; const G = GAYA[q.id]; if (!G) throw new Error('Belum punya gaya bertarung: ' + q.id); const ar = s === 'kiri' ? 1 : -1, p0 = pose(q.pose || G.siaga || 'siaga'); F[s] = { id: q.id, G, sisi: s, senjata: q.senjata || TOKOH[q.id]?.senjata, pose: [[0, p0]], x: [[0, q.x ?? -1.35 * ar]], y: [[0, q.y || 0]], r: [[0, 0]], arah: [[0, ar]], tampak: [[0, 1]], dl: [[0, q.dl || 0]], tebas: [], sapuan: [], hadap: [[0, q.id === 'kai' ? 34 : 24]], z: q.z || 1 }; }
  const antre = (lakon.urut || []).map((u) => ({ ...u })).sort((a, b) => a.t - b.t);
  const masuk = (f, g, t, x0, s) => { potong(f.pose, t, (J, q) => jalur(J, q)); for (const k of ['x', 'y', 'r', 'tampak', 'dl']) potong(f[k], t, nilai); { const d0 = nilai(f.dl, t); if (g.dl) { for (const [q, v, m] of g.dl) if (q > 1e-6) f.dl.push([t + q, v, m]); } else if (Math.abs(d0) > .01) f.dl.push([t + .22, 0, 'lembut']); } // gerakan ditempel di dunia nyata
    for (const [q, n, m, ub] of g.pose || []) { const p = { ...pose(n), ...(ub || {}) }; if (q < 1e-6) continue; f.pose.push([t + q, p, m]); } const y0 = nilai(f.y, t); for (const [q, v, m] of g.x || []) if (q > 1e-6) f.x.push([t + q, x0 + s * v, m]); for (const [q, v, m] of g.y || []) if (q > 1e-6) f.y.push([t + q, v, m]); if (!g.y && y0 > .01) f.y.push([t + .25, 0, 'jatuh']); for (const [q, v, m] of g.r || []) if (q > 1e-6) f.r.push([t + q, v, m]); if (!g.r) f.r.push([t + .12, 0, 'cepat']); for (const [q, v, m] of g.tampak || []) if (q > 1e-6) f.tampak.push([t + q, v, m]); if (!g.tampak) f.tampak.push([t + .01, 1]);
    while (f.arah.length > 1 && f.arah[f.arah.length - 1][0] >= t - 1e-6) f.arah.pop(); for (const [q, v] of g.arah || [[0, 1]]) f.arah.push([t + q, s * v]); f.tebas = f.tebas.filter((q) => q[0] < t).map((q) => (q[1] > t ? [q[0], t, q[2]] : q)); for (const [a, b, k] of g.tebas || []) f.tebas.push([t + a, t + b, k ?? 1]); f.daya = (f.daya || []).filter((q) => q[0] < t).map((q) => (q[1] > t ? [q[0], t] : q)); if (g.kena?.length) { for (const [q, z] of g.tebas || []) f.daya.push([t + q, t + z]); for (const [q] of g.kena) f.daya.push([t + Math.max(0, q - .24), t + q + .08]); } f.sapuan = f.sapuan.filter((q) => q[0] < t); for (const [a, b, n, k] of g.sapuan || []) f.sapuan.push([t + a, t + b, n, k ?? 1]); { const h0 = nilai(f.hadap, t), d0 = f.id === 'kai' ? 34 : 24; potong(f.hadap, t, nilai); if (h0 > 180 || h0 < -180) f.hadap.push([t + .0005, ((h0 + 180) % 360 + 360) % 360 - 180, 'lurus']); if (g.hadap) for (const [q, v, m] of g.hadap) { if (q > 1e-6) f.hadap.push([t + q, v, m]); } else f.hadap.push([t + .12, d0, 'cepat']); } f.lecut = (f.lecut || []).filter((q) => q[0] < t); for (const [a, b, z, o] of g.lecut || []) f.lecut.push([t + a, t + b, t + z, o || {}]); };
  const catat = (g, u, x0, s) => { for (const e of g.efek || []) { const ks = SIHIR[e.j]; if (ks) (F[u.siapa].sihir ??= []).push([u.t + e.t, ks, e.lama ?? .35]); const o = { ...e, t: u.t + e.t, dari: u.siapa, s }; for (const k of ['x', 'x0', 'x1']) if (e[k] !== undefined) o[k] = x0 + s * e[k]; if (e.nyala !== undefined) o.nyala = u.t + e.nyala; if (e.a !== undefined && s < 0) o.a = PI - e.a; o.unsur = u.unsur; if (e.j === 'kelebat') o.lv = 1; if (e.j === 'alur') { o.nb = lakon[u.siapa].bentuk || 0; o.lv = Math.max(1, o.nb); } efek.push(o); } };
  while (antre.length) { const u = antre.shift(), f = F[u.siapa], lw = F[u.siapa === 'kiri' ? 'kanan' : 'kiri']; if (!f) throw new Error('siapa harus kiri atau kanan'); const x0 = nilai(f.x, u.t), xl = lw ? nilai(lw.x, u.t) : x0 + tangga(f.arah, u.t) * 2.6, s = u.arah ?? (Math.sign(xl - x0) || 1);
    if (u.bangkit) { const un = UNSUR[f.id], nb = lakon[f.sisi].bentuk || 0, lv = Math.max(1, nb - 1), j = { cermin: 'pantul', lentur: 'luput', meniru: 'pantul' }[un]; efek.push(j ? { j, t: u.t, lv: Math.max(1, nb), dari: f.sisi, diri: 1 } : { j: 'dampak', t: u.t, x: x0, unsur: un, lv, mini: nb < 2 ? 1 : undefined, lama3: .9, dari: f.sisi, diri: 1 }); continue; }
    if (u.reaksi) { if (!REAKSI[u.reaksi]) throw new Error('Reaksi tidak dikenal: ' + u.reaksi); const g = REAKSI[u.reaksi](u.kuat ?? 1, u.dorong ?? .3); if (g.pose[0][1] === 'siaga') g.pose = g.pose.map((q) => (q[1] === 'siaga' ? [q[0], f.G.siaga || 'siaga', ...q.slice(2)] : q)); masuk(f, g, u.t, x0, s); catat(g, u, x0, s); continue; } const J = f.G.jurus[u.jurus]; if (!J) throw new Error(`Jurus tidak dikenal: ${u.jurus}. Pilihan ${f.id}: ${Object.keys(f.G.jurus).join(', ')}`); const g = J({ D: Math.abs(xl - x0), z: f.z, lv: lakon[f.sisi].bentuk || 0, lawan: lw?.id, ...u }); if (u.diam) delete g.x; masuk(f, g, u.t, x0, s); catat(g, u, x0, s);
    const DP = lakon.dampak && lw && UNSUR[f.id] && u.dampak !== false; let pas = null;
    if (DP && g.kena?.length) { const q = u.t + g.kena[g.kena.length - 1][0], lv = Math.max(1, lakon[f.sisi].bentuk || 1), lv2 = Math.max(1, lakon[lw.sisi].bentuk || 1), un = f.id === 'gema' ? UNSUR[lw.id] : UNSUR[f.id];
      if (lw.id === 'mira' && f.id !== 'mira') { pas = 'pantul'; efek.push({ j: 'pantul', t: q, lv: lv2, dari: lw.sisi }, { j: 'dampak', t: q + .22, x: nilai(f.x, q), unsur: un === 'lentur' || un === 'meniru' ? 'kuat' : un, lv: lv2, dari: lw.sisi }); antre.push({ t: q + .22, siapa: f.sisi, reaksi: 'd_' + (REAKSI['d_' + un] ? un : 'kuat'), kuat: 1, dorong: .3 }); }
      else if (lw.id === 'liuk') { pas = 'lentingElak'; efek.push({ j: 'luput', t: q, lv: lv2, dari: lw.sisi }); antre.push({ t: q + .12, siapa: f.sisi, reaksi: 'bingung', kuat: 1, dorong: .3 }); }
      else if (REAKSI['d_' + un]) { pas = 'd_' + un; efek.push({ j: 'dampak', t: q, x: nilai(lw.x, q), unsur: un, lv, mini: lakon[f.sisi].bentuk ? undefined : 1, lama3: lakon.bekas === false ? undefined : [.95, 1.15, 1.35, 1.7][lakon[f.sisi].bentuk || 0], dari: f.sisi }); }
      if (lakon.bekas !== false) { const nb = lakon[f.sisi].bentuk || 0, la = Math.min(.42 + .06 * nb, q - .02), balik = pas === 'pantul', tq = balik ? q + .22 : q; // sumber tenaga ditarik dulu, luka tanahnya tinggal sampai adegan habis
        efek.push({ j: 'asal', t: q - la, lama: la, unsur: un, nb, lv: Math.max(1, nb), dari: f.sisi, xl: nilai(lw.x, q), tiru: f.id === 'gema' ? 1 : undefined }, { j: 'bekas', t: tq, x: balik ? nilai(f.x, q) : nilai(lw.x, q), unsur: un, nb, lv: Math.max(1, nb), s: balik ? -s : s, dari: f.sisi }); if (nb > 1) efek.push({ j: 'gelombang', t: tq, x: balik ? nilai(f.x, q) : nilai(lw.x, q), unsur: un, nb, lv: nb, dari: f.sisi });
        const roh = nb === 3 && !balik && lakon.arwah !== false && u.arwah !== false && ROH_PETARUNG[f.id]; if (roh) { const th = q + (u.arwahTunda ?? .34), kn = Math.min(.95, th - .05), xk = nilai(lw.x, q) + s * .15; // roh lepas dari badan dan menghantam dari sisi seberang sesaat sesudah pemiliknya
          efek.push({ j: 'arwah', roh, t: th - kn, kena: kn, lama: kn + 1.05, xl: xk, yl: 0, unsur: un, nb, lv: 3, dari: f.sisi }, { j: 'gelombang', t: th, x: xk, unsur: un, nb: 2, lv: 2, dari: f.sisi }); kenaL.push({ t: th, jenis: 'arwah', kuat: .9, dari: f.sisi, balas: pas || 'arwah', x: null }); }
        if (pas !== 'lentingElak') efek.push({ j: 'sisa', t: tq + .1, lama: 1.6 + .3 * nb, unsur: un, nb, dari: balik ? lw.sisi : f.sisi }); }
      antre.sort((a, c) => a.t - c.t); }
    for (const [i, k] of (g.kena || []).entries()) { const [q, jenis, kuat = 1, d0 = .3] = k, dorong = d0 * (u.jauh ?? 1), b = pas && i === g.kena.length - 1 ? pas : Array.isArray(u.balas) ? u.balas[i] ?? null : g.reaksi?.[i] ?? BAWAAN[jenis] ?? (i === g.kena.length - 1 ? u.balas ?? 'kena' : 'tangkis'), t = u.t + q; kenaL.push({ t, jenis, kuat, dari: u.siapa, balas: b, x: null }); if (b && lw) { const mj = REAKSI[b]?.(kuat, dorong).mundur || 0; antre.push({ t: t - mj, siapa: lw.sisi, reaksi: b, kuat, dorong, arah: undefined }); antre.sort((a, c) => a.t - c.t); } } }
  for (const k of kenaL) { const lw = F[k.dari === 'kiri' ? 'kanan' : 'kiri']; if (lw) { k.x = nilai(lw.x, k.t); k.y = nilai(lw.y, k.t); } }
  if (lakon.dampak && lakon.bekas !== false) { const nb = Math.max(lakon.kiri?.bentuk || 0, lakon.kanan?.bentuk || 0), T = kenaL.filter((k) => k.balas && !/elak|salto/i.test(k.balas) && (k.y || 0) < .5).slice(0, 8).map((k) => [k.x, nilai(F[k.dari === 'kiri' ? 'kanan' : 'kiri'].dl, k.t), k.t, (.26 + .22 * k.kuat) * (1 + .22 * nb)]); if (T.length) efek.push({ j: 'tapak', t: T[0][2], titik: T, lv: 1, x: 0, dari: 'kiri' }); } return { ...F, efek, kena: kenaL }; }
/** Tenaga serangan 0..1: tebasan, lemparan, panah, benang, cambuk. Dipakai untuk nyala unsur, supaya kekuatan hanya keluar saat menyerang. */
export const tenaga = (f, t) => (f.daya || f.tebas || []).reduce((v, [q, w]) => { const h = (a, b) => { const x = jepit((t - a) / (b - a)); return x * x * (3 - 2 * x); }; return Math.max(v, h(q - .15, q) * (1 - h(w, w + .35))); }, 0);
/** Benang dalang: 0 saat diam, terulur dari ujung jari sedikit sebelum dipakai, lalu surut perlahan. */
export const uluran = (f, t) => (f.daya || []).reduce((v, [q, w]) => { const h = (a, b) => { const x = jepit((t - a) / (b - a)); return x * x * (3 - 2 * x); }; return Math.max(v, h(q - .38, q + .10) * (1 - h(w + .30, w + .95))); }, 0);
/** Keadaan satu tokoh pada waktu t: pose rangka + tempat di dunia. */
export function keadaan(f, t) { const st = luwes(f.pose, t, { dua: f.senjata === 'busur', id: f.id, fase: f.fase ?? (f.sisi === 'kanan' ? 2.1 : 0) }); if (f.sihir?.length) sentakSihir(st, f.sihir, t); let i = 0; while (i < f.pose.length - 1 && f.pose[i + 1][0] <= t) i++; const a = f.pose[i][1], b = f.pose[Math.min(f.pose.length - 1, i + 1)][1]; st.sarung = a.sarung && (b.sarung || t - f.pose[i][0] < .02) ? 1 : 0; st.lepas = a.lepas; st.r = nilai(f.r, t); const k2 = DUA_TANGAN[f.senjata]; if (k2 !== undefined && st.dua > .01) st.tl = [campur(st.tl[0], st.tr[0] + Math.cos(st.th) * k2, st.dua), campur(st.tl[1], st.tr[1] + Math.sin(st.th) * k2, st.dua)]; if (st.thl === undefined || Number.isNaN(st.thl)) { const u = a.thl, v = b.thl, d = (p, q) => p ?? q.th + .5; if (u !== undefined || v !== undefined) { const t0 = f.pose[i][0], t1 = f.pose[Math.min(f.pose.length - 1, i + 1)][0], k = t1 > t0 ? jepit((t - t0) / (t1 - t0)) : 1; st.thl = campur(d(u, a), d(v, b), k * k * (3 - 2 * k)); } else st.thl = undefined; } return st; }
export const tempat = (f, t) => ({ x: nilai(f.x, t), y: nilai(f.y, t), arah: tangga(f.arah, t), tampak: nilai(f.tampak, t), z: f.dl ? nilai(f.dl, t) : 0 });
/** Pangkal dan ujung bilah di dunia (meter). tangan 0 = kanan, 1 = kiri. */
export function bilah(p, f, t, tangan = 0, senjata = p.d.senjata) { const st = keadaan(f, t), q = tempat(f, t), R = p.rangka(st), z = p.z * (f.s || 1) / 100, [r0, r1, dt = 0] = BILAH[senjata], T = tangan ? R.tl : R.tr, S = tangan ? R.sl : R.sr, a = senjata === 'tinju' ? Math.atan2(T[1] - S[1], T[0] - S[0]) : (tangan ? R.thl : R.th) + dt, du = (r) => [q.x + q.arah * z * (T[0] + Math.cos(a) * r), q.y + z * (T[1] + Math.sin(a) * r)]; return [du(r0), du(r1)]; }
/** Irama hantaman. Laga ber-bidik: pukulan ringan mengalir, hantaman berat melambat sekejap alih-alih membeku, supaya tidak patah-patah. */
export function iramaKena(lakon, L, bidik) { const K = lakon.hentiOtomatis === false ? [] : L.kena.filter((k) => k.balas && !/elak|salto/i.test(k.balas)), h = lakon.henti || [], l = lakon.lambat || []; if (!bidik) return [h.concat(K.map((k) => [k.t, .045 + .05 * k.kuat])), l]; return [h, l.concat(K.filter((k) => k.kuat >= .5).map((k) => (k.kuat >= 1 ? [k.t, k.t + .045 * k.kuat, .28] : [k.t, k.t + .028, .5])))]; }
/** Jeda hantam dan gerak lambat: kembalikan fungsi waktu nyata -> waktu aksi, dan kebalikannya. henti = [[t aksi, lama]], lambat = [[t0, t1, laju]]. */
export function kurvaWaktu(henti = [], lambat = []) { const T = [[0, 0]], ak = [...henti.map(([t, l]) => ({ t, l })), ...lambat.map(([a, b, k]) => ({ t: a, b, k }))].sort((p, q) => p.t - q.t); let r = 0, a = 0; for (const q of ak) { if (!q.l && q.b <= a) continue; if (q.t > a) { r += q.t - a; a = q.t; T.push([r, a]); } if (q.l) { r += q.l; T.push([r, a]); } else { r += (q.b - a) / q.k; a = q.b; T.push([r, a]); } } T.push([r + 999, a + 999]); const cari = (x, i, j) => { let k = 1; while (k < T.length - 1 && T[k][i] < x) k++; const p = T[k - 1], q = T[k]; return q[i] - p[i] < 1e-9 ? q[j] : p[j] + (x - p[i]) / (q[i] - p[i]) * (q[j] - p[j]); }; return { aksi: (x) => (x < 0 ? x : cari(x, 0, 1)), nyata: (x) => (x < 0 ? x : cari(x, 1, 0)) }; }
