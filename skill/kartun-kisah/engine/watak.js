// Watak wajah tiap tokoh. Mata: b tinggi, w lebar, s sudut luar (naik > 0, turun < 0), i sudut dalam, l kelopak atas menutup 0..1, ir ukuran iris, ka kantung mata, li lipatan kelopak, al alis dasar.
// k = seberapa lepas ekspresinya, sn = kecenderungan tersenyum.
const M = { b: 1, w: 1, s: 0, i: 0, l: 0, ir: 1, ka: 0, li: 0, al: 0 };
export const MATA = {
  biasa: {}, ceria: { b: 1.20, s: -.15, ir: 1.10, al: -.25 }, jail: { b: 1.14, w: 1.04, s: 1.0, ir: 1.06, li: .5, al: -.05 }, sinis: { b: .96, w: 1.05, s: 1.15, i: -.35, l: .58, li: 1, al: .25 }, licik: { b: .78, w: 1.10, s: 1.35, i: -.3, l: .40, ir: .86, al: .10 },
  marah: { b: .92, s: 1.25, i: -.85, l: .34, ir: .84, al: .55 }, tajam: { b: .86, w: 1.06, s: 1.0, i: -.45, l: .30, ir: .92, al: .35 }, sayu: { b: 1.02, w: 1.04, s: -1.05, i: .3, l: .55, ka: 1, li: 1, al: -.45 }, dingin: { b: .90, w: 1.06, s: .35, l: .50, li: .8, al: .05 },
  sendu: { b: 1.10, w: 1.06, s: -.55, i: .12, l: .30, ir: 1.08, ka: .35, li: 1, al: -.40 },
  anggun: { b: 1.0, w: 1.12, s: .85, i: -.15, l: .22, li: 1, al: -.10 }, lembut: { b: 1.10, w: 1.04, s: -.45, l: .18, li: .8, ir: 1.08, al: -.35 }, berani: { b: 1.08, w: 1.04, s: .45, i: -.25, ir: .96, al: .20 }, buas: { b: .98, w: 1.04, s: 1.25, i: -.6, l: .22, ir: .70, al: .45 },
};
export const WATAK = { guntur: ['tajam', .65, 0], upas: ['licik', .75, .8], baja: ['marah', .9, 0], bayu: ['ceria', 1.05, .5], liuk: ['anggun', .75, .15], kawah: ['sinis', 1.15, .6], dalang: ['sendu', .5, .1], gema: ['lembut', .8, .3], bara: ['berani', 1.15, .35], tirta: ['ceria', .95, .6], wira: ['berani', 1, .3], salju: ['dingin', .45, 0], surya: ['lembut', .8, .5], malam: ['sayu', .55, 0], rimba: ['buas', .75, 0], mira: ['jail', 1.15, .8], kai: ['ceria', 1, .45] };
/** Sifat mata dilebihkan sedikit (T) supaya tetap terbaca di layar ponsel. */
const T = 1.32; export const mataDari = (d) => { const q = { ...M, ...MATA[d.jenisMata || WATAK[d.id]?.[0] || 'biasa'] }; for (const k of ['s', 'i', 'al']) q[k] *= T; q.l = Math.min(.82, q.l * 1.3); q.b = 1 + (q.b - 1) * T; q.ir = 1 + (q.ir - 1) * T; return q; };
export const watak = (id) => { const w = WATAK[id]; return w ? { k: w[1], sn: w[2] } : { k: .85, sn: .25 }; };
