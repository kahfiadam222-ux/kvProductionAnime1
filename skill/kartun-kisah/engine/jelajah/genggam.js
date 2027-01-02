// Tangan hidup di dunia drone: jari membungkus gagang sesuai tebal dan miringnya, benda duduk tepat di telapak, dan tangan kosong lemas mengikuti gerak serta keadaan.
// Hanya dipakai keluarga dan warga di dunia drone. Petarung studio tetap memakai pose TANGAN apa adanya.
import * as T from '../lib/three.module.js';
import { campur, jepit } from '../petarung.js';
import { TANGAN, JARI, uraiJari, arahBebas } from '../tangan3d.js';
const { sin, cos, PI, max, min, abs, hypot, tanh } = Math, D = PI / 180, V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), halus = (a, b, x) => { const t = jepit((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const kurang = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], titikL = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], keGaris = (p, o, g) => { const v = kurang(p, o), k = titikL(v, g); return hypot(v[0] - g[0] * k, v[1] - g[1] * k, v[2] - g[2] * k); };
const ruas = (a, b, p) => { const u = kurang(b, a), v = kurang(p, a), k = jepit(titikL(u, v) / titikL(u, u)); return hypot(v[0] - u[0] * k, v[1] - u[1] * k, v[2] - u[2] * k); };

// ---------- GENGGAMAN PAS ----------
/** Pusat gagang berjari-jari r di ruang tangan: menempel di telapak, makin tebal makin jauh. */
export const titikGagang = (r) => V(4.9 + .10 * r, 0, -(1.22 + r));
const SUDUT = [55, 70, 90, 110, 125], KOTAK = new Map();
const cari = (r, ps) => { const c = titikGagang(r), o = [c.x, 0, c.z], g = [cos(ps), sin(ps), 0], q = [], tulang = [];
  // tiap jari: dua sudut dicari supaya ketiga ruasnya menyentuh kulit gagang tanpa menembusnya
  for (let f = 0; f < 4; f++) { const [x, y, z, pj, rf] = JARI[f], rj = rf * .78, sb0 = [2, 0, -1, -3][f]; let baik = 1e9, bA = 0, bB = 0, bP; for (let a = -8; a <= 98; a += 3) for (let b = 4; b <= 112; b += 4) { const sb = sb0 * D * (1 - .8 * halus(30, 80, a)), h = (t) => [cos(t) * cos(sb), cos(t) * sin(sb), -sin(t)], A = [h(a * D), h((a + b) * D), h((a + b * 1.68) * D)], L = [pj * .45, pj * .30, pj * .25 + .3]; let p = [x, y, z], e = 0; const P = [p]; for (let s = 0; s < 3; s++) { for (const u of s ? [.35, .7, 1] : [.55, 1]) { const d = keGaris([p[0] + A[s][0] * L[s] * u, p[1] + A[s][1] * L[s] * u, p[2] + A[s][2] * L[s] * u], o, g) - r - rj; e += (d < 0 ? 9 : s === 2 ? 1.3 : .8) * d * d; } p = [p[0] + A[s][0] * L[s], p[1] + A[s][1] * L[s], p[2] + A[s][2] * L[s]]; P.push(p); } if (P[3][2] > -.9 && P[3][0] < 5.6) e += (P[3][2] + .9) ** 2 * 6; /* ujung jari tidak masuk ke telapak */ if (e < baik) { baik = e; bA = a; bB = b; bP = P; } } q.push(bA, bB, sb0); tulang.push([bP, rj]); }
  // jempol: melingkar dari sisi lain, menumpang di atas telunjuk dan jari tengah
  let baik = 1e9, bT; for (let bk = 14; bk <= 74; bk += 6) for (let sl = 10; sl <= 100; sl += 6) for (let tk = 0; tk <= 72; tk += 8) { const B = bk * D, S = sl * D, d0 = V(cos(B), sin(B) * cos(S), -sin(B) * sin(S)), n = V(.55, -.9, -.12 - .5 * sin(S)), b = n.sub(d0.clone().multiplyScalar(n.dot(d0))).normalize(), h = (t) => d0.clone().multiplyScalar(cos(t)).addScaledVector(b, sin(t)).toArray(), A = [h(0), h(tk * D * .7), h(tk * D * 1.5)], L = [2.7, 2.2, 2.0], rj = .92; let p = [1.3, 1.9, -.75], e = 0; for (let s = 0; s < 3; s++) { for (const u of [.5, 1]) { const w = [p[0] + A[s][0] * L[s] * u, p[1] + A[s][1] * L[s] * u, p[2] + A[s][2] * L[s] * u], d = keGaris(w, o, g) - r - rj; e += (d < 0 ? 8 : s ? .7 : .1) * d * d; if (s) for (const [P, rf] of tulang.slice(0, 3)) for (let k = 0; k < 3; k++) { const j = ruas(P[k], P[k + 1], w) - rf - rj; if (j < 0) e += 7 * j * j; } if (s === 2 && u === 1) e += .10 * (w[1] - .9) ** 2; } p = [p[0] + A[s][0] * L[s], p[1] + A[s][1] * L[s], p[2] + A[s][2] * L[s]]; } if (e < baik) { baik = e; bT = [bk, sl, tk]; } }
  return [...q, ...bT, 0, 0, 0]; };
/** 18 angka pose untuk gagang setebal r (satuan tangan) yang melintang pada sudut ps (radian) dari arah jari. */
export function genggamPas(r, ps) { const kr = Math.round(jepit(r, .4, 4.5) * 5) / 5, a = jepit(ps / D, SUDUT[0], SUDUT.at(-1)), ambil = (s) => { const k = kr + '|' + s; if (!KOTAK.has(k)) KOTAK.set(k, cari(kr, s * D)); return KOTAK.get(k); }; let i = 0; while (i < SUDUT.length - 2 && a > SUDUT[i + 1]) i++; const A = ambil(SUDUT[i]), B = ambil(SUDUT[i + 1]), k = (a - SUDUT[i]) / (SUDUT[i + 1] - SUDUT[i]); return A.map((v, j) => campur(v, B[j], k)); }

// ---------- KEADAAN TANGAN KOSONG ----------
const J = (j, p, a) => [...j.flat(), ...p, ...a];
const GANTUNG = J([[17, 24, 4], [25, 31, 1], [32, 37, -2], [39, 42, -6]], [30, 36, 16], [-6, -5, 0]), CERITA = J([[8, 17, 7], [16, 24, 2], [25, 31, -3], [34, 37, -9]], [50, 22, 8], [34, 14, 0]), ATAS = J([[4, 12, 9], [9, 17, 2], [15, 23, -5], [22, 28, -12]], [56, 18, 8], [6, 16, 0]);
const TEBAL = { w_cangkul: 1.7, w_palu: 1.8, w_godam: 1.9, w_beliung: 1.8, w_sapu: 1.4, w_aduk: 1.6, w_pancing: 1, w_sabit: 1.7, w_gergaji: 2.6, w_kapak: 1.8, w_pahat: 1.8, w_pedang: 1.6, w_katana: 1.6, w_obor: 1.8, w_lentera: 1.3, w_kipasT: 1, w_pipa: 1.4, w_dayung: 1.7, w_wayang: .9, w_kain: .8, w_surat: .7 };
const santainya = (n) => n === undefined || n === null || n === 'lemas' ? 1 : typeof n === 'object' && !Array.isArray(n) ? campur(santainya(n.a), santainya(n.b), n.k) : 0;
/** Pegangan benda yang dibawa: titik, arah gagang, dan tebalnya di ruang tokoh (cm; x depan, y atas, z kanan). */
export const PEGANGAN = {
  /** Setangkai bunga: tangkai tegak agak condong ke depan, di tangan yang dipilih. */
  bunga: (b, i, R, st, t, P) => i === (b.tangan === 'kiri' ? 0 : 1) ? { p: P, G: V(.34, .94, 0).applyAxisAngle(V(0, 0, 1), b.layu ? -1.15 * halus(b.layu, b.layu + .35, t) : 0), r: .85 * (b.s ?? 1) } : null,
  /** Gulungan: kedua tangan memegang ujung bawah tongkatnya, kertasnya bebas terbentang. */
  gulungan: (b, i, R, st) => { const w = (b.isi?.w ?? .34) * 50 * (b.s ?? 1), l = (b.isi?.l ?? .26) * 100 * (b.s ?? 1), c = V((R.tl[0] + R.tr[0]) / 2, (R.tl[1] + R.tr[1]) / 2, 0), G = V(-.26, .966, 0); return { p: c.clone().add(V(0, 0, (i ? 1 : -1) * w)), G, r: 1.7, pusat: c.addScaledVector(G, l * .5 + 5.5) }; },
  /** Karung dipeluk dari dua sisi, telapak menopang agak ke bawah. */
  karung: (b, i, R) => { const s = i ? 1 : -1, k = b.s ?? .8, c = V((R.tl[0] + R.tr[0]) / 2 + 4, (R.tl[1] + R.tr[1]) / 2, 0), D1 = V(-.10, -.42, s * .9).normalize(); return { telapak: 1, p: c.clone().add(V(-1, -3, s * (16.4 * k + 1.7))), X: V(.93, .20, -s * .10).normalize(), D: D1, pusat: c.add(V(0, -22 * k, 0)) }; },
  /** Roti sepotong dan kunci pas: digenggam satu tangan. */
  rotiGenggam: (b, i, R, st, t, P) => i === (b.tangan === 'kiri' ? 0 : 1) ? { p: P, G: V(.45, .55, .70).normalize(), r: 3.4 * (b.s ?? 1) } : null,
  kunciPas: (b, i, R, st, t, P) => i === (b.tangan === 'kiri' ? 0 : 1) ? { p: P, G: V(.72, .69, 0), r: 1.1 * (b.s ?? 1) } : null,
  /** Gagang pedang di sarung pinggang kiri (Kenshin); tangan ikut keluar sejauh st.cabut cm. */
  gagangSarung: (b, i, R, st) => { const s = st.cabut || 0; return i ? { p: V(R.H[0] - 4 + .778 * s, R.H[1] + .6 + .565 * s, -18.3 + .275 * s), G: V(.778, .565, .275).normalize().multiplyScalar(-1), r: 1.7 } : null; },
  /** Tang api: menjepit besi membara di landasan. */
  tangApi: (b, i, R, st, t, P) => i === (b.tangan === 'kiri' ? 0 : 1) ? { p: P, G: V(...(b.ke || [.86, -.08, .50])).normalize(), r: 1.3 } : null,
  koin: (b, i, R, st, t, P) => i === (b.tangan === 'kiri' ? 0 : 1) ? { p: P, G: V(0, 0, 1), r: .9 } : null,
  obor: (b, i, R, st, t, P) => i === (b.tangan === 'kiri' ? 0 : 1) ? { p: P, G: V(.16, .987, 0), r: 3 * (b.s ?? 1) } : null,
};
/** Pekerjaan yang tangannya memegang benda dunia. */
const KERJA_PEGANG = {
  pikul: (i) => i ? { p: V(27, 143, 13), G: V(1, 0, 0), r: 2.2 } : null,
  /** tarik: berdiri di antara dua gagang samping gerobak beratap (pasangkan dengan benda gerobak maju -1.08, samping .0375, s .75, arah 180); badan besar ikut dihitung. */
  gerobak: (i, o, z = 1) => o.tarik ? { p: V(12 / z, (o.tarik.y ?? 103) / z, (i ? 1 : -1) * (o.tarik.z ?? 36.5) / z), G: V(.983, .182, 0), r: 2.8, lurus: 1 } : ({ p: V(((o.gagang ?? 2.12) - 1.72) * 100, 82, (i ? 1 : -1) * 15), G: V(0, 0, i ? -1 : 1), r: 2.3 }),
};
/** Pengatur tangan satu tokoh, dipasang ke Tubuh3D sebagai p.tanganHidup. */
export function tanganHidup(w, o, benih = 1) { const L = [].concat(o.pegang || []), rd = (k) => { const x = sin(benih * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); }, alat = w.p.d.senjata, rAlat = TEBAL[alat] ?? 1.7, ada = (b, t) => t >= (b.dari ?? -1) && t <= (b.sampai ?? 1e9);
  const H = { laju: [V(), V()], tebal: [1.7, 1.7],
    /** Dipanggil sebelum atur3: mencatat laju tiap tangan terhadap kepala, supaya pergelangan tertinggal sedikit di belakang gerak lengan. */
    siapkan(t, st) { const p = w.p, d = .07, A = p.rangka(st), B = p.rangka(w.st(t - d)); for (const i of [0, 1]) { const n = i ? 'tr' : 'tl'; H.laju[i].set((A[n][0] - A.kep[0] - B[n][0] + B.kep[0]) / d, (A[n][1] - A.kep[1] - B[n][1] + B.kep[1]) / d, 0); } if (o.kerja === 'cangkul' && !o.laku) { st.zr = 21; st.zl = 17; } /* gagang lewat di samping badan, tidak menembus baju */ if (o.kerja === 'pikul' && !o.laku) { const s = sin(t * 6 + benih); st.tl = [3 + 11 * s, 80 + 2 * abs(s)]; } },
    pegangan(i, R, st, t, P) { for (const b of L) if (PEGANGAN[b.jenis]) { const m = min(halus(b.dari ?? -9, (b.dari ?? -9) + .12, t), 1 - halus((b.sampai ?? 1e9) - .02, (b.sampai ?? 1e9) + .16, t)); if (m <= 0) continue; const q = PEGANGAN[b.jenis](b, i, R, st, t, P.clone()); if (q) return { ...q, w: m }; } const k = o.tarik && t < (o.tarik.sampai ?? 1e9) ? KERJA_PEGANG.gerobak(i, o, w.p.z || 1) /* o.tarik: tangan tetap di gagang walaupun tokohnya memakai laku; sampai = detik dilepas */ : !o.laku && KERJA_PEGANG[o.kerja]?.(i, o, w.p.z || 1); return k ? { ...k, w: 1 } : null; },
    /** Tebal gagang di tangan i, satuan tangan. */
    r: (PG, z) => (PG?.r ?? rAlat) / z,
    titik: (PG, z) => titikGagang((PG?.r ?? rAlat) / z),
    /** Tangan bebas: bentuknya mengikuti letak tangan dan suasana hati, lalu bernapas dan tertinggal oleh gerak. */
    bebas(i, q, nm, S, B, E, R, st, t) { const s = i ? 1 : -1, sn = santainya(nm); let Q = q; if (sn > 0) { const tg = B.y - S.y, gt = halus(-24, -36, tg), at = halus(-4, 12, tg); let K = uraiJari({ a: uraiJari({ a: CERITA, b: GANTUNG, k: gt }), b: ATAS, k: at }); const tegang = halus(.55, 1, st.alis ?? 0) * (1 - at) * .42, riang = halus(-.25, -.7, st.alis ?? 0) * .45; K = uraiJari({ a: uraiJari({ a: K, b: 'kepal', k: tegang }), b: 'kembang', k: riang * (1 - gt * .6) }); Q = uraiJari({ a: q, b: K, k: sn }); }
      const a = B.clone().sub(E).normalize(), F = arahBebas(a, s, Q), vD = H.laju[i].dot(F.D), seret = 26 * tanh(vD * .15 / 26), n = (k, f) => sin(t * f + rd(k + i * 20) * 6.283), kn = .45 + .55 * sn; Q = [...Q]; for (let f = 0; f < 4; f++) { const g = n(f, 1.1 + .22 * f) * 2.6 + n(f + 5, .53 + .1 * f) * 3.2, lb = .6 + .22 * f; Q[f * 3] += (g + seret * .36 * lb) * kn + (rd(f + 9 + i * 7) - .5) * 5 * sn; Q[f * 3 + 1] += (g * .7 + seret * .26 * lb) * kn; } Q[12] += n(11, .8) * 2.4 * kn; Q[14] += n(12, .9) * 2.6 * kn; Q[15] += n(13, .61) * 3 * kn; Q[16] += (n(14, .87) * 2.4 - seret) * kn; Q[17] += n(15, .7) * 1.8 * kn; return Q; },
    /** Bentuk jari akhir: campuran pose bebas dan genggaman yang pas dengan gagangnya. */
    jari: (q, k, r, ps) => k > 0 ? uraiJari({ a: q, b: genggamPas(r, ps), k }) : q };
  return H; }
void TANGAN; void max;
