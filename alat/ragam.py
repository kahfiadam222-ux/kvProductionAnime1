import re
E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for a,b,*n in L:
        n=n[0] if n else 1
        assert s.count(a)==n,(f,s.count(a),a[:100]); s=s.replace(a,b)
    open(E+f,'w').write(s)
# ---------- watak: bentuk mata + ekspresi
open(E+'watak.js','w').write("""// Watak wajah tiap tokoh. Mata: b tinggi, w lebar, s sudut luar (naik > 0, turun < 0), i sudut dalam, l kelopak atas menutup 0..1, ir ukuran iris, ka kantung mata, li lipatan kelopak, al alis dasar.
// k = seberapa lepas ekspresinya, sn = kecenderungan tersenyum.
const M = { b: 1, w: 1, s: 0, i: 0, l: 0, ir: 1, ka: 0, li: 0, al: 0 };
export const MATA = {
  biasa: {}, ceria: { b: 1.20, s: -.15, ir: 1.10, al: -.25 }, jail: { b: 1.14, w: 1.04, s: 1.0, ir: 1.06, li: .5, al: -.05 }, sinis: { b: .96, w: 1.05, s: 1.15, i: -.35, l: .58, li: 1, al: .25 }, licik: { b: .78, w: 1.10, s: 1.35, i: -.3, l: .40, ir: .86, al: .10 },
  marah: { b: .92, s: 1.25, i: -.85, l: .34, ir: .84, al: .55 }, tajam: { b: .86, w: 1.06, s: 1.0, i: -.45, l: .30, ir: .92, al: .35 }, sayu: { b: 1.02, w: 1.04, s: -1.05, i: .3, l: .55, ka: 1, li: 1, al: -.45 }, dingin: { b: .90, w: 1.06, s: .35, l: .50, li: .8, al: .05 },
  anggun: { b: 1.0, w: 1.12, s: .85, i: -.15, l: .22, li: 1, al: -.10 }, lembut: { b: 1.10, w: 1.04, s: -.45, l: .18, li: .8, ir: 1.08, al: -.35 }, berani: { b: 1.08, w: 1.04, s: .45, i: -.25, ir: .96, al: .20 }, buas: { b: .98, w: 1.04, s: 1.25, i: -.6, l: .22, ir: .70, al: .45 },
};
export const WATAK = { guntur: ['tajam', .65, 0], upas: ['licik', .75, .8], baja: ['marah', .9, 0], bayu: ['ceria', 1.05, .5], liuk: ['anggun', .75, .15], kawah: ['sinis', 1.15, .6], dalang: ['sinis', .7, .5], gema: ['lembut', .8, .3], bara: ['berani', 1.15, .35], tirta: ['ceria', .95, .6], wira: ['berani', 1, .3], salju: ['dingin', .45, 0], surya: ['lembut', .8, .5], malam: ['sayu', .55, 0], rimba: ['buas', .75, 0], mira: ['jail', 1.15, .8], kai: ['ceria', 1, .45] };
export const mataDari = (d) => ({ ...M, ...MATA[d.jenisMata || WATAK[d.id]?.[0] || 'biasa'] });
export const watak = (id) => { const w = WATAK[id]; return w ? { k: w[1], sn: w[2] } : { k: .85, sn: .25 }; };
""")
s=open(E+'tubuh3d.js').read(); i=s.index("function lukisWajah("); j=s.index("\n",s.index("  if (d.tua && !d.topeng)",i)); w=s[i:j]
def r(a,b,n=1):
    global w
    assert w.count(a)==n,(w.count(a),a[:100]); w=w.replace(a,b)
r("  const al = st.alis, bk = jepit(st.mata, .05, 1.25), cw = d.cewek;","  const Mt = mataDari(d), gr = jepit(st.geram || 0, 0, 1), al = jepit(st.alis + Mt.al * (st.alis < .9 ? 1 : .3), -1.1, 1.35), bk = jepit(st.mata, .05, 1.3), cw = d.cewek;")
r("w = cw ? 4.0 : 3.8, h = (cw ? 3.7 : 3.05) * bk * (nb > 1 ? 1.12 : 1),","w = (cw ? 4.0 : 3.8) * Mt.w, h = (cw ? 3.7 : 3.05) * bk * Mt.b * (nb > 1 ? 1.12 : 1), ha = h * (1 - .62 * Mt.l), lp = .30 * Mt.l,")
r("I = [x + dx, y - .5 - .9 * al], O = [x - dx, y + .8 + .8 * al]","I = [x + dx, y - .5 - .9 * al + Mt.i], O = [x - dx, y + .8 + .8 * al + Mt.s]")
w=w.replace("y + h * .95 - .7 * al","y + ha * .95 - .7 * al").replace("y + h * 1.25","y + ha * 1.25")
r("ix = x - s * .35, iy = y + .15, rx = w * (nb > 1 ? .60 : .54)","ix = x - s * .35 + 1.15 * (st.lx || 0), iy = y + .15 + .7 * (st.ly || 0) - lp, rx = (cw ? 4 : 3.8) * (nb > 1 ? .60 : .54) * Mt.ir")
r("ry = min(3.3, 3.1 * min(1, bk + .1))","ry = min(3.3, 3.1 * min(1, bk + .1)) * Mt.ir")
r("    const by = y + max(h, 1.9) + 2.1,","    if (buka && (Mt.li || Mt.ka)) { c.strokeStyle = 'rgba(96,48,52,.62)'; if (Mt.li) { c.lineWidth = .42 * Mt.li; c.beginPath(); c.moveTo(I[0] + s * 1.2, I[1] + ha * .95 + .6); c.quadraticCurveTo(x + s * w * .2, y + ha * 1.05 + 1.5 - .3 * al, O[0] - s * .1, O[1] + 1.5); c.stroke(); } if (Mt.ka) { c.lineWidth = .4; c.globalAlpha = .7; c.beginPath(); c.moveTo(x - s * w * .55, y - h * .95 - .5); c.quadraticCurveTo(x + s * w * .2, y - h * 1.05 - 1.3, x + s * w * .85, y - h * .5 - .6); c.stroke(); c.globalAlpha = 1; } }\n    if (gr > .3) { c.strokeStyle = 'rgba(120,56,52,' + .55 * gr + ')'; c.lineWidth = .45; c.beginPath(); c.moveTo(s * 1.3, 2.6); c.quadraticCurveTo(s * .7, 4.0, s * 1.2, 5.6); c.stroke(); }\n    const by = y + max(ha, 1.9) + 2.1 + s * (st.alisBeda || 0) * .95 - .35 * gr,")
r("const m = st.mulut || 0; if (m > .15) {","const m = st.mulut || 0, sy = st.senyum ?? 0; if (gr > .42 && m < .62) { // gigi terkatup\n      const a = 2.7 + .5 * gr, b = 1.05 + .35 * gr, p = new Path2D(); p.moveTo(-a, -8.6 - .3 * gr); p.quadraticCurveTo(0, -8.2, a, -8.6 - .3 * gr); p.quadraticCurveTo(a + .3, -9.6 - b * .5, a - .5, -9.2 - b); p.quadraticCurveTo(0, -8.8 - b, -a + .5, -9.2 - b); p.quadraticCurveTo(-a - .3, -9.6 - b * .5, -a, -8.6 - .3 * gr); c.fillStyle = '#fbf8f2'; c.fill(p); c.save(); c.clip(p); c.strokeStyle = 'rgba(60,24,30,.75)'; c.lineWidth = .3; c.beginPath(); c.moveTo(-a, -9.5); c.quadraticCurveTo(0, -9.1, a, -9.5); for (let i = -2; i <= 2; i++) { c.moveTo(i * 1.05, -8); c.lineTo(i * 1.05, -12); } c.stroke(); c.restore(); c.strokeStyle = INK; c.lineWidth = .55; c.stroke(p); } else if (m > .15 && sy > .55) { // tertawa: atas rata, bawah melengkung, gigi atas dan lidah\n      const a = 2.9 + .9 * m, b = 1.2 + 3.1 * m, y1 = -7.9, p = new Path2D(); p.moveTo(-a, y1 + .5 * sy); p.quadraticCurveTo(0, y1 - .8, a, y1 + .5 * sy); p.quadraticCurveTo(a * .92, y1 - b, 0, y1 - b); p.quadraticCurveTo(-a * .92, y1 - b, -a, y1 + .5 * sy); c.fillStyle = '#3a1218'; c.fill(p); c.save(); c.clip(p); c.fillStyle = '#c4545a'; c.beginPath(); c.ellipse(0, y1 - b, a * .72, b * .46, 0, 0, TAU); c.fill(); c.fillStyle = '#fff'; c.fillRect(-5, y1 - 1.0, 10, 3); if (d.taring) for (const s of [1, -1]) { c.beginPath(); c.moveTo(s * a * .72, y1); c.lineTo(s * a * .30, y1); c.lineTo(s * a * .50, y1 - 2.7); c.fill(); } c.restore(); c.strokeStyle = INK; c.lineWidth = .55; c.stroke(p); } else if (m > .15) {")
s=s[:i]+w+s[j:]
a="st.nyala || 0, st.senyum ?? 9]"; assert s.count(a)==1; s=s.replace(a,"st.nyala || 0, st.senyum ?? 9, st.lx, st.ly, st.geram, st.alisBeda]")
a="jepit((90 - hd) * .008, -.45, .42));"; assert s.count(a)==1; s=s.replace(a,"jepit((90 - hd) * .008, -.45, .42)) + (st.tolehT || 0);")
# ---------- badan
a="return [(this.lk || 0) * sin(PI * h) + cos(q) * k * .86 * bx"; assert s.count(a)==1
s=s.replace(a,"""const fg = this.fg ??= this.d.cewek && !(this.d.besar < .9) ? pp.fg ?? (/^w\\d/.test(this.id) ? .55 : .85) : 0, mp = this.mp ??= this.d.cewek || /^w\\d/.test(this.id) ? 0 : max(0, pp.ot - .3); let ux = 0, uz = 0; const am = Math.atan2(sin(a), cos(a)), G2 = (c, l) => Math.exp(-(((am - c) / l) ** 2)) + Math.exp(-(((am + c) / l) ** 2));
    // wanita: dada membulat halus, pinggang masuk, pinggul melengkung keluar. pria: dada bidang, punggung melebar, petak perut
    if (fg) { const b = fg * Math.exp(-(((h - .735) / (h > .735 ? .12 : .085)) ** 2)) * G2(.52, .40), pn = fg * E(.03, .17); ux += 2.9 * b + 1.1 * pn * (cos(a) < 0 ? 1.25 * cos(a) : .35 * cos(a)); uz += -1.0 * b * Math.sign(sin(a)) * min(1, abs(am) * 1.6) - 2.3 * pn * sin(a) + 1.15 * fg * E(.33, .13) * sin(a); }
    if (mp) { ux += mp * (1.15 * E(.77, .085) * G2(.50, .40) - .55 * E(.655, .035) * G2(.45, .5) - .45 * Math.exp(-((am / .09) ** 2)) * E(.6, .26)); if (abs(am) < .75) for (const y of [.53, .415, .30]) ux += mp * .42 * E(y, .040) * G2(.24, .17); uz += -mp * 1.0 * E(.68, .15) * sin(a) + mp * .5 * E(.30, .12) * sin(a); }
    return [ux + (this.lk || 0) * sin(PI * h) + cos(q) * k * .86 * bx""")
a="-sin(q) * k * 1.12 * bz]; }"; assert s.count(a)==1; s=s.replace(a,"uz - sin(q) * k * 1.12 * bz]; }")
a="if (st.bekal || this.a3.bekal)"
s=s.replace("const UKUR = { katanaKaca: [[-28, -22, 106, 22], { D: 1.6, k: .95 }], ","const UKUR = { bilahKembar: [[-20, -26, 114, 26], { D: 1.5, k: .95 }], tombakArus: [[-96, -30, 136, 30], { D: 1.9, k: .9 }], ")
i=s.index("import "); s=s[:i]+"import { mataDari } from './watak.js'; "+s[i:]; open(E+'tubuh3d.js','w').write(s)
# pinggul pada rok dan celana + rok mengikuti kaki
ed('busana3d.js',[("Z = -sin(a) * (13.4 + 10.5 * v * fl) * lp * o.r","Z = -sin(a) * (13.4 + 10.5 * v * fl + 2.1 * (tb.fg || 0) * exp(-((v / .22) ** 2))) * lp * o.r"),
 (" // kain menumpang di paha"," if (this.rokI) { const sz = -Math.sign(sin(a)); for (const [p0, p1, p2] of kakiP) { if (p1.z * sz <= 0) continue; const [e0, e1] = Y > p1.y ? [p0, p1] : [p1, p2], w = jepit((e0.y - Y) / max(1, e0.y - e1.y)), lz = abs(campur(e0.z, e1.z, w)), lx = campur(e0.x, e1.x, w), tj = (lz + 9.5) * abs(sin(a)) ** .55; if (tj > abs(Z)) { const k = halus(.02, .3, v); Z = campur(Z, sz * tj, k); X += (lx - cx) * k * .5 * abs(sin(a)); } } } // rok panjang mengembang mengikuti kaki\n      // kain menumpang di paha"),
 ("this.rokB = r.buka;","this.rokB = r.buka; this.rokI = r.ikut;"),
 ("r0 = otot('kaki', s, antara(pc.r, v), this.rg ? .4 : 1),","r0 = otot('kaki', s, antara(pc.r, v), this.rg ? .4 : 1) * (1 + .13 * (tb.fg || 0) * exp(-(((s - .10) / .15) ** 2))),")])
