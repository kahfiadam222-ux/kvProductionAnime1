E='kk/engine/'
s=open(E+'petarung.js').read()
i=s.index("/** Jalur dengan gerak berantai:"); j=s.index("/** ax, ay = geser seluruh tubuh")
new=r'''/** Gerak luwes, dipakai semua tokoh, laga, dan akting. Lapisannya:
 *  1. berantai: pinggul memimpin, dada menyusul, kepala dan tangan bebas tertinggal;
 *  2. ancang-ancang: sebelum hentakan 'cepat' dari keadaan diam, badan menarik sedikit ke arah berlawanan;
 *  3. sisa tenaga: sesudah hentakan badan melewati pose lalu mengendap, dan pose yang ditahan masih merayap sedikit;
 *  4. bahu ikut berputar mengikuti tangan yang berayun;
 *  5. napas: pose yang ditahan tidak pernah beku.
 *  Semua lapisan bernilai nol tepat di saat kena, jadi titik hantam tidak bergeser. */
const beda = (p, q, n, m) => jepit((q[n] ?? 0) - (p[n] ?? 0), -m, m), bedaT = (p, q, n, m) => [jepit(q[n][0] - p[n][0], -m, m), jepit(q[n][1] - p[n][1], -m, m)];
const bukaPose = (J, i) => { let m = i; while (m + 1 < J.length && J[m + 1][1] === J[i][1]) m++; return m; };
export function luwes(J, t, o = {}) { const st = { ...jalur(J, t) }; for (const n of ['tl', 'tr', 'kl', 'kr']) st[n] = [...st[n]]; let diam = 1; const bebas = !o.dua && !(st.dua > .3);
  if (J.length > 1) { const a = jalur(J, t + .035), b = jalur(J, t - .045), c = jalur(J, t - .025), d = jalur(J, t + .012); st.hx = a.hx; st.hy = a.hy; st.cd = d.cd; st.kp = b.kp; st.ax = d.ax; st.ay = d.ay; if (bebas) st.tl = [...c.tl];
    // bahu: selisih laju kedua tangan memutar dada, yang di depan membawa bahunya
    const e0 = jalur(J, t - .05), e1 = jalur(J, t + .07), vr = (e1.tr[0] - e0.tr[0]) / .12, vl = (e1.tl[0] - e0.tl[0]) / .12, ar = Math.abs(d.cd) > 1.6 ? 0 : 1; st.pd = (a.pd ?? 0) + ar * .42 * Math.tanh((vr - vl) / 620);
    diam = 1 / (1 + ((Math.abs(vr) + Math.abs(vl) + Math.abs(e1.hx - e0.hx) / .12 + Math.abs(e1.hy - e0.hy) / .12) / 90) ** 2);
    const tambah = (x, k) => { st.hx += x.hx * k; st.hy += x.hy * k; st.cd += x.cd * k; st.kp += x.kp * k; st.tr[0] += x.tr[0] * k; st.tr[1] += x.tr[1] * k; if (bebas || st.dua > .3) { const y = st.dua > .3 ? x.tr : x.tl; st.tl[0] += y[0] * k; st.tl[1] += y[1] * k; } };
    for (let i = 1; i < J.length; i++) { const T = J[i][0], T0 = J[i - 1][0]; if (T0 - .2 > t) break; if (J[i][2] !== 'cepat') continue; const p = J[i - 1][1], q = J[i][1]; if (p === q) continue; const u = t - T, m = bukaPose(J, i), ujung = m + 1 < J.length ? J[m + 1][0] : 1e9; if (u > 1.6 && t > ujung) continue;
      const x = { hx: beda(p, q, 'hx', 40), hy: beda(p, q, 'hy', 40), cd: beda(p, q, 'cd', 1), kp: beda(p, q, 'kp', .6), tl: bedaT(p, q, 'tl', 60), tr: bedaT(p, q, 'tr', 60) };
      // ancang-ancang, hanya bila sebelumnya tubuh sempat diam atau mengalir pelan
      const jeda = i > 1 ? T0 - J[i - 2][0] : .3; if (J[i - 1][2] !== 'cepat' && t < T) { const w = halus(-.13, -.01, t - T0) * (1 - halus(0, Math.min(.05, (T - T0) * .8), t - T0)) * halus(.05, .16, jeda); if (w > 0) { tambah({ ...x, hy: -Math.min(3, Math.hypot(x.tr[0], x.tr[1]) * .04) / .10, kp: 0 }, -.10 * w * (1)); st.hy -= 2 * Math.min(3, Math.hypot(x.tr[0], x.tr[1]) * .04) * w; } }
      if (u > 0) { const g = u < 1 ? Math.exp(-7 * u) * Math.sin(19 * u) * (1 - halus(.8, 1, u)) : 0; if (g) { st.cd += x.cd * .18 * g; st.hy += x.hy * .12 * g; st.hx += x.hx * .10 * g; st.kp -= x.cd * .24 * g; st.th += jepit(q.th - p.th, -2, 2) * .07 * g; if (st.thl !== undefined && q.thl !== undefined && p.thl !== undefined) st.thl += jepit(q.thl - p.thl, -2, 2) * .07 * g; st.tr[0] += x.tr[0] * .06 * g; st.tr[1] += x.tr[1] * .06 * g; if (bebas) { st.tl[0] += x.tl[0] * .13 * g; st.tl[1] += x.tl[1] * .13 * g; } }
        const r = .045 * (1 - Math.exp(-2.6 * u)) * (m + 1 < J.length ? 1 - halus(J[m][0], ujung, t) : 1); if (r > 1e-4) tambah({ ...x, kp: 0, cd: x.cd * .8 }, r); } } }
  if (o.napas !== 0) { const k = (.35 + .65 * diam) * (o.napas ?? 1), f = o.fase ?? 0, udara = halus(2, 9, Math.min(st.kl[1], st.kr[1])), n = Math.sin(t * 2.5 + f), n2 = Math.sin(t * 1.27 + f * 1.7), n3 = Math.sin(t * 1.9 + f * 2.3 + 1), dx = .75 * n2 * k, dy = (.75 * n + udara * .8 * n3) * k, dc = .014 * n3 * k; st.hx += dx; st.hy += dy; st.cd += dc; st.kp += (.020 * Math.sin(t * 2.5 + f - .7) + .012 * n2) * k; st.pd = (st.pd ?? 0) + .028 * n2 * k;
    // tangan menempel pada badan yang bernapas (benda di dada atau wajah tetap tersentuh), ditambah ayunan kecil sendiri; tangan yang menapak lantai diam
    for (const [m, s] of [['tl', 1.3], ['tr', 0]]) { const w = halus(8, 26, st[m][1]), q = st.dua > .3 || o.dua ? 0 : s; st[m][0] += (dx + dc * (st[m][1] - st.hy) + .55 * k * Math.sin(t * 1.9 + f + q)) * w; st[m][1] += (dy - dc * (st[m][0] - st.hx) + .75 * k * Math.sin(t * 2.5 + f - .5 - q)) * w; } }
  return geserPose(st); }
/** Hentakan sihir: S = [[t lepas, kuat, lama]]. Tenaga dihimpun ke dada, badan tersentak saat unsur lepas, lalu tangan mengalun selama unsurnya hidup. */
export function sentakSihir(st, S, t) { for (const [T, k, lama] of S) { const u = t - T; if (u < -.24 || u > lama + .5) continue; const h = halus(-.24, -.03, u) * (1 - halus(-.03, .04, u)), r = u > 0 ? halus(0, .05, u) * Math.exp(-5.5 * u) * Math.cos(9 * u) : 0, a = halus(.08, .3, u) * (1 - halus(lama - .1, lama + .3, u)); const dx = k * (-2.2 * h - 4.2 * r), dy = k * (-2.4 * h - 1.6 * r); st.hx += dx; st.hy += dy; st.cd += k * (.05 * h - .10 * r); st.kp += k * (-.06 * h + .10 * r);
    for (const [m, s] of [['tl', 1], ['tr', st.dua > .3 ? 1 : -1]]) { const w = halus(8, 26, st[m][1]); st[m][0] += w * (dx + k * (-2.6 * h - 2.4 * r + 1.5 * a * Math.sin(u * 7) * s)); st[m][1] += w * (dy + k * (1.2 * h + 2.2 * r + 1.8 * a * Math.cos(u * 7) * s)); } } return st; }
'''
s=s[:i]+new+s[j:]; open(E+'petarung.js','w').write(s)
s=open(E+'jurus.js').read()
import re
a="export function keadaan(f, t) { const st = luwes(f.pose, t, { dua: f.senjata === 'busur' }); let i = 0;"
assert s.count(a)==1
s=s.replace(a,"export function keadaan(f, t) { const st = luwes(f.pose, t, { dua: f.senjata === 'busur', fase: f.fase ?? (f.sisi === 'kanan' ? 2.1 : 0) }); if (f.sihir?.length) sentakSihir(st, f.sihir, t); let i = 0;")
m=re.search(r"import \{[^}]*\} from './petarung.js'",s); l=m.group(0); assert 'luwes' in l; s=s.replace(l,l.replace('luwes','luwes, sentakSihir'),1)
a="for (const e of g.efek || []) { const o = {"; assert s.count(a)==1
s=s.replace(a,"for (const e of g.efek || []) { const ks = SIHIR[e.j]; if (ks) (F[u.siapa].sihir ??= []).push([u.t + e.t, ks, e.lama ?? .35]); const o = {")
a="/** Potong jalur di t:"; assert s.count(a)==1
s=s.replace(a,"// unsur yang dilepas dari tubuh tokoh, dan seberapa kuat badannya tersentak\nconst SIHIR = { sabitAngin: .8, setrum: .6, himpun: .7, panah: .5, kolam: .8, jerat: .8, belit: .7, asap: .4, rayapan: .9, racunKerja: .5, racunMutlak: 1, obatMutlak: .8, pilar: 1.2, mekarEs: 1, kristal: .8, jalurEs: .8, kembar: .7, gelegar: 1.2, cincinAir: .7, belahMagma: 1.3, tali: .6, sabitTerbang: .8, tekan: 1 };\n"+a)
open(E+'jurus.js','w').write(s)
s=open(E+'akting.js').read(); a="const s = luwes(J, t), n = sin(t * 2.3 + r * 6);"; assert s.count(a)==1
s=s.replace(a,"const s = luwes(J, t, { fase: r * 6, napas: .8 }), n = 0;"); open(E+'akting.js','w').write(s)
