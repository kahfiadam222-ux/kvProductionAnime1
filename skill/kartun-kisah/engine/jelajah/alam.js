// Rincian alam di sekitar tempat syuting: kerikil, batu berlumut, rumpun rumput, bunga liar, semak, daun gugur, dan ranting.
// Disebar pasti (bukan acak tiap bingkai) dan digabung menjadi satu mesh, jadi murah digambar. Jalan batu hanya mendapat kerikil dan daun; air dilewati.
import * as T from '../lib/three.module.js'; import { Rupa, acak, TAU } from '../dunia/rupa.js'; import { bahanDunia } from './properti.js';
const { sin, cos, PI, hypot, sqrt } = Math;
const HIJAU = ['#5a8a3a', '#6c9c40', '#80a848', '#4c7a38'], BUNGA = ['#f0d048', '#e8e4f8', '#d86a80', '#8a9ae8', '#f09048'], GUGUR = ['#b8782c', '#c89a38', '#8a5a2a', '#9a8a34'], BATU = ['#8a847c', '#726c68', '#9a9288'];
export const alam3 = (D, { x = 0, z = 0, r = 9, benih = 1, hindari = [] } = {}) => { const q = acak(benih * 191 + 23), pilih = (L) => L[(q() * L.length) | 0];
  const R = new Rupa(benih); R.asap = [];
  const sebar = (n, dalam, luar, rumput, f) => { for (let i = 0, k = 0; i < n * 3 && k < n; i++) { const a = q() * TAU, j = sqrt(dalam * dalam + q() * (luar * luar - dalam * dalam)), X = x + cos(a) * j, Z = z + sin(a) * j; if (D.jS && D.jS(X, Z) < 1.2) continue; const jalan = D.jl ? D.jl(X, Z) : 0; if (rumput && jalan === 1) continue; if (hindari.some(([hx, hz, hr]) => hypot(hx - X, hz - Z) < hr)) continue; k++; R.di(X, D.pijak(X, Z), Z, { ry: q() * TAU }, () => f(jalan)); } };
  // kerikil dan daun gugur: di mana saja, termasuk jalan
  sebar(150, .5, r, 0, () => { R.cat(pilih(BATU), { pola: 'balok', kasar: .95, ragam: .2 }); R.bola(.018 + q() * .04, { n: 5, s: [1.3, .6, 1] }); });
  sebar(170, .4, r, 0, () => { R.cat(pilih(GUGUR), { pola: 'daun', ragam: .15 }); R.di(0, .012, 0, { rx: -PI / 2 + (q() - .5) * .3 }, () => R.papan([[0, -.045], [.028, 0], [0, .055], [-.028, 0]], .004)); });
  sebar(26, .6, r, 0, () => { R.cat('#6a4a30', { pola: 'kulit' }); const l = .15 + q() * .3; R.tabung([[-l / 2, .015, 0], [0, .03, (q() - .5) * .08], [l / 2, .015, 0]], .008, 4); });
  // batu besar berlumut
  sebar(14, 2.2, r, 1, () => { const s = .12 + q() * .22; R.cat(pilih(BATU), { pola: 'balok', kasar: .9, ragam: .18 }); R.di(0, s * .35, 0, () => R.bola(s, { n: 8, s: [1.3, .75, 1] })); R.cat('#5c7a34', { pola: 'rumput', ragam: .25 }); R.di(s * .2, s * .86, 0, () => R.bola(s * .55, { n: 7, s: [1.4, .28, 1] })); });
  // rumpun rumput: tiap rumpun beberapa helai yang ikut bergoyang
  sebar(230, .7, r, 1, () => { const h = .09 + q() * .2; for (let i = 0; i < 6; i++) { R.cat(pilih(HIJAU), { pola: 'daun', goyang: .5, ragam: .12 }); R.di((q() - .5) * .14, 0, (q() - .5) * .14, { ry: q() * TAU, rz: (q() - .5) * .7 }, () => R.papan([[-.012, 0], [.012, 0], [.004, h * .65], [0, h * (.8 + q() * .5)]], .003)); } });
  // bunga liar
  sebar(60, .9, r, 1, () => { const w = pilih(BUNGA), h = .1 + q() * .14; R.cat('#4c7a38', { pola: 'daun', goyang: .35 }); R.tabung([[0, 0, 0], [.012, h, 0]], .005, 4); R.cat(w, { kasar: .6, ragam: .1, goyang: .35 }); R.di(.012, h, 0, { rx: -.25 }, () => { for (let i = 0; i < 5; i++) R.di(0, 0, 0, { ry: i / 5 * TAU }, () => R.di(.022, 0, 0, () => R.bola(.018, { n: 6, s: [1.5, .35, 1] }))); R.cat('#f8c030', { goyang: .35 }); R.bola(.012, { n: 6 }); }); });
  // semak di pinggir
  sebar(16, 3.2, r + 3, 1, () => { const s = .22 + q() * .26; for (let i = 0; i < 9; i++) { R.cat(pilih(HIJAU), { pola: 'daun', goyang: .25, ragam: .3 }); R.di((q() - .5) * s * 1.6, s * (.35 + q() * .7), (q() - .5) * s * 1.6, () => R.bola(s * (.34 + q() * .2), { n: 8, s: [1.1, .85, 1] })); } });
  const m = new T.Mesh(R.jadi(), bahanDunia()); m.castShadow = m.receiveShadow = true; m.layers.enable(1); return m; };
