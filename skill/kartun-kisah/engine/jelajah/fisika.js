/** Lapisan gerak fisik untuk semua tokoh di dunia 3D. Aktif otomatis; matikan per bidikan dengan `fisika: 0`.
 *  Semuanya fungsi waktu (tanpa keadaan tersimpan), jadi bingkai yang sama selalu digambar sama oleh pekerja mana pun.
 *  Daftar dan cara pakai: references/gerak-fisik.md. Satuan pose: cm, +x = depan tokoh; posisi dunia: meter. */
const { sin, cos, atan, atan2, abs, min, max, hypot, exp, PI } = Math;
const jepit = (x, a, b) => max(a, min(b, x)), halus = (a, b, x) => { const t = jepit((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const KAKI = ['kl', 'kr'], TANGAN = ['tl', 'tr'], DT = 1 / 48;
const geser = (st, n, dx, dy = 0) => { st[n] = [st[n][0] + dx, st[n][1] + dy, ...st[n].slice(2)]; };

/** S.benturan [[t, penyerang, korban, kuat = 1, jarak m]] menjadi: motion warping pada penyerang, reaksi pada korban, guncangan kamera (yang juga memicu hit stop). */
export function siapkanFisika(S) {
  if (!S.benturan?.length || S.fisika === 0) return S;
  const B = { ...S, guncang: [...(S.guncang || [])], henti: S.henti && [...S.henti], aktor: (S.aktor || []).map((o) => ({ ...o, kena: [...(o.kena || [])], sasaran: [...(o.sasaran || [])] })) };
  const cari = (n) => { const o = B.aktor.find((q) => q.nama === n || q.tokoh === n); if (!o) throw new Error('benturan: tokoh tidak ada: ' + n); return o; };
  for (const [t, a, b, kuat = 1, jarak = .72] of S.benturan) { cari(a).sasaran.push([t, b, jarak]); cari(b).kena.push([t, kuat, a]); B.guncang.push([t, .22 + .06 * kuat, min(.1, .045 + .025 * kuat)]); B.henti?.push([t, kuat >= 1.5 ? 4 : 3]); }
  return B;
}

/** Tinggi lompatan dengan hang time: waktu melambat di puncak, lebih cepat saat naik dan turun. Q = fungsi tinggi asli (m). */
export const gantung = (Q, t, k = .45) => {
  if (!(Q(t) > .02)) return Q(t);
  let a = t, b = t; while (a > t - 2 && Q(a - DT) > .02) a -= DT; while (b < t + 2 && Q(b + DT) > .02) b += DT;
  a -= DT; b += DT; const d = b - a, u = (t - a) / d;
  return d < .2 || d > 2.4 ? Q(t) : Q(a + d * (u + k * sin(2 * PI * u) / (2 * PI)));
};

/** Pasang motion warping, collision, dan hang time pada semua tokoh (dipanggil sekali sesudah semua tokoh ada). */
export function pasangFisika(W, S, D) {
  if (S.fisika === 0) return;
  const asli = W.map((w) => w.letak), nama = (n) => W.findIndex((w) => w.o.nama === n || w.o.tokoh === n);
  const ada = (w, t) => !(t < (w.o.muncul ?? -1) || t > (w.o.hilang ?? 1e9));
  // motion warping: sekitar detik serangan, jarak ke sasaran ditarik tepat ke jarak jangkauan
  const lengkung = asli.map((letak, i) => { const L = W[i].o.sasaran; if (!L?.length) return letak; return (t) => { const p = letak(t); let [x, z, a] = p; for (const [T, n, jarak = .72] of L) { const k = halus(T - .35, T - .02, t) * (1 - halus(T + .3, T + .8, t)); if (k <= 0) continue; const j = nama(n); if (j < 0) continue; const [ax, az] = letak(T), [bx, bz] = asli[j](T), d = hypot(bx - ax, bz - az); if (d < 1e-3) continue; const g = jepit(d - jarak, -.5, .8) / d; x += (bx - ax) * g * k; z += (bz - az) * g * k; } return [x, z, a]; }; });
  // collision: dua badan tidak boleh menempati tempat yang sama; yang sedang bergerak yang menghindar
  const padat = (w) => w.o.tabrak !== 0 && !w.o.tarik && w.o.kerja !== 'gerobak' && !w.SL;
  const laju = (i, t) => { const [a, b] = lengkung[i](t - .12), [c, d] = lengkung[i](t + .12); return hypot(c - a, d - b) / .24; };
  W.forEach((w, i) => {
    w.letak = (t) => {
      let [x, z, a] = lengkung[i](t); if (!padat(w)) return [x, z, a];
      for (let j = 0; j < W.length; j++) { const u = W[j]; if (j === i || !padat(u) || !ada(u, t) || abs((w.o.y ?? 0) - (u.o.y ?? 0)) > .8 || abs((w.o.naik || 0) - (u.o.naik || 0)) > .8) continue; const [bx, bz] = lengkung[j](t), dx = x - bx, dz = z - bz, d = hypot(dx, dz), r = w.o.radius ?? u.o.radius ?? .46; if (d >= r) continue; const vi = laju(i, t), vj = laju(j, t), bagi = jepit(.5 + (vi - vj) * 2, 0, 1), s = (r - d) * bagi; if (d > 1e-3) { x += dx / d * s; z += dz / d * s; } else x += (i < j ? -s : s); }
      for (const [bx, bz, r] of S.halangan || []) { const dx = x - bx, dz = z - bz, d = hypot(dx, dz); if (d < r + .2 && d > 1e-3) { x = bx + dx / d * (r + .2); z = bz + dz / d * (r + .2); } }
      return [x, z, a];
    };
    if (w.Q?.y && w.o.gantung !== 0) { const Q = w.Q.y; w.Q = { ...w.Q, y: (t) => gantung(Q, t, w.o.gantung ?? .45) }; }
  });
}

/** Foot planting / foot locking: selama telapak menapak, titiknya di tanah tetap; badan yang maju. */
function kunciKaki(st, w, o, tq, tl) {
  const z = (w.p.z || 1), s = (t) => w.x(t) * 100 / z, c = cos(w.letak(tl)[2] - w.arahJalan(tl));
  if (!Number.isFinite(c) || abs(s(tq) - s(tq - .15)) + abs(s(tl) - s(tq)) < .4) return; // diam: tidak ada yang perlu dikunci
  for (const k of KAKI) {
    const y = st[k][1]; if (y > 12) continue;
    let akhir = tq; if (y >= 1.5) { while (akhir > tq - .1 && w.st(akhir)[k][1] >= 1.5) akhir -= DT; if (w.st(akhir)[k][1] >= 1.5) continue; }
    let awal = akhir; while (awal > akhir - 1.2 && awal - DT >= 0 && w.st(awal - DT)[k][1] < 1.5) awal -= DT;
    const diAkhir = akhir === tq ? s(tl) : s(akhir), kunci = w.st(awal)[k][0] - (diAkhir - s(awal)) * c, beda = jepit(kunci - w.st(akhir)[k][0], -18, 18);
    geser(st, k, beda * (akhir === tq ? 1 : 1 - halus(0, .1, tq - akhir))); // dilepas pelan saat kaki terangkat
  }
}

/** Counter rotation, overlapping action, dan additive lean saat bergerak. */
function badanBergerak(st, w, o, t) {
  const h = .12, P = [t - h, t, t + h].map((q) => w.letak(q)), a = P[1][2], maju = (p, q) => ((q[0] - p[0]) * sin(a) + (q[1] - p[1]) * cos(a));
  const v0 = maju(P[0], P[1]) / h, v1 = maju(P[1], P[2]) / h, v = (v0 + v1) / 2; if (abs(v) > 9 || (abs(v0) < .15 && abs(v1) < .15)) return 0;
  const pegang = o.tarik || o.pegang || st.dua, k = halus(.15, .8, abs(v));
  st.pd = (st.pd || 0) + jepit((st.kl[0] - st.kr[0]) * .0036, -.16, .16) * k * (pegang ? .3 : 1); // bahu berputar berlawanan dengan pinggul
  if (!pegang && !o.laku) { const lalu = w.st(t - .06); for (const n of TANGAN) st[n] = [st[n][0] + (lalu[n][0] - st[n][0]) * .7 * k, st[n][1] + (lalu[n][1] - st[n][1]) * .7 * k, ...st[n].slice(2)]; } // tangan menyusul badan
  if (!o.tarik) { const c = jepit((v1 - v0) / h * .012, -.11, .13) + max(0, v - 1.8) * .02; st.cd += jepit(c, -.12, .18); st.kp = (st.kp || 0) - c * .35; } // condong saat mulai, menahan saat berhenti
  let belok = P[2][2] - P[0][2]; belok = atan2(sin(belok), cos(belok)) / (2 * h); return jepit(-belok * v * .035, -.12, .12); // miring saat menikung
}

const terbang = (w, t) => (w.Q?.y(t) || 0) > .06 || min(w.st(t).kl[1], w.st(t).kr[1]) > 9;
/** Keseimbangan: titik berat (pinggul, dada, kepala) tetap di atas tumpuan kedua kaki. Yang bergeser badannya, telapak tetap di tempat.
 *  Dilewati saat melayang, berlari, duduk atau rebah. */
export function seimbangkan(st, laju = 0) {
  if (st.hy < 50 || min(st.kl[1], st.kr[1]) > 4) return; // rebah atau melayang
  const kaki = [st.kl, st.kr].filter((k) => k[1] < 8).map((k) => k[0]), lo = min(...kaki) - 6, hi = max(...kaki) + 6;
  const berat = st.hx + 27 * sin(st.cd) + 5 * sin(st.cd + (st.kp || 0)), lebih = berat > hi ? berat - hi : berat < lo ? berat - lo : 0;
  const d = jepit(lebih, -20, 20) * (1 - halus(.9, 2.2, abs(laju))); if (abs(d) < .01) return;
  st.hx -= d; for (const n of TANGAN) geser(st, n, -d);
}

/** Landing recovery: sesudah melayang, lutut menyerap lalu badan bangkit. */
function mendarat(st, w, t) {
  if (terbang(w, t)) return;
  let T = null; for (let u = DT; u <= .5; u += DT) if (terbang(w, t - u)) { T = t - u + DT; break; }
  if (T === null) return;
  let tinggi = 0; for (let u = 0; u < .8 && terbang(w, T - DT - u); u += DT * 2) { const q = T - DT - u, s = w.st(q); tinggi = max(tinggi, (w.Q?.y(q) || 0) * 100, min(s.kl[1], s.kr[1])); }
  const dalam = jepit(3 + tinggi * .13, 3, 16), u = (t - T) / .11, e = dalam * u * exp(1 - u);
  st.hy -= e; st.cd += e * .009; st.kp = (st.kp || 0) - e * .006; for (const n of TANGAN) if (!st.dua) geser(st, n, e * .3, -e * .7);
}

/** Impact reaction dengan active ragdoll: badan lemas terdorong seperti pegas, lalu otot menariknya kembali ke pose. */
function terpukul(st, w, o, t, W) {
  for (const [T, kuat = 1, dari] of o.kena || []) {
    const u = t - T; if (u < 0 || u > 1.4) continue;
    let arah = 1; const p = dari && W.find((q) => q.o.nama === dari || q.o.tokoh === dari); if (p) { const [x, z, a] = w.letak(T), [px, pz] = p.letak(T); arah = (px - x) * sin(a) + (pz - z) * cos(a) >= 0 ? 1 : -1; } // +1: dipukul dari depan
    const pegas = (d) => { const v = u - d; return v <= 0 ? 0 : exp(-4.2 * v) * sin(10 * v) * 1.6; }, dorong = (1 - exp(-16 * u)) * exp(-2.4 * u) * (1 - halus(1.1, 1.4, u)), k = kuat * arah;
    st.cd -= .30 * k * (pegas(0) * .5 + dorong); st.kp = (st.kp || 0) + .42 * k * pegas(.04); st.hx -= 11 * k * dorong; st.hy -= 5 * kuat * dorong; st.pd = (st.pd || 0) + .22 * k * pegas(.02);
    for (const [i, n] of TANGAN.entries()) geser(st, n, -16 * k * pegas(.05 + i * .025) - 8 * k * dorong, 13 * kuat * pegas(.07 + i * .03));
    if (kuat >= 1.3) { const langkah = halus(.06, .22, u) * (1 - halus(.9, 1.3, u)), n = arah > 0 ? 'kl' : 'kr'; geser(st, n, -15 * arah * langkah, 9 * sin(PI * jepit((u - .06) / .16, 0, 1))); } // satu langkah menahan jatuh
    st.mata = min(st.mata ?? 1, 1 - .7 * dorong); st.mulut = max(st.mulut || 0, .8 * dorong); st.alis = (st.alis || 0) - .5 * dorong;
  }
}

/** Inertialization: bila pose melompat (pergantian gerak), selisihnya diredam halus, bukan muncul seketika. */
function lembamkan(st, w, t) {
  let lalu = st, q = t;
  for (let i = 0; i < 9 && q - DT >= 0; i++) {
    const p = w.st(q - DT), s = q === t ? st : lalu, besar = max(...[...KAKI, ...TANGAN].map((n) => hypot(s[n][0] - p[n][0], s[n][1] - p[n][1])), hypot(s.hx - p.hx, s.hy - p.hy));
    if (besar > 34) { const k = 1 - halus(0, .2, t - q + DT); for (const n of [...KAKI, ...TANGAN]) geser(st, n, (p[n][0] - s[n][0]) * k, (p[n][1] - s[n][1]) * k); st.hx += (p.hx - s.hx) * k; st.hy += (p.hy - s.hy) * k; st.cd += (p.cd - s.cd) * k; return; }
    lalu = p; q -= DT;
  }
}

/** Surface normal: telapak mengikuti kemiringan permukaan dan badan menyesuaikan. Anak tangga dan tepi (beda tinggi besar) dilewati. */
function ikutTanah(st, w, o, D, tl) {
  if (!D || o.y !== undefined || o.naik || (w.Q?.y(tl) || 0) > .02) return;
  const [x, z, a] = w.letak(tl), h0 = D.pijak(x, z), skala = (w.p.z || 1) / 100, di = (f) => D.pijak(x + sin(a) * f, z + cos(a) * f) - h0;
  for (const k of KAKI) { const d = di(st[k][0] * skala); if (abs(d) < .18) geser(st, k, 0, jepit(d / skala, -14, 14)); }
  const d = di(.25) - di(-.25); if (abs(d) < .3) st.cd += jepit(atan(d / .5), -.4, .4) * .3;
}

/** Semua lapisan pose untuk satu tokoh pada waktu pose tq dan waktu badan tl. Mengubah st dan mengembalikan kemiringan badan (rad) saat menikung. */
export function lapisFisik(st, w, o, tq, tl, { D, W, t, nyata = tq }) {
  if (o.fisika === 0) return 0;
  st.kl = [...st.kl]; st.kr = [...st.kr]; st.tl = [...st.tl]; st.tr = [...st.tr];
  lembamkan(st, w, tq);
  kunciKaki(st, w, o, tq, tl);
  const miring = badanBergerak(st, w, o, t);
  mendarat(st, w, tq);
  if (!o.tarik && o.kerja !== 'gerobak' && o.seimbang !== 0) { const [x0, z0] = w.letak(t - .1), [x1, z1] = w.letak(t + .1); seimbangkan(st, hypot(x1 - x0, z1 - z0) / .2); } // sebelum reaksi pukulan: terhuyung memang boleh
  terpukul(st, w, o, nyata, W); // waktu asli: pose yang ditahan gaya anime tetap bereaksi
  ikutTanah(st, w, o, D, tl);
  return miring;
}

/** Surface normal untuk momen khusus (lari di dinding, bertarung di atap curam): o.permukaan = [[t0, t1, [nx, ny, nz]]]. Mengembalikan normal dan bobotnya. */
export function normalPermukaan(o, t) {
  for (const [t0, t1, n] of o.permukaan || []) { const k = halus(t0 - .18, t0 + .06, t) * (1 - halus(t1 - .06, t1 + .18, t)); if (k > 0) { const l = hypot(...n) || 1; return [n.map((v) => v / l), k]; } }
  return null;
}
