import { lereng, naik, rumahan, pusat, deret, jalanan } from '../tata.js';
import { kampung } from '../kota.js'; import { GAYA } from '../gaya.js';
import * as B from '../bangun.js'; import { fb, sin, abs, max, hex, aduk } from './_.js';
export default { nama: 'Kaca', jenis: 'negara', tokoh: 'mira', benih: 71,
  langit: { atas: '#4a68b0', tengah: '#a8c0ea', bawah: '#ffcad0', tanah: '#8a90b0', silau: '#ffd0c8', kuat: .92, peralihan: .40, sebar: 9 }, matahari: { az: 206, alt: 15, warna: '#ffd8cc', kuat: 5.2, besar: 1.4, cakram: .036 },
  kabut: { warna: '#dcc8dc', kuat: .92, rapat: .0060, tinggi: .02, maks: .92, silau: .6 }, awan: { dasar: 460, tebal: 150, tutup: .42, rapat: .65, skala: .0011, terang: '#ffe0dc', kuat: 1.5, gelap: '#94a0d0', regang: .4 }, bintang: .35,
  tutup: ['#ffffff', 0], ambien: 1.05, warnaAO: '#6a78b0', basah: .55, air: { y: 0, pantul: 1 }, udara: 'cahaya', gradasi: { pajanan: .98, jenuh: 1.06, bayang: '#2e3a78', terang: '#fff2f0' },
  bangun(D) {
    const q = D.r, h = (x, z) => (fb(x * .5, z * .5, 0, 3) - .5) * .015; D.medan({ h, Z1: 1500, warna: '#dfe6f2', pola: 'garam', kasar: .2, w: (x, z) => aduk(hex('#dfe6f4'), hex('#c4cfe6'), fb(x * .12, z * .12)) });
    const S = D.rupa(), kc = (w, k = .06) => S.cat(w, { pola: 'kaca', kasar: k, logam: .9, ragam: .12 });
    for (const [x, z, n, H] of [[-34, -120, 9, 26], [40, -140, 11, 34], [-86, -230, 12, 50], [78, -260, 12, 56]]) S.di(x, 0, z, () => { for (let i = 0; i < n; i++) { kc(['#b8ccf0', '#cfdcf6', '#dccbea'][i % 3]); S.di((q() - .5) * n * 1.6, -1, (q() - .5) * n, { rz: (q() - .5) * .5, ry: q() }, () => B.serpih(S, { h: H * (.4 + .6 * q()), w: H * .13, t: .4, b: i + abs(x) })); } });
    for (const [x, z, H, m, b] of [[-4.6, -6.4, 4.6, .16, 1], [-5.4, -7.4, 6.6, -.05, 2], [-6.3, -6.6, 3.6, .30, 3], [5.0, -7.8, 5.6, -.18, 4], [5.9, -8.6, 7.4, .04, 5], [6.6, -7.2, 3.8, -.34, 6], [-3.9, -14, 5.2, .1, 7], [4.4, -16, 6, -.12, 8]]) { kc(['#b4c8f2', '#d4e0fa', '#e2ccea'][b % 3], .04); S.di(x, -.15, z, { rz: -m, ry: x < 0 ? .5 : -.5 }, () => B.serpih(S, { h: H, w: .9 + .16 * H, t: .16, b })); }
    const K = D.bentuk((r) => B.serpih(r.cat('#d4e2fa', { pola: 'kaca', kasar: .06, logam: .9 }), { h: 1, w: .34, t: .06, b: 3 }));
    D.instans(K, D.sebar(240, { Z: [6.4, 90], X: [-9, 9], syarat: (x, z) => abs(x) > 2.7 || z < -16 }).map((p) => { const s = (.12 + .7 * q() ** 3) * (1 + max(0, -p.z) * .02); return { ...p, y: -.04, s: [s, s * (.6 + q()), s], ry: q() * 6, rz: (q() - .5) * .8 }; }));
    D.instans(K, [...Array(90)].map(() => { const Z = 14 + 70 * q(), s = .25 + 1.2 * q() ** 2; return { x: (q() - .5) * 16 * Z / 7, y: 2 + Z * .42 * q(), z: 7 - Z, s: [s, s, s], ry: q() * 6, rz: q() * 6, rx: q() * 6 }; }));
    const F = D.rupa('depan').cat('#8ea4d4', { pola: 'kaca', kasar: .1, logam: .85 }); for (const [x, H, m] of [[-3.1, 1.5, .2], [-2.6, .8, -.2], [3.0, 1.1, -.25], [3.4, 1.8, -.1]]) F.di(x, -.2, 3.2, { rz: -m }, () => B.serpih(F, { h: H, w: .5, t: .08, b: x * 7 + 40 }));
    { D.h = () => 0; pusat(D, 'kaca', 0, -72, { s: 1.8 }); const Lk = []; for (const [k, zz] of [[1, -20], [1, -28], [2, -37], [2, -47], [3, -58], [3, -72], [2, -88]]) for (let i = 0; i < 7; i++) for (const s of [-1, 1]) { const x = s * ((zz < -50 ? 24 : 6.4 - zz * .08) + i * (4 + 2.3 * k)); if (abs(x) > (7 - zz) * 1.25) continue; Lk.push({ x, z: zz - i * 1.4, kelas: k, s: 1.05, ry: -s * .35, y: 0 }); } kampung(D, GAYA.kaca, Lk, { ragam: 4, benih: 4 });
    deret(D, 'kaca', [[-6.6, -15, 't0'], [6.6, -15, 'u0'], [-11, -21, 't1'], [11.4, -22, 'l']]); jalanan(D, [[-1.5, -8.5, 'gosok'], [1.4, -11, 'jalan', -1], [-.3, -15, 'ngobrol'], [.6, -15, 'ngobrol', -1], [2.6, -18, 'pikul']]); }
  } };
