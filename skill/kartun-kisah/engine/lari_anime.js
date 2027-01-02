// Siklus lari ala anime: badan condong 20-30 derajat (standar anime 100, aturan 34), pinggul dan kepala naik turun, bahu berlawanan dengan pinggul, ujung tangan dan kaki selalu melengkung.
// Fase dihitung dari jarak tempuh, jadi telapak yang menapak tidak meluncur. Dengan pose per 2 bingkai: 3,9 m/dtk = 8 gambar per siklus, 5,2 m/dtk = 6 gambar per siklus.
import { pose, campur } from './petarung.js';
const { sin, cos, PI, max, min } = Math;
/** Meter per siklus (dua langkah). */
export const LANGKAH = 2.6;
const T = .30, DEPAN = 26, BLKG = -52; // telapak menapak 30 % siklus, lalu melayang
const KAKI = [[0, DEPAN, 0], [T, BLKG, 0], [.38, -62, 24], [.49, -46, 50], [.64, -2, 47], [.77, 32, 35], [.89, 42, 15], [1, DEPAN, 0]];
const herm = (K, p, j) => { let i = 1; while (i < K.length - 1 && K[i][0] < p) i++; const a = K[i - 1], b = K[i], z = K[max(0, i - 2)], c = K[min(K.length - 1, i + 1)], h = b[0] - a[0], k = (p - a[0]) / h, m0 = (b[j] - z[j]) / (b[0] - z[0]), m1 = (c[j] - a[j]) / (c[0] - a[0]), k2 = k * k, k3 = k2 * k; return (2 * k3 - 3 * k2 + 1) * a[j] + (k3 - 2 * k2 + k) * h * m0 + (3 * k2 - 2 * k3) * b[j] + (k3 - k2) * h * m1; };
// ngebut: kaki belakang terulur panjang, lutut depan naik tinggi
const KAKI2 = [[0, 34, 4], [T, -62, 0], [.38, -74, 14], [.49, -56, 52], [.64, 6, 62], [.77, 50, 52], [.89, 56, 22], [1, 34, 4]];
const kaki2 = (p) => { p = ((p % 1) + 1) % 1; return p < T ? [campur(34, -62, p / T), 4 * (1 - p / T)] : [herm(KAKI2, p, 1), max(0, herm(KAKI2, p, 2))]; };
const kaki = (p) => { p = ((p % 1) + 1) % 1; return p < T ? [campur(DEPAN, BLKG, p / T), 0] : [herm(KAKI, p, 1), max(0, herm(KAKI, p, 2))]; };
/** jenis: 'sprint' lengan menekuk dan mengayun; 'ninja' kedua lengan lurus ke belakang dengan ujung yang berombak; 'pedang' ninja sambil menyeret bilah di belakang. */
export const lariAnime = (f, gaya = 'sprint') => { const but = /_?ngebut$/.test(gaya), jenis = gaya.replace(/_?ngebut$/, '') || 'sprint', langkah = but ? kaki2 : kaki; /* 'ngebut', 'ninja_ngebut', 'pedang_ngebut': condong 45 derajat, kepala tetap tegak menatap depan */ const c = cos(2 * PI * (f - .03)), d = cos(4 * PI * (f - .115)), ninja = jenis !== 'sprint', cd = (but ? .62 : ninja ? .40 : .30) + .03 * d, hy = (but ? 72 : 80) - 4 * d, hx = -7;
  const bx = hx + 45 * sin(cd), by = hy + 45 * cos(cd); // bahu; ujung lengan dihitung dari sini supaya ikut condong
  const ayun = (g) => { const u = (1 + g) / 2, y = campur(-31, -25, u) - 10 * (1 - g * g); return [bx + campur(-22, 19, u), by + y]; }; // pompa pendek setinggi pinggang sampai dada, telapak tidak naik ke bahu
  const ekor = (s) => { const w = sin(4 * PI * (f - .20) + s * .9); return [bx - 49 + 2 * w, by - 6 + 6.5 * w]; };
  const tangan = ninja ? { tl: ekor(0), tr: ekor(1), zl: 19, zr: 19, el: [-.3, .8, .5, .5], er: [-.3, .8, .5, .5], jl: 'lemas', jr: 'lemas', pd: -.16 * c }
    : { tl: ayun(cos(2 * PI * (f - .06))), tr: ayun(-cos(2 * PI * (f - .06))), zl: 13 - c, zr: 13 + c, el: [-1, -.35, .08, 1], er: [-1, -.35, .08, 1], jl: 'kepal', jr: 'kepal', pd: -.46 * c };
  return pose({ hx, hy, cd, kp: (but ? .52 : .34) + .05 * d, mr: .02 * c, lurus: 1, kr: langkah(f), kl: langkah(f + .5), alis: .8, mulut: ninja ? 0 : .25, ...tangan, ...(jenis === 'pedang' ? { th: 3.05 + .05 * sin(4 * PI * (f - .25)) } : {}) }); };
