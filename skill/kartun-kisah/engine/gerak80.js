// Perpustakaan gerak: 80 pose aksi (R lari, J lompat, C tarung, W pedang, V panjat, H merunduk, M sihir, F jatuh) dan rangkaian yang mengalir.
// Semua angka cm, menghadap +x. kl/kr telapak kaki, tl/tr tangan, zl/zr jarak tangan ke samping, zkl/zkr tambahan jarak kaki ke samping, bkl/bkr lutut membuka (radian),
// pd puntir dada, mr miring ke samping, lk lengkung punggung, ay tinggi melayang, ax geser maju, r putar seluruh tubuh, jl/jr pose jari, hadap arah kamera yang paling terbaca.
import { POSE, pose as P } from './petarung.js';
const A = (o) => P({ alis: .8, ...o }), kpl = { jl: 'kepal', jr: 'kepal' }, kotak = (x, w, h, d = 70) => [{ jenis: 'kotak', x, w, h, d }], palang = (h) => [{ jenis: 'palang', x: 4, h, d: 130 }];
export const GERAK80 = {
  // ---- LARI
  'R-01': A({ hx: 0, hy: 74, cd: .42, kr: [34, 28], kl: [-60, 30], tl: [36, 104], tr: [-36, 98], ay: 4, hadap: 24, pd: -.1, ...kpl }),
  'R-02': A({ hx: 0, hy: 70, cd: .34, kr: [46, 0], kl: [-62, 14], tl: [32, 112], tr: [-38, 92], hadap: 28, ...kpl }),
  'R-03': A({ hx: 0, hy: 76, cd: .30, kr: [26, 24], kl: [-54, 44], tl: [32, 116], tr: [-34, 90], hadap: 20, ...kpl }),
  'R-04': A({ hx: 0, hy: 78, cd: .32, kl: [32, 30], kr: [-56, 12], tr: [34, 116], tl: [-36, 94], hadap: 32, ...kpl }),
  'R-05': A({ hx: 0, hy: 80, cd: .24, kr: [28, 36], kl: [-46, 0], tl: [30, 118], tr: [-32, 92], hadap: 38, ...kpl }),
  'R-06': A({ hx: 0, hy: 72, cd: .16, kr: [54, 16], kl: [-62, 26], tl: [40, 108], tr: [-42, 104], ay: 8, hadap: 24, ...kpl }),
  'R-07': A({ hx: 0, hy: 80, cd: .28, kl: [28, 38], kr: [-42, 0], tr: [32, 120], tl: [-34, 90], hadap: 18, ...kpl }),
  'R-08': A({ hx: 0, hy: 82, cd: .20, kr: [24, 42], kl: [-34, 0], tl: [32, 122], tr: [-30, 88], hadap: 40, ...kpl }),
  'R-09': A({ hx: 0, hy: 82, cd: .22, kr: [22, 42], kl: [-36, 6], tl: [28, 116], tr: [-26, 88], hadap: 72, ...kpl }),
  'R-10': A({ hx: 4, hy: 72, cd: .52, kr: [40, 0], kl: [-58, 22], tl: [38, 92], tr: [-42, 104], hadap: 26, ...kpl }),
  // ---- LOMPAT
  'J-01': A({ hx: 0, hy: 60, cd: .52, kr: [28, 20], kl: [-62, 0], tl: [32, 100], tr: [-40, 108], hadap: 36, ...kpl }),
  'J-02': A({ hx: 0, hy: 78, cd: .06, ay: 34, kr: [-4, 40], kl: [4, 26], bkl: .6, bkr: .7, tl: [10, 158], tr: [8, 154], zl: 27, zr: 28, hadap: 82, ...kpl, mulut: .5 }),
  'J-03': A({ hx: 0, hy: 78, cd: .16, ay: 34, kr: [-22, 44], kl: [-6, 26], bkr: .3, tl: [16, 150], tr: [46, 160], hadap: 34, jl: 'jangkau', jr: 'raih', mulut: .4 }),
  'J-04': A({ hx: 0, hy: 72, cd: .72, r: -.25, ay: 32, kp: .45, kr: [-52, 12], kl: [-60, 34], tl: [-22, 88], tr: [70, 138], hadap: 34, jl: 'ulur', jr: 'jangkau' }),
  'J-05': A({ hx: 0, hy: 78, cd: -.12, ay: 12, kr: [40, 30], kl: [-50, 18], tl: [-40, 112], tr: [38, 128], pd: .2, hadap: 34, jl: 'ulur', jr: 'raih' }),
  'J-06': A({ hx: 0, hy: 82, cd: .22, ay: 20, kr: [18, 36], kl: [-52, 14], tl: [2, 160], tr: [34, 172], kp: .3, hadap: 40, jl: 'raih', jr: 'jangkau' }),
  'J-07': A({ hx: 0, hy: 82, cd: .12, ay: 26, kr: [40, 30], kl: [-20, 46], tl: [36, 122], tr: [-38, 100], hadap: 28, ...kpl }),
  'J-08': A({ hx: 0, hy: 74, cd: .20, ay: 22, kr: [58, 28], kl: [-52, 40], tl: [34, 140], tr: [40, 126], hadap: 26, jl: 'buka', jr: 'raih' }),
  'J-09': A({ hx: 0, hy: 82, cd: -.20, ay: 24, kr: [64, 56], kl: [18, 36], tl: [34, 134], tr: [-20, 132], hadap: 28, ...kpl, mulut: .6 }),
  'J-10': A({ hx: 0, hy: 84, cd: -.30, ay: 18, kp: .25, lk: 6, kr: [2, 32], kl: [-44, 24], tl: [18, 168], tr: [-4, 174], hadap: 30, jl: 'raih', jr: 'jangkau' }),
  // ---- TARUNG
  'C-01': A({ hx: 0, hy: 66, cd: .06, kl: [-6, 0], kr: [8, 0], zkl: 26, zkr: 28, bkl: .8, bkr: .8, tl: [18, 98], tr: [16, 100], zl: 34, zr: 38, hadap: 76, ...kpl, alis: 1 }),
  'C-02': A({ hx: 0, hy: 68, cd: .16, kl: [-22, 0], kr: [20, 0], zkl: 12, zkr: 14, bkl: .5, bkr: .5, tl: [30, 116], tr: [24, 104], zl: 12, zr: 10, hadap: 58, ...kpl, alis: 1 }),
  'C-03': A({ hx: 0, hy: 66, cd: .04, kl: [-10, 0], kr: [10, 0], zkl: 24, zkr: 26, bkl: .7, bkr: .8, tl: [28, 112], tr: [22, 122], zl: 14, zr: 20, hadap: 74, ...kpl, alis: 1 }),
  'C-04': A({ hx: 0, hy: 58, cd: .14, kl: [-52, 0], kr: [40, 0], bkr: .2, tl: [-22, 104], tr: [46, 112], pd: .2, hadap: 44, ...kpl, alis: 1 }),
  'C-05': A({ hx: -4, hy: 76, cd: -.46, kp: .2, kl: [-12, 0], kr: [66, 46], tl: [14, 118], tr: [30, 112], zl: 14, hadap: 36, ...kpl, alis: 1, mulut: .7 }),
  'C-06': A({ hx: 0, hy: 62, cd: .10, kl: [-46, 0], kr: [38, 0], bkl: .3, tl: [18, 108], tr: [58, 116], pd: .25, hadap: 40, jl: 'kepal', jr: 'buka', alis: 1 }),
  'C-07': A({ hx: -4, hy: 82, cd: -.36, kp: .15, kl: [-8, 0], kr: [58, 126], tl: [26, 122], tr: [-22, 106], hadap: 32, ...kpl, alis: 1, mulut: .9 }),
  'C-08': A({ hx: -4, hy: 38, cd: .28, kl: [-34, 0], kr: [22, 0], tkl: .3, tl: [18, 84], tr: [52, 92], pd: .2, hadap: 48, ...kpl, alis: 1 }),
  'C-09': A({ hx: -6, hy: 82, cd: -.32, kp: .15, kl: [-6, 0], kr: [70, 80], tl: [28, 124], tr: [2, 108], hadap: 34, ...kpl, alis: 1, mulut: .8 }),
  'C-10': A({ hx: 0, hy: 83, cd: .02, kl: [0, 0], kr: [14, 24], zkr: -10, tl: [22, 116], zl: 8, tr: [8, 126], zr: 52, pd: -.2, hadap: 80, jl: 'kepal', jr: 'kepal', alis: 1, mulut: .4 }),
  // ---- PEDANG
  'W-01': A({ hx: 0, hy: 60, cd: .10, kl: [-40, 0], kr: [34, 0], zkl: 8, bkl: .5, bkr: .3, tr: [30, 86], th: .95, dua: 1, hadap: 46, alis: 1 }),
  'W-02': A({ hx: 0, hy: 62, cd: .22, kl: [-4, 0], kr: [6, 0], zkl: 24, zkr: 26, bkl: .8, bkr: .8, tr: [38, 98], th: -1.40, dua: 1, hadap: 78, kp: -.2, miring3: .05 }),
  'W-03': A({ hx: 0, hy: 84, cd: -.02, kl: [-12, 0], kr: [12, 0], tr: [34, 122], th: .03, dua: 1, hadap: 22, miring3: .1, alis: 1 }),
  'W-04': A({ hx: 0, hy: 60, cd: .06, kl: [-46, 0], kr: [38, 0], tr: [2, 128], th: .02, tl: [40, 118], jl: 'ulur', hadap: 36, miring3: .12, alis: 1 }),
  'W-05': A({ hx: 0, hy: 56, cd: -.04, kl: [-50, 0], kr: [34, 0], tr: [26, 146], th: 1.62, tl: [-34, 108], jl: 'ulur', hadap: 34, alis: 1, mulut: .4 }),
  'W-06': A({ hx: 2, hy: 62, cd: .28, kl: [-44, 0], kr: [38, 0], tr: [-18, 84], th: -2.65, tl: [38, 104], jl: 'raih', hadap: 38, alis: 1 }),
  'W-07': A({ hx: 4, hy: 60, cd: .22, kl: [-54, 0], kr: [40, 0], tr: [58, 104], th: -.06, tl: [-30, 100], jl: 'ulur', hadap: 24, miring3: .1, alis: 1, mulut: .7, pd: .2 }),
  'W-08': A({ hx: 0, hy: 68, cd: -.10, kl: [-38, 0], kr: [30, 0], tr: [6, 160], th: 2.15, dua: 1, hadap: 34, alis: 1, mulut: .5 }),
  'W-09': A({ hx: 0, hy: 66, cd: .10, kl: [-36, 0], kr: [30, 0], bkr: .3, tr: [22, 108], th: 2.05, dua: 1, hadap: 52, alis: 1 }),
  'W-10': A({ hx: 0, hy: 58, cd: .12, kl: [-34, 0], kr: [30, 0], zkl: 10, zkr: 10, bkl: .5, bkr: .5, tr: [34, 82], th: .30, dua: 1, hadap: 54, alis: 1 }),
  // ---- PANJAT & LOMPATI
  'V-01': A({ hx: -4, hy: 82, cd: -.06, kl: [-4, 0], kr: [31, 72], tkr: -.9, tl: [33, 150], tr: [33, 96], hadap: 8, jl: 'buka', jr: 'buka', bekal: [{ jenis: 'dinding', x: 48, w: 14, h: 190, d: 60 }] }),
  'V-02': A({ hx: 0, hy: 84, cd: .04, kl: [0, 0], kr: [22, 44], tl: [28, 116], tr: [28, 154], zl: 2, zr: 2, hadap: 12, jl: 'genggam', jr: 'genggam', bekal: [{ jenis: 'tiang', x: 32, w: 4.4, h: 215 }] }),
  'V-03': A({ hx: -6, hy: 64, cd: -.44, ay: 14, kp: .2, kl: [30, 34], kr: [31, 62], tkr: -.8, tkl: -.8, tl: [24, 116], tr: [24, 132], zl: 2, zr: 2, hadap: 14, jl: 'genggam', jr: 'genggam', bekal: [{ jenis: 'tiang', x: 25, w: 4.4, h: 215 }, { jenis: 'dinding', x: 48, w: 14, h: 96, d: 60 }] }),
  'V-04': A({ hx: 0, hy: 78, cd: .50, kl: [-24, 0], kr: [28, 40], tl: [-14, 82], tr: [34, 84], hadap: 26, jr: 'siap', bekal: kotak(36, 50, 40) }),
  'V-05': A({ hx: -4, hy: 36, cd: .42, ay: 45, kl: [-8, 0], kr: [12, 0], tl: [30, 58], tr: [26, 82], hadap: 30, bekal: kotak(2, 56, 45) }),
  'V-06': A({ hx: 0, hy: 60, cd: -.40, ay: 26, kl: [40, 44], kr: [56, 36], tl: [-24, 62], tr: [-14, 24], zr: 24, jr: 'tumpu', jl: 'ulur', hadap: 26, bekal: kotak(-6, 44, 48, 60) }),
  'V-07': A({ hx: -10, hy: 82, cd: 1.0, kp: .30, kl: [-22, 0], kr: [-8, 0], tl: [32, 96], tr: [24, 96], zl: 18, zr: 16, jl: 'tumpu', jr: 'tumpu', hadap: 26, bekal: [{ jenis: 'dinding', x: 30, w: 30, h: 90, d: 64 }] }),
  'V-08': A({ hx: 0, hy: 48, cd: .36, ay: 40, kl: [-22, 6], kr: [16, 14], tl: [-10, 74], tr: [26, 78], jl: 'ulur', jr: 'siap', hadap: 34, bekal: kotak(0, 56, 34) }),
  'V-09': A({ hx: 0, hy: 84, cd: -.04, kl: [-2, 2], kr: [22, 42], tl: [10, 170], tr: [10, 170], zl: 20, zr: 20, jl: 'genggam', jr: 'genggam', hadap: 58, bekal: palang(176) }),
  'V-10': A({ hx: 0, hy: 80, cd: .02, ay: 32, kl: [-14, 18], kr: [-8, 26], bkl: .8, bkr: .8, tl: [6, 166], tr: [6, 166], zl: 34, zr: 34, jl: 'genggam', jr: 'genggam', hadap: 78, bekal: palang(202) }),
  // ---- MERUNDUK
  'H-01': A({ hx: -6, hy: 34, cd: .62, kp: .2, kl: [-34, 0], kr: [14, 0], bkr: .4, tl: [10, 40], tr: [40, 7], zr: 22, jr: 'tumpu', jl: 'siap', hadap: 38 }),
  'H-02': A({ hx: -6, hy: 30, cd: .56, kp: .1, kl: [-20, 0], kr: [14, 0], tl: [30, 48], tr: [34, 38], zl: 8, zr: 10, hadap: 30 }),
  'H-03': A({ hx: -8, hy: 38, cd: .74, kp: .2, kl: [-22, 0], kr: [6, 0], zkl: 14, zkr: 18, bkl: .7, bkr: .9, tl: [36, 7], tr: [22, 46], zl: 20, zr: 28, jl: 'tumpu', jr: 'siap', hadap: 76 }),
  'H-04': A({ hx: -10, hy: 58, cd: 1.12, kp: .3, kl: [-26, 0], kr: [4, 0], zkl: 14, zkr: 14, bkl: .4, bkr: .5, tl: [36, 40], tr: [40, 88], zl: 10, zr: 40, jl: 'siap', jr: 'ulur', hadap: 64 }),
  'H-05': A({ hx: -14, hy: 70, cd: 1.36, kp: .5, kl: [-18, 0], kr: [-10, 0], zkl: 14, zkr: 14, tl: [32, 7], tr: [32, 7], zl: 16, zr: 16, jl: 'tumpu', jr: 'tumpu', hadap: 74 }),
  'H-06': A({ hx: -14, hy: 56, cd: 1.16, kp: .5, kl: [-24, 0], kr: [-6, 0], zkl: 14, zkr: 14, bkl: .5, bkr: .5, tl: [34, 7], tr: [34, 7], zl: 18, zr: 18, jl: 'tumpu', jr: 'tumpu', hadap: 80 }),
  'H-07': A({ hx: -12, hy: 50, cd: 1.0, kp: .4, kl: [-44, 0], kr: [4, 0], bkr: .5, tkl: .3, tl: [34, 7], tr: [30, 22], zl: 16, zr: 22, jl: 'tumpu', jr: 'siap', hadap: 60 }),
  'H-08': A({ hx: -4, hy: 40, cd: .16, kl: [-30, 0], kr: [22, 0], bkr: .6, tkl: .4, tl: [-12, 58], tr: [26, 56], zl: 24, zr: 24, jl: 'siap', jr: 'lemas', hadap: 66 }),
  'H-09': A({ hx: -8, hy: 38, cd: .82, kp: .3, kl: [-30, 0], kr: [4, 0], zkl: 10, zkr: 18, bkl: .6, bkr: .9, tl: [30, 7], tr: [20, 44], zl: 38, zr: 30, jl: 'tumpu', jr: 'siap', hadap: 54 }),
  'H-10': A({ hx: -8, hy: 28, cd: .74, kp: .2, kl: [-28, 0], kr: [12, 0], bkr: .3, tl: [28, 24], tr: [44, 7], zr: 16, jr: 'tumpu', jl: 'siap', hadap: 28 }),
  // ---- SIHIR
  'M-01': A({ hx: 0, hy: 62, cd: .10, kl: [-44, 0], kr: [36, 0], tl: [-14, 96], tr: [54, 130], pd: .2, jl: 'kepal', jr: 'raih', hadap: 42, sihir: 1 }),
  'M-02': A({ hx: 0, hy: 64, cd: .06, kl: [-12, 0], kr: [14, 0], zkl: 18, zkr: 20, bkl: .6, bkr: .6, tl: [22, 108], tr: [22, 118], zl: 38, zr: 36, jl: 'mangkuk', jr: 'raih', hadap: 72, sihir: 2 }),
  'M-03': A({ hx: 0, hy: 80, cd: .02, kl: [-20, 0], kr: [18, 0], zkl: 6, zkr: 6, tl: [-8, 88], tr: [36, 104], zr: 26, jl: 'siap', jr: 'tadah', hadap: 48, sihir: 1 }),
  'M-04': A({ hx: 0, hy: 60, cd: .12, kl: [-34, 0], kr: [30, 0], zkl: 10, zkr: 10, bkl: .5, bkr: .5, tl: [10, 92], tr: [50, 104], jl: 'siap', jr: 'mangkuk', hadap: 52, sihir: 1 }),
  'M-05': A({ hx: -4, hy: 60, cd: -.06, kl: [-50, 0], kr: [34, 0], tl: [42, 104], tr: [54, 116], zl: 6, zr: 6, jl: 'kembang', jr: 'kembang', hadap: 38, alis: 1, mulut: .8, sihir: 3 }),
  'M-06': A({ hx: 2, hy: 64, cd: .22, kl: [-46, 0], kr: [36, 0], tl: [-24, 98], tr: [58, 122], pd: .3, jl: 'ulur', jr: 'kembang', hadap: 36, mulut: .6, sihir: 1 }),
  'M-07': A({ hx: 0, hy: 66, cd: -.10, kl: [-40, 0], kr: [30, 0], tl: [-18, 100], tr: [42, 146], jl: 'cakar', jr: 'raih', hadap: 40, sihir: 1 }),
  'M-08': A({ hx: 0, hy: 60, cd: .14, kl: [-20, 0], kr: [18, 0], zkl: 16, zkr: 18, bkl: .6, bkr: .6, tl: [18, 90], tr: [40, 100], zl: 24, zr: 22, jl: 'kepal', jr: 'cakar', hadap: 66, sihir: 1 }),
  'M-09': A({ hx: 0, hy: 72, cd: -.08, kp: .15, kl: [-34, 0], kr: [30, 0], tl: [-20, 92], tr: [28, 160], jl: 'cakar', jr: 'tadah', hadap: 44, mulut: .5, sihir: 2 }),
  'M-10': A({ hx: -4, hy: 40, cd: -.04, kl: [-32, 0], kr: [22, 0], tkl: .4, tl: [14, 56], tr: [24, 136], zr: 30, jl: 'lemas', jr: 'tadah', hadap: 58, sihir: 1 }),
  // ---- JATUH & TERLUKA
  'F-01': A({ hx: 0, hy: 14, cd: -.62, kp: .3, kl: [62, 26], kr: [44, 34], tl: [-40, 24], tr: [-20, 60], zl: 24, jl: 'tumpu', jr: 'raih', hadap: 30, alis: -.5, mulut: .8 }),
  'F-02': A({ hx: 0, hy: 14, cd: -1.36, kl: [44, 26], kr: [36, 56], tl: [-36, 9], tr: [-30, 62], zl: 34, jl: 'lemas', jr: 'raih', hadap: 32, alis: -.5, mulut: .7 }),
  'F-03': A({ hx: 0, hy: 62, cd: .60, r: -.65, ay: 24, kl: [-30, 34], kr: [28, 32], tl: [36, 90], tr: [-20, 120], hadap: 36, jl: 'raih', jr: 'raih', alis: -.5, mulut: .9 }),
  'F-04': A({ hx: 0, hy: 70, cd: -.30, r: .72, ay: 24, kl: [-14, 6], kr: [34, 22], tl: [-40, 108], tr: [34, 128], hadap: 34, jl: 'kembang', jr: 'raih', alis: -.6, mulut: 1 }),
  'F-05': A({ hx: 0, hy: 60, cd: .7, r: 2.5, ay: 36, kl: [18, 14], kr: [32, 26], tl: [36, 82], tr: [22, 74], hadap: 30, jl: 'siap', jr: 'siap', alis: -.5, mulut: .9 }),
  'F-06': A({ hx: 0, hy: 13, cd: -.50, kp: .2, kl: [78, 2], kr: [40, 0], tl: [-42, 7], tr: [-36, 7], zl: 20, zr: 22, jl: 'tumpu', jr: 'tumpu', hadap: 28, alis: -.2, mulut: .4 }),
  'F-07': A({ hx: 0, hy: 14, cd: -.70, kp: .4, kl: [50, 24], kr: [42, 58], tl: [-32, 12], tr: [22, 58], jl: 'tumpu', jr: 'siap', hadap: 26, alis: -.5, mulut: .7 }),
  'F-08': A({ hx: 0, hy: 22, cd: -1.62, kl: [30, 8], kr: [42, 52], tl: [-22, 8], tr: [-34, 30], zl: 32, jl: 'lemas', jr: 'raih', hadap: 28, alis: -.6, mulut: .5 }),
  'F-09': A({ hx: 0, hy: 72, cd: -.86, ay: 26, lk: 7, kp: -.1, kl: [42, 22], kr: [54, 46], tl: [16, 128], tr: [-56, 130], hadap: 28, jl: 'raih', jr: 'lemas', alis: -.7, mulut: 1 }),
  'F-10': A({ hx: -4, hy: 40, cd: .66, kl: [-38, 0], kr: [18, 0], bkr: .5, tkl: .3, tl: [36, 7], tr: [-34, 110], zl: 18, zr: 26, jl: 'tumpu', jr: 'ulur', hadap: 38, alis: -.4, mulut: .4 }),
};
Object.assign(POSE, GERAK80);

// ---------- RANGKAIAN: pose disambung jadi gerak. Koordinat dunia kecil (cm), jadi telapak yang menapak tidak meluncur. ----------
const G = GERAK80, PI2 = Math.PI * 2, { sin, cos, abs, max } = Math;
/** Ambil pose lalu pindahkan badannya ke X; kaki boleh ditaruh di tempat dunia tetap. */
const di = (n, X, o = {}) => { const p = { ...(typeof n === 'string' ? G[n] || POSE[n] : n), ...o }, g = (q) => [q[0] + X, q[1], ...q.slice(2)]; return { ...p, hx: p.hx + X, tl: g(p.tl), tr: g(p.tr), kl: o.KL ? [...o.KL] : g(p.kl), kr: o.KR ? [...o.KR] : g(p.kr) }; };
const bersih = (J) => J.map(([t, p, ...r]) => { const { KL, KR, ...q } = p; void KL; void KR; return [t, q, ...r]; });
/** Keadaan lari di tempat pada fase f (0-1): telapak menapak bergerak mundur rata, tumit naik, lutut maju. Pasangkan dengan jx di adegan, laju = 65 / (0,34 T) cm/dtk. */
export const lari = (f, o = {}) => { const kaki = (p) => { p = ((p % 1) + 1) % 1; const K = [[0, 30, 0], [.34, -35, 0], [.44, -54, 20], [.55, -56, 42], [.68, -24, 44], [.80, 12, 34], [.92, 34, 14], [1, 30, 0]]; let i = 1; while (K[i][0] < p) i++; const a = K[i - 1], b = K[i], k = (p - a[0]) / (b[0] - a[0]); if (i === 1) return [a[1] + (b[1] - a[1]) * k, 0]; const z = K[max(0, i - 2)], c = K[Math.min(K.length - 1, i + 1)], h = b[0] - a[0], n = (j) => { const m0 = i === 2 && j === 2 ? 0 : (b[j] - z[j]) / (b[0] - z[0] || 1), m1 = i === K.length - 1 ? (j === 1 ? -65 / .34 * .4 : -60) : (c[j] - a[j]) / (c[0] - a[0]), k2 = k * k, k3 = k2 * k; return (2 * k3 - 3 * k2 + 1) * a[j] + (k3 - 2 * k2 + k) * h * m0 + (3 * k2 - 2 * k3) * b[j] + (k3 - k2) * h * m1; }; return [n(1), max(0, n(2))]; }; const c = cos(PI2 * (f - .02)), c2 = cos(2 * PI2 * (f - .17));
  return P({ hx: 0, hy: 75 - 4.5 * c2, cd: .34 + .03 * c2, kp: .10 + .03 * c2, pd: -.26 * c, kr: kaki(f), kl: kaki(f + .5), tl: [3 + 34 * c, 100 + 13 * c], tr: [3 - 34 * c, 100 - 13 * c], zl: 11 - 4 * c, zr: 11 + 4 * c, alis: .7, ...kpl, ...o }); };
const kunciLari = (n, T = .64) => { const J = []; for (let i = 0; i <= n * 40; i++) J.push([i / 40 * T, lari(i / 40), 'lurus']); return J; };
// tambahan pose antara supaya ayunan punya ancang-ancang, lewat, dan sisa tenaga
const jab = { ...G['C-02'], tl: [60, 118], tr: [22, 112], zl: 4, cd: .22, pd: -.40, hx: 4 }, silang = { ...G['C-02'], tl: [20, 112], tr: [66, 118], zr: 4, cd: .30, pd: .48, hx: 8, bkl: .1, mulut: .7 }, hook = { ...G['C-02'], tl: [44, 120], tr: [20, 114], zl: 4, cd: .16, pd: -.55, el: [0, .3, 1, .9], mulut: .5 };
const lutut = { ...G['C-09'], kr: [30, 58], tkr: .2, cd: -.10, mulut: .2 }, tebasT = { ...G['W-07'], hy: 56, cd: .40, tr: [58, 76], th: -.62, dua: 1, tl: [48, 84], pd: .1, mulut: .8, miring3: .2 }, ancangT = { ...G['W-08'], hy: 74, cd: -.20, tr: [-2, 162], th: 2.55, hx: -3 }, naikT = { ...G['W-05'], hy: 76, cd: -.10, tr: [46, 142], th: 1.12, tl: [-30, 92], pd: .35, mulut: .7 }, datar = { ...G['W-07'], hy: 62, cd: .10, tr: [56, 98], th: .03, tl: [-24, 104], miring3: .06, pd: .1, mulut: .6 }, silangT = { ...tebasT, hy: 60, tr: [50, 72], th: -.95, cd: .34 };
const box = [{ jenis: 'kotak', x: -14, w: 56, h: 40, d: 74 }], bar = palang(206);
/** Nama rangkaian -> [[waktu, pose, gerak]]. Dipakai di adegan lewat tokoh.rangkai. */
export const RANGKAI = {
  lari: kunciLari(14),
  // chudan, jodan, tebas turun, seret ke belakang, sabet naik, incar, tusuk, putar (hadap berputar 360), tebas serong, tenang
  kata_pedang: bersih([[0, di('W-10', 0)], [.55, di('W-10', 0, { hy: 56, cd: .16 })], [1.05, di(ancangT, 2, { KL: [-34, 0], KR: [30, 0] })], [1.20, di(ancangT, 1, { hy: 75, cd: -.23, th: 2.68, KL: [-34, 0], KR: [30, 0] })], [1.36, di(tebasT, 18, { KL: [-34, 0], KR: [56, 0] }), 'cepat'], [1.72, di(tebasT, 19, { hy: 55, KL: [-34, 0], KR: [56, 0] })],
    [2.18, di('W-06', 14, { KL: [-34, 0], KR: [56, 0] })], [2.34, di('W-06', 13, { hy: 57, cd: .36, th: -2.78, KL: [-34, 0], KR: [56, 0] })], [2.52, di(naikT, 32, { KL: [-14, 0], KR: [56, 0] }), 'cepat'], [2.86, di(naikT, 32, { th: 1.25, KL: [-14, 0], KR: [56, 0] })],
    [3.34, di('W-04', 24, { KL: [-14, 0], KR: [56, 0] })], [3.62, di('W-04', 21, { hy: 57, tr: [-6, 128], KL: [-14, 0], KR: [56, 0] })], [3.78, di('W-07', 46, { hy: 57, cd: .32, KL: [-14, 0], KR: [86, 0], jl: 'kembang' }), 'cepat'], [4.18, di('W-07', 46, { hy: 58, cd: .30, KL: [-14, 0], KR: [86, 0], jl: 'ulur' })],
    [4.62, di('W-09', 40, { hy: 62, tr: [8, 106], th: 1.5, tl: [-4, 100], dua: .6, KL: [16, 0], KR: [62, 0] })], [4.84, di(datar, 40, { hy: 58, cd: .16, KL: [20, 0], KR: [62, 0] }), 'cepat'], [5.30, di(datar, 40, { hy: 60, KL: [16, 0], KR: [66, 0] })],
    [5.80, di(ancangT, 38, { th: 2.2, hy: 72, KL: [6, 0], KR: [66, 0] })], [5.93, di(ancangT, 37, { th: 2.4, hy: 73, KL: [6, 0], KR: [66, 0] })], [6.09, di(silangT, 52, { KL: [6, 0], KR: [88, 0] }), 'cepat'], [6.55, di(silangT, 52, { hy: 59, KL: [6, 0], KR: [88, 0] })],
    [7.35, di('W-10', 48, { KL: [20, 0], KR: [78, 0] })], [8.2, di('W-03', 50, { KL: [40, 0], KR: [62, 0], alis: .4 })], [9, di('W-03', 50, { KL: [40, 0], KR: [62, 0], alis: .3 })]]),
  // jaga, jab, silang, kait, tendang samping, tendang tinggi, pukulan balik berputar, rendah
  tarung: bersih([[0, di('C-02', 0)], [.40, di('C-02', -3, { hy: 66, pd: .15, KL: [-22, 0], KR: [20, 0] })], [.50, di(jab, 4, { KL: [-22, 0], KR: [32, 0] }), 'cepat'], [.68, di('C-02', 4, { KL: [-14, 0], KR: [32, 0], pd: -.2 })], [.79, di(silang, 10, { KL: [-14, 0], KR: [32, 0] }), 'cepat'], [1.02, di('C-02', 10, { KL: [-14, 0], KR: [32, 0], pd: .35 })], [1.13, di(hook, 14, { KL: [-14, 0], KR: [32, 0] }), 'cepat'], [1.42, di('C-02', 14, { KL: [-6, 0], KR: [34, 0] })],
    [1.78, di(lutut, 14, { KL: [8, 0] })], [1.90, di('C-09', 18, { KL: [8, 0] }), 'cepat'], [2.14, di('C-09', 18, { KL: [8, 0], kr: [66, 78] })], [2.40, di(lutut, 16, { KL: [8, 0] })], [2.68, di('C-04', 24, { KL: [-16, 0], KR: [62, 0] })],
    [3.02, di('C-04', 30, { hy: 64, cd: .22, KL: [2, 0], KR: [62, 0] })], [3.18, di({ ...lutut, kl: [24, 60], kr: [0, 0] }, 50, { KR: [58, 0] })], [3.34, di({ ...G['C-07'], kl: [58, 126], kr: [-8, 0], tr: [26, 122], tl: [-22, 106] }, 56, { KR: [58, 0] }), 'cepat'], [3.58, di({ ...G['C-07'], kl: [56, 122], kr: [-8, 0], tr: [26, 122], tl: [-22, 106] }, 56, { KR: [58, 0] })], [3.88, di({ ...lutut, kl: [20, 44], kr: [0, 0] }, 54, { KR: [58, 0] })],
    [4.20, di('C-08', 50, { KL: [22, 0], KR: [78, 0] })], [4.60, di('C-08', 50, { hy: 36, KL: [22, 0], KR: [78, 0] })], [5.10, di('C-02', 48, { KL: [28, 0], KR: [68, 0] })], [5.6, di('C-02', 48, { hy: 67, KL: [28, 0], KR: [68, 0] })]]),
  // naik kotak, melompat jauh, mendarat rendah, berdiri
  lompati: bersih([[0, di('R-01', -112, { ay: 6, bekal: box })], [.14, di('R-10', -92, { KL: [-140, 18], KR: [-62, 0], bekal: box })], [.34, di('J-01', -66, { hy: 66, KL: [-52, 24], KR: [-62, 0], bekal: box, tl: [28, 108] }), 'lurus'], [.56, di({ ...G['V-04'], kl: G['V-04'].kr, kr: G['V-04'].kl }, -38, { hy: 92, cd: .40, KL: [-20, 40], KR: [-62, 4], bekal: box })], [.80, di('V-05', -14, { ay: 0, hy: 92, cd: .46, KL: [-20, 40], KR: [4, 44], tl: [-30, 130], tr: [-36, 128], bekal: box })], [.98, di('V-05', -4, { ay: 0, hy: 80, cd: .56, KL: [-20, 40], KR: [2, 40], tl: [-34, 118], tr: [-40, 116], bekal: box })],
    [1.20, di('J-06', 20, { ay: 44, KL: [-20, 2], bekal: box }), 'naik'], [1.44, di('J-08', 50, { ay: 62, bekal: box }), 'naik'], [1.72, di('J-05', 78, { ay: 4, kr: [26, 4], kl: [-22, 6], tl: [-30, 130], tr: [30, 138], bekal: box }), 'turun'], [1.86, di('H-01', 88, { hy: 36, KL: [54, 0], KR: [104, 0], bekal: box }), 'cepat'], [2.24, di('H-01', 88, { hy: 34, KL: [54, 0], KR: [104, 0], bekal: box })], [2.85, di('C-02', 90, { hy: 78, cd: .06, KL: [76, 0], KR: [104, 0], jl: 'siap', jr: 'siap', bekal: box })], [3.4, di('C-02', 90, { hy: 79, cd: .04, KL: [76, 0], KR: [104, 0], jl: 'lemas', jr: 'lemas', bekal: box })]]),
  // bergantung, mengayun kaki, melepas, mendarat berlutut
  palang: (() => { const B = { bekal: bar }, g = (u, o = {}) => ({ ...G['V-10'], ...B, ay: 0, hx: 26 * u, hy: 118 + 5 * abs(u), cd: -.42 * u, tl: [6, 203], tr: [6, 203], kl: [26 * u + 40 * u - 6, 44 + 22 * abs(u)], kr: [26 * u + 46 * u + 2, 48 + 26 * abs(u)], bkl: .25, bkr: .25, ...o }); return bersih([[0, g(0)], [.42, g(-.5)], [.95, g(.75)], [1.5, g(-.95)], [2.02, g(1.15, { mulut: .4 })], [2.24, di('J-05', 62, { ...B, ay: 62, cd: -.1 }), 'naik'], [2.56, di('J-05', 92, { ...B, ay: 3, kr: [22, 4], kl: [-24, 6], tl: [-30, 130], tr: [30, 134] }), 'turun'], [2.70, di('H-08', 100, { ...B, hy: 34, cd: .36, KL: [70, 0], KR: [122, 0] }), 'cepat'], [3.1, di('H-08', 100, { ...B, KL: [70, 0], KR: [122, 0] })], [3.7, di('C-02', 104, { ...B, hy: 80, cd: .03, KL: [92, 0], KR: [116, 0], jl: 'lemas', jr: 'lemas' })]]); })(),
  // merayap, berhenti mengintip, melesat
  mengendap: bersih([[0, di('H-10', -40)], [.45, di('H-02', -34, { KL: [-68, 0], KR: [-14, 0], hy: 33 })], [.95, di('H-01', -14, { KL: [-44, 0], KR: [-14, 0], hy: 37 })], [1.45, di('H-02', 0, { KL: [-44, 0], KR: [18, 0], hy: 34 })], [1.95, di('H-01', 18, { KL: [-14, 0], KR: [18, 0], hy: 36, kp: .35 })], [2.55, di('H-01', 18, { KL: [-14, 0], KR: [18, 0], hy: 33, kp: .42, mata: .7 })], [2.80, di('H-07', 14, { KL: [-14, 0], KR: [24, 0], hy: 42, cd: .8 })], [3.02, di('R-10', 52, { KL: [-14, 0], KR: [78, 14] }), 'cepat'], [3.3, di('R-01', 92, { ay: 6 }), 'lurus']]),
  // kena pukul, terpental, jatuh, berguling, bangkit pelan
  jatuh: bersih([[0, di('C-02', 30)], [.35, di('C-02', 28, { hy: 70 })], [.47, di('F-09', 12, { ay: 10, hy: 76, cd: -.6 }), 'cepat'], [.70, di('F-09', -22, { ay: 22 }), 'naik'], [.98, di('F-02', -58, { hy: 15 }), 'turun'], [1.10, di('F-02', -62, { hy: 20, kr: [30, 66], kl: [40, 44] }), 'cepat'], [1.45, di('F-08', -64)], [2.05, di('F-07', -62)], [2.55, di('F-06', -60)], [3.05, di('F-06', -60, { cd: -.30, kp: -.1, mata: .6 })], [3.65, di('F-10', -46, { KL: [-80, 0], KR: [-28, 0] })], [4.15, di('F-10', -44, { hy: 43, KL: [-80, 0], KR: [-28, 0], tr: [-10, 80], jr: 'kepal' })], [4.75, di('H-08', -44, { KL: [-74, 0], KR: [-26, 0], alis: .9 })], [5.45, di('C-02', -42, { hy: 74, KL: [-62, 0], KR: [-26, 0], alis: 1 })], [6, di('C-02', -42, { KL: [-62, 0], KR: [-26, 0], alis: 1 })]]),
  // kumpulkan tenaga di telapak, angkat, lepaskan
  sihir: bersih([[0, di('M-03', 0)], [.6, di('M-03', 0, { tr: [36, 108], sihir: 1.2 })], [1.2, di('M-02', 0)], [1.75, di('M-09', -4)], [2.2, di('M-01', -8, { tr: [10, 116], tl: [8, 104], cd: -.14, jl: 'cakar', jr: 'cakar', sihir: 2.4 })], [2.36, di('M-05', 6), 'cepat'], [2.95, di('M-05', 6)], [3.6, di('M-04', 0, { sihir: .5 })]]),
  // jari satu per satu: buka, kepal, mengembang, menunjuk, menadah, mencakar, menggenggam
  jari: (() => { const b = (jr, jl, o = {}) => P({ hx: 0, tr: [36, 120], zr: 20, tl: [32, 112], zl: 17, cd: .02, kp: -.22, puntir: 0, alis: .4, jr, jl, ...o }), L = [['lemas', 'lemas'], ['buka', 'buka'], ['kepal', 'kepal'], ['kembang', 'kembang'], ['mangkuk', 'mangkuk', { tr: [36, 114] }], ['tadah', 'tadah', { tr: [40, 112], tl: [38, 108] }], ['panggil', 'tawar'], ['tunjuk', 'lemas', { tr: [44, 122] }], ['cakar', 'cakar', { tr: [40, 124], tl: [38, 118] }], ['raih', 'jangkau', { tr: [44, 122] }], ['kepal', 'kepal', { cd: .05 }]], J = []; let t = 0; for (const [r, l, o] of L) { J.push([t, b(r, l, o)], [t + .22, b(r, l, o)]); t += .50; } return J; })(),
};
