// Proporsi tubuh tiap tokoh. t tinggi seluruh badan, kp ukuran kepala, l lebar bahu, d tebal badan, lg tebal lengan, kk tebal kaki,
// pg pinggang (kurang dari 0 ramping, lebih dari 0 berisi), dd bidang dada, ot lekuk otot, sp bayangan otot pada baju/kulit, tg ukuran tangan.
const B = { t: 1, kp: 1, l: 1, d: 1, lg: 1, kk: 1, pg: 0, dd: 0, ot: 1, sp: 1, tg: 1 };
export const PROPORSI = {
  // tinggi kurus
  dalang: { t: 1.04, kp: 0.86, l: 0.93, d: 0.98, lg: 0.84, kk: 1.05, pg: -.11, dd: .02, ot: .6, fg: 1.38 },
  upas: { t: 1.09, kp: 0.83, l: 0.88, d: 0.84, lg: 0.82, kk: 0.83, pg: -.02, ot: .6 },
  liuk: { t: 1.06, kp: 0.84, l: 0.89, d: .92, lg: .84, kk: .92, pg: -.05, ot: .8 },
  // sangat sixpack
  rimba: { t: 1.05, kp: 0.84, l: 1.15, d: 1.03, lg: 1.18, kk: 1.08, pg: -0.09, dd: 0.11, ot: 1.5, sp: 1.6, tg: 1.12 },
  baja: { t: 1.07, kp: 0.84, l: 1.18, d: 1.06, lg: 1.2, kk: 1.1, pg: -0.07, dd: 0.11, ot: 1.5, sp: 1.6, tg: 1.12 },
  bara: { t: 1.01, kp: .88, l: 1.09, d: 1, lg: 1.1, kk: 1.02, pg: -.07, dd: .06, ot: 1.4, sp: 1.5 },
  // bodygoals: bahu dan pinggul seimbang, pinggang ramping
  guntur: { t: 1.02, kp: .87, l: 1.07, d: .97, lg: 1.0, kk: 1, pg: -.07, dd: .05, ot: 1.2, sp: 1.2 },
  salju: { t: 1, kp: .88, l: .94, d: .98, lg: .88, kk: 1.03, pg: -.10, dd: .02, ot: 1.1 },
  surya: { t: 1.02, kp: .87, l: .97, d: .98, lg: .92, kk: 1.04, pg: -.10, dd: .03, ot: 1.2 },
  kawah: { t: 1.03, kp: .87, l: 1.03, d: 1, lg: 1.0, kk: 1.08, pg: -.09, dd: .04, ot: 1.4, sp: 1.4 },
  // sedikit berisi, tetap kencang
  wira: { t: 1.09, kp: 0.87, l: 1.18, d: 1.2, lg: 1.22, kk: 1.18, pg: 0.13, dd: .03, ot: .8, tg: 1.12 },
  tirta: { t: 1.06, kp: .84, l: .92, d: .84, lg: .82, kk: .86, pg: -.07, dd: .01, ot: .6 },
  // agak pendek
  bayu: { t: 0.93, kp: 0.91, l: .91, d: .95, lg: .88, kk: 1.02, pg: -.09, dd: .02, ot: 1.1 },
  malam: { t: 0.9, kp: 0.93, l: .90, d: .93, lg: .84, kk: .94, pg: -.06, ot: .7 },
  mira: { t: 0.91, kp: 0.92, l: .92, d: .96, lg: .88, kk: 1, pg: -.07, ot: .9 },
  gema: { t: .98, kp: .89, l: .92, d: .92, lg: .86, kk: .94, pg: -.07, ot: .9 },
};
// warga: kepala sedikit lebih kecil, lebar badan berselang-seling menurut nomor
const warga = (n) => ({ kp: .90, l: [1, .93, 1.06, .97][n % 4], d: [1, .94, 1.07, .98][n % 4], pg: [0, -.03, .06, -.02][n % 4], lg: [1, .92, 1.06, .96][n % 4], kk: [1, .94, 1.05, .98][n % 4] });
const UMUM = { kp: .90 };
// wanita dewasa: ph paha berisi yang mengecil ke lutut, bd dada; ukuran manusia pada umumnya, tidak dilebihkan
const WANITA = { ph: .24, bd: 1.32 }, WARGI = { ph: .27, bd: 1.36, fg: 1.05 }, PRIA = { ph: .18 };
export const proporsi = (id, d) => ({ ...B, ...(d?.cewek && !(d.besar < .9) ? (/^w\d/.test(id) ? WARGI : WANITA) : {}), ...(d?.proporsi || PROPORSI[id] || (/^w\d/.test(id) ? { ...(d?.cewek || d?.besar < .9 ? {} : PRIA), ...warga(+id.slice(1) || 0) } : UMUM)) });
