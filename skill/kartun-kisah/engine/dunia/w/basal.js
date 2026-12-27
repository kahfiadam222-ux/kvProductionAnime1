import { lereng, naik, rumahan, pusat, deret, jalanan } from '../tata.js';
import * as B from '../bangun.js'; import { laga } from '../tempat.js'; import { fb, halus, max, abs, PI, hex, aduk } from './_.js';
export default { nama: 'Basal', jenis: 'negara', tokoh: 'wira', benih: 31,
  langit: { atas: '#4a7ab8', tengah: '#b8c4c0', bawah: '#f8dca4', tanah: '#8a5e3a', silau: '#ffd890', kuat: .85, peralihan: .45, sebar: 8 }, matahari: { az: 138, alt: 40, warna: '#ffd9a0', kuat: 6.4, besar: 1.0 },
  kabut: { warna: '#e8bc82', kuat: .85, rapat: .0062, tinggi: .018, maks: .93, silau: .7 }, awan: { dasar: 520, tebal: 220, tutup: .40, rapat: .8, skala: .0012, terang: '#fff0d4', kuat: 1.5, gelap: '#b89a90' },
  tutup: ['#c89858', .16], ambien: 1.05, warnaAO: '#7a5048', basah: .05, udara: 'debu', gradasi: { pajanan: .98, jenuh: 1.08, bayang: '#4a2a3a', terang: '#fff2d2' },
  bangun(D) { D.kosong = (x, z) => z < -24;
    const q = D.r, h = (x, z) => (fb(x * .1, z * .1, 0, 4) - .45) * 1.6 * (1 - laga(x, z, 7, 14)) + (fb(x * .8, z * .8, 2, 3) - .5) * .05;
    D.medan({ h, Z1: 420, warna: '#c89a64', pola: 'pasir', k: (x, z) => (abs(x) < 2.7 + .5 * fb(x * .4, z * .9) && z > -78 ? 3 : 12), w: (x) => aduk(hex('#cf9f66'), hex('#a8744a'), halus(3, 9, abs(x))) });
    // dinding ngarai kiri dan kanan
    const T = D.rupa().cat('#b87c4a', { pola: 'lapis' });
    for (const [s, x, z0, z1, H, t] of [[1, -9.5, 4, -34, 17, 3.4], [-1, 10.5, 6, -30, 14, 3.4], [1, -21, -28, -92, 38, 7], [-1, 23, -26, -96, 46, 8]]) T.di(x, -1, 0, { ry: s * PI / 2 }, () => B.tebing(T, { x0: s > 0 ? -z0 : z1, x1: s > 0 ? -z1 : z0, h: H, tonjol: H * .11, teras: t, b: abs(x), n: 90, m: 64, f: 4 / H }));
    const P = D.rupa().cat('#c08a54', { pola: 'balok', ragam: .05 }); 
    const A = D.rupa().cat('#b88656', { pola: 'tebing', ragam: .03 }); 
    const K = D.rupa().cat('#b88050', { pola: 'balok' });
    for (const [z, H] of [[-7.5, 4.2], [-14, 4.8], [-22, 5.4], [-32, 6]]) for (const s of [-1, 1]) K.di(s * (4.4 + -z * .06), h(s * 4.6, z), z, () => B.tiang(K, (z === -14 && s > 0) || (z === -32 && s < 0) ? { h: H * .55, r: .42, patah: 1, b: -z } : { h: H, r: .42, b: -z }));
    const L = D.rupa().cat('#a87048', { pola: 'lapis' }); for (const [x, z, r, H, b] of [[-90, -330, 70, 90, 1], [70, -300, 60, 110, 2], [0, -420, 90, 100, 3], [170, -380, 80, 120, 4], [-190, -390, 80, 100, 5]]) L.di(x, -5, z, () => B.gunung(L, { r, h: H, b, tajam: .45, f: .8 }));
    const S = D.bentuk((r) => B.batu(r.cat('#b07a4c', { pola: 'tebing' }), { b: 6, n: 20 }));
    D.instans(S, D.sebar(150, { Z: [6, 70], X: [-9, 9], syarat: (x) => abs(x) > 3 }).map((p) => { const s = .15 + 1.1 * q() ** 3 + max(0, -p.z) * .02; return { ...p, y: p.y - .05, s: [s * 1.2, s * .9, s], ry: q() * 6 }; }));
    const G = D.bentuk((r) => B.jumbai(r.cat('#b09a54', { ragam: .2 }), { n: 10, h: .34, sebar: .12 }));
    D.instans(G, D.sebar(900, { Z: [6, 40], X: [-9, 9], syarat: (x, z) => abs(x) > 3 && fb(x * .5, z * .5, 1, 3) > .5 }).map((p) => ({ ...p, s: .6 + .9 * q(), ry: q() * 6, w: [1, .8 + .3 * q(), .7] })));
    const N = D.rupa(); for (const s of [-1, 1]) N.di(s * 3.5, h(s * 3.5, -10.6), -10.6, () => B.bendera(N, { h: 5.4, w: .9, l: 3.4, warna: '#b8862c', b: s + 4, ayun: .35, pola: 'batik', tiangW: '#5a3a24' }));
    const F = D.rupa('depan').cat('#7a4c30', { pola: 'balok' }); F.di(3.0, -.1, 3.2, { ry: .4 }, () => F.balok(1.5, .75, .9, { a: [1.3, .8] })); F.di(-3.0, -.1, 3.4, { ry: -.3 }, () => F.balok(1.1, .42, .9));
    { const f = (x, z) => -.4 + naik((abs(x) - 5 - (-z - 26) * .05) / 34, 34, 9) * halus(24, 38, -z); lereng(D, 'basal', f, { Z0: 30, Z1: 118, X: 9, nu: 340, warna: '#c89860', dinding: '#a87048', polaD: 'lapis', polaT: 'pasir' }); pusat(D, 'basal', 0, -98, { y: 3, s: 1.75 }); rumahan(D, 'basal', 170, { jarak: .85, Z: [34, 100], X: [-8.4, 8.4], s: 1.05, hadap: 1.6, pusat: [0, -90], syarat: (x, z) => abs(x) > 6 && !(z < -72 && abs(x) < 25) });
    deret(D, 'basal', [[-6.8, -17.6, 't0'], [7.2, -18, 'u0'], [-7.2, -26, 't1'], [7.4, -27, 'l']]); jalanan(D, [[-1.6, -9, 'pahat'], [1.6, -12, 'panggul', -1], [.2, -17, 'gerobak'], [-.8, -23, 'jalan'], [2.4, -21, 'ngobrol', -1], [1.4, -21, 'ngobrol']]); }
  } };
