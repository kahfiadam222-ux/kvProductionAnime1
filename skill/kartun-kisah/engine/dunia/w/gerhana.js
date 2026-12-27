import { lereng, naik, rumahan, pusat, deret, jalanan } from '../tata.js';
import * as B from '../bangun.js'; import { laga } from '../tempat.js'; import { fb, halus, max, abs, sin, cos, hypot, PI, hex, aduk } from './_.js';
export default { nama: 'Gerhana', jenis: 'negara', tokoh: 'malam', benih: 57,
  langit: { atas: '#0c0820', tengah: '#3a2060', bawah: '#a4587c', tanah: '#1c1230', silau: '#c07090', kuat: .62, kuatSilau: .8, peralihan: .52, sebar: 6 }, matahari: { az: 180, alt: 32, warna: '#e0a8d8', kuat: 3.6, besar: 1.8 }, bulan: { jenis: 'gerhana', az: 180, alt: 32, besar: .135, kuat: 1.7, warna: '#ffc890' },
  kabut: { warna: '#7a5298', kuat: .56, rapat: .013, tinggi: .06, maks: .95, silau: .5 }, awan: { dasar: 300, tebal: 170, tutup: .40, rapat: .7, skala: .0019, terang: '#d898c0', kuat: .9, gelap: '#40285e' }, bintang: .8,
  tutup: ['#4a3a6a', .12], ambien: 1.25, warnaAO: '#4a3070', basah: .25, udara: 'debu', gradasi: { pajanan: 1.10, jenuh: 1.12, bayang: '#1c0c3c', terang: '#ffe4e0' },
  bangun(D) { D.kosong = (x, z) => z < -25;
    const q = D.r, h = (x, z) => (fb(x * .08, z * .08, 0, 4) - .42) * 3.4 * (1 - laga(x, z, 7, 15)) + (fb(x * .8, z * .8, 1, 3) - .5) * .06, jl = (z) => 1.1 * sin(z * .10);
    D.medan({ h, Z1: 420, warna: '#6a5a86', pola: 'rumput', w: (x, z) => aduk(hex('#a897b4'), hex('#4a3e6c'), halus(1.9, 3.6, abs(x - jl(z)) + fb(x * .6, z * .6, 3, 3) * .9)), k: (x, z) => (abs(x - jl(z)) < 2.5 ? 13 : 16) });
    // lingkaran batu bertulis
    const M = D.rupa();
    for (let i = 0; i < 9; i++) { const a = PI * i / 8, x = -cos(a) * 9.2, z = -9 - sin(a) * 11, H = 4.6 + 2.4 * ((i * 7) % 5) / 4; if (i === 4) continue; M.cat('#5a4c78', { pola: 'tebing', kasar: .7 }); M.di(x, h(x, z) - .2, z, { ry: (x < 0 ? 1 : -1) * .4, rz: (q() - .5) * .10 }, () => { M.balok(1.35, H, .75, { a: [1.0, .55], tumpul: .10 }); M.cat('#c890ff', { nyala: 3.2 }); for (let k = 0; k < 4; k++) M.di((q() - .5) * .3, H * (.30 + .14 * k), .37 - .02 * k, { rz: k % 2 ? .7 : -.5 }, () => { M.balok(.05, .34, .03); if (k % 2) M.balok(.24, .05, .03, { y: .14 }); }); }); }
    M.cat('#4a3d66', { pola: 'tebing' }); 
    const V = [1, 2, 3].map((b) => D.bentuk((r) => B.pinus(r, { h: 9, r: 1.9, n: 8, b, daun: '#3a3266', kayu: '#2a2038' }))), L = [[], [], []];
    for (const p of D.sebar(330, { Z: [12, 190], X: [-13, 13], jarak: 1.1, syarat: (x, z) => abs(x - jl(z)) > 4.4 + max(0, -z - 10) * .05 + 2 * fb(x, z) && !(abs(x) < 6 && z < -48 && z > -72) && hypot(x, z + 12) > 8.5 })) L[q() * 3 | 0].push({ ...p, y: p.y - .1, s: (.65 + .75 * q()) * (1 + max(0, -p.z) * .004), ry: q() * 6, w: [.8 + .4 * q(), .8 + .4 * q(), .9 + .3 * q()] });
    V.forEach((R, i) => D.instans(R, L[i]));
    const K = D.rupa(); for (const [x, z] of [[-2.9, -5.6], [3.1, -7.4], [-3.0, -11], [2.4, -15], [-3.4, -21], [.6, -27]]) { const X = x + jl(z) * .6; K.di(X, h(X, z), z, () => B.lentera(K, { h: 2.2, w: '#b070ff', nyala: 8, bahan: '#241a36', s: 1.15 })); D.cahaya(X, 2, z, 6.5, '#a060ff', 3.4); }
    const G = D.bentuk((r) => B.jumbai(r.cat('#7a68a8', { ragam: .25 }), { n: 10, h: .34, sebar: .12 }));
    D.instans(G, D.sebar(4200, { Z: [5.4, 50], X: [-10, 10], syarat: (x, z) => abs(x - jl(z)) > 2.2 + fb(x, z) }).map((p) => ({ ...p, s: .55 + .8 * q(), ry: q() * 6, w: [.7 + .5 * q(), .7 + .4 * q(), .8 + .4 * q()] })));
    const U = D.rupa().cat('#3a2e5a', { pola: 'tebing' }); for (const [x, z, r, H, b] of [[-120, -330, 90, 70, 1], [110, -350, 100, 86, 2], [10, -410, 110, 52, 3]]) U.di(x, -6, z, () => B.gunung(U, { r, h: H, b }));
    const F = D.bentuk((r) => B.jumbai(r.cat('#2c2244', { ragam: .2 }), { n: 18, h: .8, sebar: .18, w: .022 })); D.instans(F, [...Array(26)].map((_, i) => ({ x: (i % 2 ? 1 : -1) * (1.7 + 1.5 * q()), y: -.05, z: 3 + 1.1 * q(), s: .7 + .7 * q(), ry: q() * 6 })), 'depan');
    { const f = (x, z) => -.5 + naik((-z - 26 + abs(x) * .5) / 95, 20, 7); lereng(D, 'gerhana', f, { Z0: 32, Z1: 140, X: 11, warna: '#4a3e62', dinding: '#2e2642', jalan: (x) => abs(x) < 2.6, wJalan: '#7a6a92' }); pusat(D, 'gerhana', 0, -88, { s: 1.15 }); rumahan(D, 'gerhana', 130, { Z: [36, 120], X: [-10, 10], s: 1.0, jarak: .82, hadap: .7, pusat: [0, -88], syarat: (x, z) => abs(x) > 4 && hypot(x, z + 88) > 13 });
    deret(D, 'gerhana', [[-6.4, -14.5, 't0'], [6.8, -15.5, 't1'], [-10.5, -21, 'r2'], [10.6, -21, 'l']]); jalanan(D, [[-1.2, -8.8, 'lentera'], [1.5, -11.5, 'jalan', -1], [.3, -16, 'pikul'], [2.4, -19, 'sapu', -1]]); }
  } };
