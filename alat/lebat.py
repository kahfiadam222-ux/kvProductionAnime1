E='kk/engine/rambut3d.js'
s=open(E).read()
a="/** Pasang rambut ke grup kepala G."; assert s.count(a)==1
s=s.replace(a,"""/** Rambut lebat: gumpal lebih tebal dan mengembang, ditambah lapis luar di belakang-samping dan mahkota di ubun-ubun. Poni dan potongan khas tiap gaya tidak berubah.
 *  Bertopi: mahkota ditiadakan supaya rambut tidak menembus topi. */
const BERTOPI = /^(mikoCermin|anggar|penyihir|jasUlar|petani|gotikPutih)$/;
function lebat(S, gaya, topi) { if (gaya === 'cepak') return S.map((q) => ({ ...q, tebal: (q.tebal || 1.5) + 1.1, off1: (q.off1 || 1.12) + .07 })); const ikat = /^(ikatan|kuncir|sanggul)/.test(gaya) && gaya !== 'kuncirDua', H = S.map((q, i) => { const dasar = i === 0, poni = (q.r1 ?? 180) - (q.r0 ?? -180) <= 100 && (q.r0 ?? -180) > -70 && (q.r1 ?? 180) < 70, o1 = q.off1 ?? 1.12; return { ...q, tebal: (q.tebal ?? 1.5) * (dasar ? 1 : 1.35) + (ikat && dasar ? 1.4 : poni ? .7 : 1.0), off1: ikat && dasar ? o1 + .03 : 1 + (o1 - 1) * (poni ? 1.22 : o1 > 1.4 ? 1.12 : 1.42) + .02, kembang: poni ? 0 : .055, L: poni || dasar ? q.L : q.L + 2 }; });
  const J = S.filter((q) => q.juntai && (q.r1 ?? 180) - (q.r0 ?? -180) > 200).pop(), hl = (q) => (a) => q(a > 180 ? a - 360 : a);
  if (J && !ikat) H.push({ ...J, r0: 66, r1: 294, L: 11, ujung: hl(J.ujung), juntai: (a) => J.juntai(a) * .74 + 2, off0: 1.05, off1: (J.off1 ?? 1.14) * 1.12 + .05, tebal: 3.4, acak: .6, takik: .18, lancip: .84, mulai: .55, seed: 27, kembang: .11, sapu: 5 });
  else if (!ikat) H.push({ L: 13, r0: 62, r1: 298, asal: arahK(180, topi ? 34 : 60), ujung: hl(tab([[62, -28], [100, -34], [180, -54]])), off0: 1.05, off1: 1.34, tebal: 3, acak: .7, takik: .22, lancip: .9, mulai: .46, seed: 29, sapu: -7 });
  if (!topi && !ikat) H.push({ L: 11, asal: arahK(170, 76), ujung: tab([[0, 34], [50, 12], [90, -4], [180, -14]]), off0: 1.07, off1: 1.24, naik: 2.4, tebal: 3.2, acak: .6, takik: .18, lancip: .82, mulai: .5, seed: 31, sapu: 9 });
  if (ikat) for (const s of [1, -1]) H.push({ L: 3, r0: s > 0 ? 54 : -96, r1: s > 0 ? 96 : -54, asal: arahK(s * 40, 62), ujung: () => -36, juntai: tab([[50, 13], [74, 9], [96, 3]]), off0: 1.06, off1: 1.20, tebal: 2.4, acak: .6, lancip: .86, mulai: .5, seed: 33 + s, m: 22 }); return H; }
"""+a)
b="  for (const s of S) { const q = new Lapis("; assert s.count(b)==1
s=s.replace(b,"  if (!d.topi && d.lebat !== 0) S = lebat(S, gaya, BERTOPI.test(d.gaya));\n"+b)
c="+ .08 * jt)"; assert s.count(c)==1; s=s.replace(c,"+ (.08 + kb) * jt)"); c="+ .06 * jt)"; assert s.count(c)==1; s=s.replace(c,"+ (.06 + kb * 1.5) * jt)")
s=s.replace("lekuk: 0, juntai: () => 0,","lekuk: 0, kembang: 0, juntai: () => 0,").replace("const R = o.R, r = acak(","const R = o.R, kb = o.kembang, r = acak(",1)
open(E,'w').write(s)
