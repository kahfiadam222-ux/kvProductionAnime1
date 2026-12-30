// Pakaian Kai dan keluarganya: busana sederhana yang tidak terikat zaman, tidak tradisional dan tidak kekinian. Orang biasa dari Dlaga, jadi tanpa zirah dan tanpa jubah pahlawan.
// Tiap orang punya siluet sendiri: Kai jaket kerja berkerah, Ayah jaket lebar berlengan gulung, Ibu jaket pas badan, Kyui mantel panjang.
import * as T from './lib/three.module.js';
export const keluarga = ({ bahan, h, blok, garis, bidang, bulat, M, lipatK, pipa, lingkar, kotak }) => {
  const PI = Math.PI, KULIT_SAPI = '#6b4428', KREM = '#f1eadb', LOGAM = '#c9a25a';
  const kulitSapi = () => bahan(KULIT_SAPI, { kasar: .6 }), logam = (w = LOGAM) => bahan(w, { kasar: .3, logam: .75 });
  const jahitan = (k, P, w) => { k.save(); k.setLineDash([12, 10]); garis(k, P, 4, w); k.restore(); };
  const sabukKulit = (w) => (k) => { blok(k, w); blok(k, h(w, -.35), 0, 10); blok(k, h(w, -.35), 118, 10); jahitan(k, [[0, 24], [1024, 24]], h(w, .35)); jahitan(k, [[0, 104], [1024, 104]], h(w, .35)); };
  /** Lengan kemeja yang digulung tepat di atas siku. */
  const gulung = (w, s = .56) => ({ r: [5.4, 5.9, 6.3, 6.5, 6.3], s, kendur: 2.2, f: (k) => { blok(k, w); for (const x of [70, 230, 400]) garis(k, [[x, 90], [x + 16, 380]], 8, h(w, -.12)); blok(k, h(w, -.07), 400, 112); for (const y of [400, 454]) blok(k, h(w, -.30), y, 5); } });
  const kemeja = (w) => (k, P, G) => { P([[-180, 1], [180, 1], [180, 0], [-180, 0]], w); G([[0, .93], [0, 0]], 4, h(w, -.28)); for (const y of [.82, .66, .50, .34]) G([[3, y], [4, y]], 8, h(w, -.45)); for (const s of [1, -1]) P([[0, .90], [s * 30, 1], [s * 8, 1]], h(w, .06)); for (const s of [1, -1]) G([[0, .90], [s * 30, 1]], 4, h(w, -.32)); };
  const celana = (w, r, f) => ({ r, s: .93, kendur: 1, f: (k, i) => { blok(k, w); for (const x of [126, 382]) garis(k, [[x, 0], [x + 6, 512]], 4, h(w, -.30)); for (const [x, y] of [[80, 246], [300, 262], [200, 420]]) garis(k, [[x, y], [x + 70, y + 16]], 7, h(w, -.20)); f?.(k, i); } });
  /** Tali tas menyilang badan dari bahu kiri ke pinggul kanan. */
  const taliTas = (A, w) => { const L = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * PI * 2, y = 25 + 20 * Math.sin(a + .15), k = y > 40 ? 1 - (y - 40) * .035 : 1; L.push([Math.cos(a) * 12.3 * k, y, -Math.sin(a) * 15.4 * k]); } const q = pipa(L, 1.0, bahan(w, { kasar: .6 }), 90); A.add(q); };
  const kaus = (w, lr = .93) => (k, P, G) => { P([[-180, 1], [180, 1], [180, 0], [-180, 0]], w); G([[-60, 1], [-24, lr + .01], [0, lr], [24, lr + .01], [60, 1]], 9, h(w, -.16)); for (const [a, b] of [[[-40, .40], [-12, .30]], [[42, .44], [10, .32]], [[-30, .20], [20, .14]]]) G([a, b], 6, h(w, -.12), .8); };
  /** Kerah jaket rebah: dua lembar yang terbuka di depan. */
  const kerah = (A, w, { t = 4.4, R = 10.4, r = 8.8, buka = .55, y = 47.2 } = {}) => { const q = new T.Mesh(new T.CylinderGeometry(r, R, t, 34, 1, true, PI * .5 + buka, PI * 2 - 2 * buka), bahan(w, { kasar: .85, kain: 1, dua: 1 })); q.position.set(-.4, y, 0); q.scale.set(.97, 1, 1.12); A.add(q); };
  /** Kelepak (lapel) di kanvas luaran: x diukur dari tepi bukaan. */
  const lapel = (k, w, lb, y1) => { for (const s of [0, 1]) { const x = s ? 1024 : 0, m = s ? -1 : 1; bidang(k, [[x, 0], [x + m * lb, 0], [x + m * lb * 1.12, 96], [x + m * lb * .74, 112], [x + m * lb * .98, 140], [x, y1]], w); garis(k, [[x + m * lb, 0], [x + m * lb * 1.12, 96], [x + m * lb * .74, 112], [x + m * lb * .98, 140], [x, y1]], 5, h(w, -.45)); } };
  const saku = (k, w, x0, y0, l, t) => { for (const m of [1, -1]) { const x = m > 0 ? x0 : 1024 - x0 - l; k.fillStyle = h(w, -.10); k.fillRect(x, y0, l, t); garis(k, [[x, y0], [x, y0 + t], [x + l, y0 + t], [x + l, y0]], 4, h(w, -.38)); k.fillStyle = h(w, -.22); k.fillRect(x - 3, y0 - 4, l + 6, 24); } };
  const lenganJaket = (w, f, s = .94) => ({ r: [5.6, 5.9, 6.0, 5.9, 5.6, 4.7], s, kendur: 1.8, f: (k, i) => { blok(k, w); for (const [x, y] of [[90, 210], [330, 236], [210, 280]]) garis(k, [[x, y], [x + 80, y + 18]], 7, h(w, -.16)); f?.(k, i); } });
  const K = {
    // Kai: jaket kerja biru berkerah dengan kancing, kemeja krem, celana gelap, bot cokelat, satu kantong alat di sabuk.
    kaiDlaga: (p) => { const br = p.w, tr = p.w3, cl = '#33353d', bt = '#5a3f2c'; return { tenun: { lengan: 'kepar', luar: 'kepar', badan: 'linen', celana: 'kepar' }, lembut: 1, otot: 0,
      badan: (k, P, G) => { P([[-180, 1], [180, 1], [180, 0], [-180, 0]], KREM); for (const s of [1, -1]) G([[s * 30, 1], [s * 5, .87]], 8, h(KREM, -.18)); G([[0, .87], [0, 0]], 5, h(KREM, -.26)); for (const y of [.76, .62, .48, .34]) G([[3, y], [4, y]], 8, '#8a6b4a'); },
      lengan: lenganJaket(br, (k) => { blok(k, h(br, -.20), 440, 72); bulat(k, 256, 476, 9, '#b9a078'); }),
      luar: { buka: [24, 26], h: [.985, -.06], l: 1.12, f: (k) => { blok(k, br); lipatK(k, br, 6, .06); saku(k, br, 130, 150, 110, 86); saku(k, br, 104, 352, 130, 100); for (const s of [0, 1]) { k.fillStyle = h(br, -.16); k.fillRect(s ? 1002 : 0, 0, 22, 512); for (const y of [90, 200, 310, 420]) bulat(k, s ? 1010 : 14, y, 7, '#b9a078'); } jahitan(k, [[0, 490], [1024, 490]], h(br, .35)); } },
      celana: { ...celana(cl, [6.0, 6.5, 6.2, 5.7, 5.8, 5.5, 4.5]), s: .96 },
      anggota: [{ pada: 'kaki', a: .82, b: .975, r: [6.3, 6.1, 5.6], f: (k) => { blok(k, bt); blok(k, h(bt, -.3), 0, 40); for (const y of [130, 240, 350]) garis(k, [[90, y], [190, y + 18]], 10, '#cdb78c'); } }],
      sabuk: { y: [3.8, .4], f: sabukKulit('#5a3b26'), kancing: '#b39a68' }, sepatu: bt,
      pasang: (A) => { kerah(A, tr, { t: 4.4 }); const kl = bahan('#6b4a30', { kasar: .65 }); A.add(kotak(6.4, 7.4, 3.2, kl, 2.5, -2.0, -14.4)); A.add(kotak(6.8, 2.4, 3.6, bahan('#4a3020', { kasar: .65 }), 2.5, 1.0, -14.4)); A.add(M(new T.CylinderGeometry(.7, .6, 4, 12), bahan('#a8642e', { kasar: .5 }), 4.2, 3.8, -14.4)); } }; },
    // Ayah: jaket kerja hijau berlengan gulung, kaus krem, celana cokelat, bot kulit.
    ayahDlaga: (p) => { const hj = p.w, tr = p.w3; return { tenun: { lengan: 'linen', luar: 'linen', badan: 'rajut', celana: 'kepar' }, lembut: 1, otot: 0, lengan: gulung(hj, .60), kulitLengan: 1, badan: kaus('#cfc3a8'),
      luar: { buka: [26, 34], h: [.99, -.10], l: 1.13, f: (k) => { blok(k, hj); lipatK(k, hj, 7, .07); saku(k, hj, 118, 150, 118, 92); saku(k, hj, 104, 356, 138, 110); for (const s of [0, 1]) { k.fillStyle = tr; k.fillRect(s ? 1000 : 0, 0, 24, 512); for (const y of [90, 200, 310, 420]) bulat(k, s ? 1012 : 12, y, 7, '#b9a878'); } jahitan(k, [[0, 492], [1024, 492]], h(hj, .40)); } },
      celana: celana('#4a3f36', [6.2, 6.8, 6.5, 5.9, 5.8, 5.4, 5.0]),
      sabuk: { y: [4.0, .4], f: sabukKulit('#4d3020'), kancing: '#b9b2a2' },
      anggota: [{ pada: 'kaki', a: .80, b: .975, r: [6.5, 6.3, 5.8], f: (k) => { blok(k, '#5a3b26'); blok(k, h('#5a3b26', -.3), 0, 46); for (const y of [130, 230, 330, 430]) garis(k, [[80, y], [190, y + 20]], 11, '#d8c49a'); } }], sepatu: '#5a3b26',
      pasang: (A) => kerah(A, tr, { t: 4.8 }) }; },
    // Darsa: baju kerja yang sama, tetapi kaki terbuka dengan sandal anyaman buatannya sendiri.
    darsaDlaga: (p) => { const { sepatu, anggota, ...a } = K.ayahDlaga(p); return { ...a, telanjangKaki: 'sandal', warnaSol: '#a8844c', tali: '#8a3428' }; },
    // Ibu: kardigan mawar tua yang pas badan, blus krem berpita, rok lebar selutut berlipit, stoking gelap, bot rendah.
    ibuDlaga: (p) => { const mr = p.w, rk = p.w2, em = '#d8b067', bt = '#5a3436'; return { tenun: { lengan: 'rajut', luar: 'rajut', badan: 'linen', rok: 'linen', celana: 'rajut' }, lembut: 1, otot: 0,
      lengan: { r: [5.5, 5.7, 5.3, 4.9, 4.8, 5.2], s: .90, kendur: 1.4, f: (k) => { blok(k, mr); for (let x = 0; x < 512; x += 16) { k.fillStyle = h(mr, x % 32 ? -.05 : .05); k.fillRect(x, 0, 8, 512); } blok(k, h(mr, -.16), 440, 34); blok(k, KREM, 474, 38); for (let x = 8; x < 512; x += 32) bulat(k, x, 474, 15, KREM); } },
      badan: (k, P, G) => { P([[-180, 1], [180, 1], [180, 0], [-180, 0]], KREM); for (const a of [-22, -14, 14, 22]) G([[a, 1], [a * .8, .55]], 4, h(KREM, -.14)); G([[0, 1], [0, 0]], 4, h(KREM, -.22)); for (const y of [.66, .54, .42, .30]) G([[3, y], [4, y]], 7, '#b98a72'); },
      luar: { buka: [25, 20], h: [.99, .02], l: 1.09, f: (k) => { blok(k, mr); for (let x = 0; x < 1024; x += 20) { k.fillStyle = h(mr, x % 40 ? -.05 : .05); k.fillRect(x, 0, 10, 512); } lipatK(k, mr, 4, .05); for (const s of [0, 1]) { k.fillStyle = h(mr, -.16); k.fillRect(s ? 996 : 0, 0, 28, 512); for (const y of [150, 240, 330, 420]) bulat(k, s ? 1010 : 14, y, 8, em); } } },
      rok: { p: 47, buka: 0, polos: 1, pinggang: .27, f: (k) => { blok(k, rk); for (let x = 0; x < 1024; x += 64) { const g = k.createLinearGradient(x, 0, x + 64, 0); g.addColorStop(0, h(rk, -.26)); g.addColorStop(.35, h(rk, .06)); g.addColorStop(1, h(rk, -.02)); k.fillStyle = g; k.fillRect(x, 0, 64, 512); } blok(k, h(rk, -.20), 440, 8); blok(k, KREM, 494, 18); for (let x = 16; x < 1024; x += 32) bulat(k, x, 494, 13, KREM); } },
      celana: { ...celana('#4a3a3e', [5.3, 5.7, 5.2, 4.4, 4.5, 4.0, 3.7]), s: .95 },
      anggota: [{ pada: 'kaki', a: .84, b: .975, r: [4.9, 4.7, 4.6], f: (k) => { blok(k, bt); blok(k, h(bt, .18), 0, 34); for (const y of [150, 260, 370]) garis(k, [[90, y], [186, y + 16]], 9, KREM); } }], sepatu: bt,
      pasang: (A) => { const kr = bahan(KREM, { kasar: .85, kain: 1, dua: 1 }), g = new T.CylinderGeometry(7.6, 11.4, 3.4, 60, 1, true, PI * .5 + .16, PI * 2 - .32), q = new T.Mesh(g, kr); q.position.set(-.2, 46.4, 0); q.scale.set(.98, 1, 1.12); A.add(q); const pt = bahan(rk, { kasar: .7, kain: 1 });
        for (const s of [1, -1]) { const l = M(new T.SphereGeometry(1.9, 16, 12), pt, 11.4, 43.6, s * 2.1, 0, 0, s * .1); l.scale.set(.5, .72, 1.15); A.add(l); A.add(M(new T.ConeGeometry(1.0, 5.4, 4), pt, 12.4, 40.4, s * 1.2, PI - s * .20, 0, .16)); } A.add(M(new T.SphereGeometry(.95, 12, 10), pt, 12.0, 43.6, 0)); } }; },
    // Kyui: mantel panjang merah tua berkelepak, kemeja gading, celana gelap, tas selempang berisi buku.
    kyuiDlaga: (p) => { const mr = p.w, tr = p.w3; return { tenun: { lengan: 'kepar', luar: 'kepar', badan: 'linen', rok: 'kepar', celana: 'linen' }, lembut: 1, otot: 0,
      lengan: lenganJaket(mr, (k) => { blok(k, h(mr, -.18), 404, 26); bulat(k, 256, 417, 10, '#2b2126'); }),
      badan: (k, P, G) => { P([[-180, 1], [180, 1], [180, 0], [-180, 0]], KREM); G([[0, 1], [0, 0]], 5, h(KREM, -.26)); for (const y of [.86, .72, .58, .44, .30]) G([[3, y], [4, y]], 7, h(KREM, -.45)); },
      luar: { buka: [22, 32], h: [.99, 0], l: 1.10, f: (k) => { blok(k, mr); lipatK(k, mr, 6, .06); lapel(k, h(mr, -.22), 110, 260); garis(k, [[512, 40], [512, 512]], 4, h(mr, -.28)); } },
      rok: { p: 60, buka: 34, polos: 1, iris: [[.5, .025, .30]], f: (k) => { blok(k, mr); lipatK(k, mr, 7, .10); for (const m of [1, -1]) { const x = m > 0 ? 130 : 744; k.fillStyle = h(mr, -.22); k.fillRect(x, 70, 150, 26); } jahitan(k, [[0, 490], [1024, 490]], h(mr, .3)); for (const x of [0, 1010]) { k.fillStyle = h(mr, -.22); k.fillRect(x, 0, 14, 512); } } },
      celana: { ...celana('#2a2c36', [5.5, 5.8, 5.5, 4.8, 4.8, 4.5, 4.2]), s: .95 }, sabuk: { y: [3.8, 1.0], f: sabukKulit('#1d1a1e'), kancing: '#aab2bc' }, sepatu: '#2b2628',
      pasang: (A) => { kerah(A, h(mr, -.22), { t: 5.0, buka: .7 }); taliTas(A, '#4a3426'); A.add(kotak(11, 10, 4.2, bahan('#4a3426', { kasar: .6 }), -1.5, 2.6, -17.4)); A.add(kotak(11.4, 5.2, 4.7, bahan('#38261b', { kasar: .6 }), -1.5, 5.4, -17.4)); A.add(kotak(1.6, 2, 5.2, logam('#b9b2a2'), -1.5, 3.0, -17.4)); } }; },
  };
  return K;
};
