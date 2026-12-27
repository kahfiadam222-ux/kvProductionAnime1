def ed(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(p,a[:80],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('kk/engine/laga.js',[("  kTerbang: L({","""  // tendangan memutar: lutut diangkat menyamping dulu, baru punggung kaki dilecutkan mendatar
  kLipatPutar: L({ hx: 0, hy: 80, cd: -.22, kp: .12, kl: [-10, 0], kr: [22, 78], tl: [26, 116], tr: [10, 108], pd: -.45, alis: 1 }),
  kDollyo: L({ hx: 0, hy: 82, cd: -.50, kp: .32, kl: [-12, 0], kr: [80, 106], tl: [24, 116], tr: [-40, 88], pd: -.25, mulut: .8 }),
  kPutarLutut: L({ hx: 0, hy: 82, cd: -.06, kp: .10, kl: [20, 58], kr: [-12, 6], tl: [36, 122], tr: [-34, 112], pd: .5, mulut: .3 }),
  kPutarUdara: L({ hx: 0, hy: 82, cd: -.14, kp: .10, kl: [4, 40], kr: [16, 62], tl: [22, 108], tr: [16, 104], pd: -.3, mulut: .4 }),
  kDolke: L({ hx: 0, hy: 84, cd: -.62, kp: .42, kl: [-6, 40], kr: [82, 108], tl: [16, 114], tr: [-50, 92], pd: -.3, mulut: 1 }),
  kTerbang: L({"""),
("  /** Berlari, menjejak dada lawan dengan dua kaki","""  /** Dollyo chagi: tendangan memutar sambil menapak, lutut naik lalu punggung kaki melecut ke rusuk, langsung ditarik. */
  dollyoChagi: ({ D }) => ({ lama: .62, pose: [[0, 'kJaga'], [.08, 'kSelip', 'cepat', { hy: 64, pd: .5 }], [.17, 'kLipatPutar', 'cepat'], [.24, 'kDollyo', 'cepat'], [.32, 'kDollyo', 'lurus', { kr: [76, 98] }], [.42, 'kLipatPutar', 'cepat'], [.62, 'kJaga', 'lembut']],
    x: [[0, 0], [.24, D - .84, 'cepat']], hadap: [[0, 34], [.08, 12, 'cepat'], [.24, 62, 'cepat'], [.34, 72], [.62, 34]],
    sapuan: [[.17, .27, 'kr', 1.0]], efek: [debu(.06, .1, { n: 8 }), { j: 'tekan', t: .24, x: D - .10, y: 1.08, z: .8 }], kena: [[.24, 'tendang', .8, .25]] }),
  /** Dolke chagi (tendangan tornado): kaki depan jadi poros, lutut pertama mengayun untuk memutar badan, lepas landas, putar penuh di udara, lalu kaki tolakan melecut mendatar ke kepala. */
  dolkeChagi: ({ D }) => ({ lama: 1.45, pose: [[0, 'kJaga'], [.12, 'kSelip', 'cepat', { hy: 58, pd: .8 }], [.26, 'kPutarLutut', 'cepat'], [.36, 'kPutarLutut', 'lurus', { kl: [16, 66] }], [.47, 'kPutarUdara', 'lembut'], [.56, 'kDolke', 'cepat'], [.68, 'kDolke', 'lurus', { kr: [70, 90], kl: [-12, 22] }], [.86, 'kMendarat', 'cepat'], [1.12, 'kMendarat'], [1.45, 'kJaga', 'lembut']],
    x: [[0, 0], [.14, (D - .84) * .25, 'cepat'], [.56, D - .84, 'lurus'], [.86, D - .72, 'cepat']], y: [[0, 0], [.24, 0], [.48, .50, 'naik'], [.58, .48], [.85, 0, 'jatuh']], hadap: [[0, 34], [.12, -24, 'cepat'], [.52, 372, 'lurus'], [.58, 396, 'lurus'], [.78, 452, 'cepat'], [1.02, 394, 'lembut'], [1.021, 34, 'lurus']],
    sapuan: [[.22, .36, 'kl', .7], [.44, .66, 'kr', 1.6]], efek: [debu(.12, .1, { n: 12 }), debu(.24, .25, { n: 14, R: .34 }), { j: 'tekan', t: .56, x: D - .10, y: 1.56, z: 1.4 }, debu(.86, D - .72, { n: 14 })], kena: [[.56, 'tendang', 1.4, 1]] }),
  /** Berlari, menjejak dada lawan dengan dua kaki""")])
s=open('laga2.py').read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('sc(3.55,','sc(4.30,')
r('u(1.98,"kiri","putarTumit",balas=["terbangPutar"],jauh=.8)','u(1.98,"kiri","dollyoChagi",balas=["goyah"],jauh=.3),u(2.46,"kiri","dolkeChagi",balas=["terbangPutar"],jauh=.8)')
r('b(1.98,"dua","badan",[2.6,2.4],miring=[.0,-.12],pandang=-.2),b(2.44,"kanan"','b(1.96,"dua","badan",[2.4,2.3],miring=[.04,.08],pandang=.1),b(2.44,"dua","badan",[2.75,2.35],dy=.12,miring=[.04,-.12],pandang=-.2),b(3.10,"kanan"')
r('"t0":2.40,"t1":2.64','"t0":3.01,"t1":3.27'); r('K(.7),S("malam",3.0),','K(.7),S("malam",3.0),lakon={"lambat":[[2.70,2.99,.55]]},')
r('[17.5,1],[21.6,.25]','[18.25,1],[22.35,.25]')
open('laga2.py','w').write(s)
p='kk/references/gaya-bertarung.md'; t=open(p).read().rstrip('\n'); open(p,'w').write(t+'''

**Tendangan taekwondo Kai**: `dollyoChagi` (memutar sambil menapak, 0,62 detik, kena di 0,24, kuat 0,8) dan `dolkeChagi` (tendangan tornado, putar 360 derajat di udara, 1,45 detik, kena di 0,56, kuat 1,4). Paling enak dirangkai: `dollyoChagi` lalu 0,48 detik kemudian `dolkeChagi` dengan balasan `terbangPutar`. Perlambat putarannya (`lambat` dari 0,24 sampai 0,53 detik setelah mulai, laju 0,55) dan pakai satu bidikan utuh supaya putarannya terbaca.
''')
