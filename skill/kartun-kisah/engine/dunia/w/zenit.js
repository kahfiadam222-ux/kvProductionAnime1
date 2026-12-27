import { fb } from './_.js';
import { lereng, naik, rumahan, pusat, deret, jalanan } from '../tata.js';
import * as B from '../bangun.js'; import { halus, abs, sin, cos, hypot, PI, TAU, hex, EMAS } from './_.js';
export default { nama: 'Zenit', jenis: 'negara', tokoh: 'surya', benih: 43,
  langit: { atas: '#1f5fc0', tengah: '#7fb8ee', bawah: '#fff0cc', tanah: '#b8a890', silau: '#fff0b8', kuat: .92, peralihan: .42, sebar: 9 }, matahari: { az: 196, alt: 46, warna: '#fff0cc', kuat: 6.2, besar: 1.0, cakram: .05 },
  kabut: { warna: '#cfe0f2', kuat: .95, rapat: .0050, tinggi: .012, maks: .92, silau: .7 }, awan: { dasar: 380, tebal: 260, tutup: .40, rapat: 1, skala: .0014, terang: '#fff8e8', kuat: 1.9, gelap: '#9ab0d4' }, awan2: { dasar: -62, tebal: 44, tutup: .80, rapat: 1, skala: .0060, terang: '#fff6e4', kuat: 1.8, gelap: '#a8bcdc' },
  tutup: ['#e8dcc0', 0], ambien: .95, warnaAO: '#7a80a8', basah: .35, udara: 'cahaya', gradasi: { pajanan: .86, jenuh: 1.10, bayang: '#3a4a86', terang: '#fff6dc' },
  bangun(D) {
    const q = D.r, h = (x, z) => (z < -19 ? -70 * halus(-19, -20.2, z) : 0);
    D.medan({ h, Z1: 40, warna: '#efe6d6', pola: 'ubin', kasar: .3, w: (x, z) => { const r = hypot(x, z + 3); return (r > 3.2 && r < 3.55) || (r > 1.5 && r < 1.62) ? hex('#c89838') : r < 3.2 ? hex('#f2e8d4') : hex('#ddd2c2'); } });
    // langkan di tepi teras
    const P = D.rupa().cat('#f0e8da', { pola: 'marmer', kasar: .3, ragam: .02 });
    for (let i = 0; i < 26; i++) { const x = (i - 12.5) * .92; if (abs(x) < 2.5) continue; P.di(x, 0, -18.6, () => P.putar([[.16, 0], [.10, .10], [.17, .38], [.08, .74], [.15, .84]], 10)); }
    for (const s of [-1, 1]) { P.di(s * 7.8, .84, -18.6, () => P.balok(10.4, .16, .42)); P.di(s * 7.8, -.02, -18.6, () => P.balok(10.4, .12, .46)); }
    // deretan obelisk berpucuk emas
    const O = D.rupa();
    for (const [x, z, H] of [[4.0, -6.5, 6.4], [4.6, -11.5, 7], [5.2, -17.2, 7.6]]) for (const s of [-1, 1]) O.di(s * x, 0, z, () => { O.cat('#e4d8c6', { pola: 'marmer', kasar: .35 }); O.balok(1.15, .5, 1.15); O.di(0, .5, 0, () => O.balok(.95, .25, .95)); O.di(0, .75, 0, () => { O.balok(.62, H, .62, { a: [.40, .40] }); O.cat('#e0a838', EMAS); O.di(0, H, 0, () => O.balok(.40, .62, .40, { a: [.01, .01] })); for (const y of [.12, .5, .86]) O.di(0, H * y, 0, () => O.balok(.66 - .2 * y, .10, .66 - .2 * y)); }); });
    const K = D.rupa();
    // kota di atas awan
    for (const [x, z, y, s, b] of [[-46, -96, -50, .42, 1], [52, -150, -46, .55, 2], [-96, -210, -52, .8, 3], [110, -240, -48, .9, 4], [-20, -290, -40, .9, 5]]) K.di(x, y, z, { s }, () => {
      K.cat('#c8bca8', { pola: 'tebing' }); K.putar([[34, -60], [26, 0]], 24); K.cat('#efe6d8', { pola: 'marmer' }); K.putar([[26, 0], [26, 4], [22, 4], [22, 9], [10, 9]], 24);
      for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + b; K.di(sin(a) * 15, 9, cos(a) * 15, () => B.menara(K, { h: 20 + 9 * ((i + b) % 3), r: 3, sisi: 12, tingkat: 2, atapH: 7, wAtap: '#dca840', pAtap: 'polos', nyala: 1.4 })); K.cat('#efe6d8', { pola: 'marmer' }); }
      B.menara(K, { h: 48, r: 5, sisi: 14, tingkat: 3, atapH: 12, wAtap: '#dca840', pAtap: 'polos', nyala: 1.4 }); });
    // petak gandum
    const G = D.bentuk((r) => { B.jumbai(r.cat('#d8ac48', { ragam: .15 }), { n: 12, h: .95, sebar: .12, rebah: .28, w: .012 }); r.cat('#ecc868', { ragam: .12, goyang: .9 }); for (let i = 0; i < 7; i++) { const a = r.r() * TAU, d = .12 * r.r(); r.di(cos(a) * d, .74 + .16 * r.r(), sin(a) * d, { rz: (r.r() - .5) * .5 }, () => r.putar([[.004, 0], [.026, .05], [.02, .13], [0, .17]], 5)); } });
    for (const s of [-1, 1]) { const Q = D.rupa().cat('#e0d4c0', { pola: 'marmer' }); Q.di(s * 7.6, 0, -9, () => Q.balok(4.6, .42, 13, { tumpul: .03 })); D.instans(G, [...Array(620)].map(() => ({ x: s * (5.5 + 4.2 * q()), y: .38, z: -3 - 12.2 * q(), s: .8 + .5 * q(), ry: q() * 6, w: [1, .9 + .15 * q(), .8 + .2 * q()] }))); }
    const N = D.rupa(); for (const s of [-1, 1]) for (const z of [-9, -14.4]) N.di(s * 3.3, 0, z, () => B.bendera(N, { h: 5, w: .8, l: 3, warna: '#f4e6c4', b: s + z, ayun: .5, pola: 'batik', tiangW: '#c89030' }));
    const F = D.rupa('depan').cat('#cfc2ae', { pola: 'marmer' }); for (const s of [-1, 1]) F.di(s * 3.0, -.1, 3.3, () => { F.balok(.9, .5, .7); F.di(0, .5, 0, () => F.putar([[.30, 0], [.42, .34], [.38, .40]], 16)); });
    D.instans(G, [...Array(20)].map((_, i) => ({ x: (i % 2 ? 1 : -1) * (2.85 + .3 * q()), y: .7, z: 3.15 + .3 * q(), s: .6 + .2 * q(), ry: q() * 6 })), 'depan');
    { const r0 = (x, z) => hypot(x, (z + 100) * 1.1), f = (x, z) => { const r = r0(x, z) + 2 * fb(x * .1, z * .1); return r > 58 ? -20 - 50 * halus(58, 66, r) : -20 + naik(1 - r / 58, 32, 7); }; lereng(D, 'zenit', f, { Z0: 42, Z1: 180, X: 9, warna: '#eadcc0', dinding: '#d0bc98', polaT: 'ubin' }); pusat(D, 'zenit', 0, -98, { s: 1.75 }); rumahan(D, 'zenit', 120, { Z: [46, 116], X: [-8.6, 8.6], s: 1.15, pusat: [0, -98], rp: 55, syarat: (x, z) => r0(x, z) < 54 && hypot(x, z + 98) > 21 });
    deret(D, 'zenit', [[-6.9, -17, 't0', .35, .8], [6.9, -17, 't1', -.35, .8]]); jalanan(D, [[-1.7, -7, 'sapu'], [1.7, -9.5, 'jalan', -1], [-5.9, -5.4, 'sabit', 1, { dy: .38 }], [6.2, -7.4, 'sabit', -1, { dy: .38 }], [.4, -14, 'ngobrol'], [1.3, -14, 'ngobrol', -1]]); }
  } };
