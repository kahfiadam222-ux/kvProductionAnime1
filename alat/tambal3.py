import re,os
os.chdir('/home/user/kartun-kisah/engine/dunia')
def ganti(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
s=open('panggang.js').read(); i=s.index("  if(aurora>0.&&rd.y>.02){"); j=s.index("\n",i)
s=s[:i]+"""  if(aurora>0.&&rd.y>.0){ vec3 a=vec3(0.); float az=atan(rd.x,-rd.z), el=asin(rd.y); for(int i=0;i<4;i++){ float q=float(i), wb=f3(vec3(az*1.5+q*3.1,q*7.,1.))-.5, ds=.16+.15*q+.42*wb+.05*sin(az*5.+q*2.), d=el-ds, ry=f3(vec3(az*30.+q*9.+wb*6.,q,el*.7)), I=smoothstep(-.014,.022,d)*exp(-max(d,0.)*(5.2-q*.7)*mix(1.6,.55,ry)), sg=smoothstep(.34,.60,f3(vec3(az*2.1+q*5.,3.,q))); a+=mix(wAurora,wAurora.brg*vec3(1.1,.75,1.25),clamp(d*2.6,0.,1.))*I*(.35+1.1*ry)*sg; } c+=a*aurora*.62; }"""+s[j:]
open('panggang.js','w').write(s)
ganti('w/beku.js',[
 ("E.di(x, -3, z, () => { ice(); B.jarum(E, { h: H, r, b, runcing: .82, lipat: .35, sisi: 5 });","E.di(x, -3, z, () => { ice(); B.kristal(E, { h: H, r: r * .62, n: 6, b }); B.gugusKristal(E, { n: 10, h: H * .82, r: r * .34, b: b + 3, sebar: .62 });"),
 ("for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 + b; E.di(cos(a) * r * .9, 0, sin(a) * r * .9, { rz: -cos(a) * .16, rx: sin(a) * .16 }, () => { ice('#bfe2f6'); B.kristal(E, { h: H * (.28 + .3 * q()), r: r * .32 }); }); } E.cat('#d8f4ff', { nyala: 2 }); for (let i = 0; i < 7; i++) { const a = -.8 + 1.6 * q(); E.di(sin(a) * r * .82, H * (.10 + .4 * q()), cos(a) * r * .86, { ry: a }, () => E.balok(.7, 2.0, .6)); } });","for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + b; E.di(cos(a) * r * .9, 0, sin(a) * r * .9, { rz: -cos(a) * .20, rx: sin(a) * .20 }, () => { ice('#c8e8fa'); B.kristal(E, { h: H * (.16 + .26 * q()), r: r * .26 }); }); } });"),
 ("K.di(-6.8, .5, -19, { ry: .62, rz: .20, rx: -.12 }, () => B.kapal(K, { l: 13, w: 3.6, h: 2.6, tiangH: 9.5, kayu: '#5a4438', garisW: '#3a5a72', tanpaLayar: 1 })); K.di(-6.8, .5, -19, { ry: .62, rz: .20, rx: -.12 }","K.di(-5.6, .7, -17.5, { ry: .30, rz: .20, rx: -.12 }, () => B.kapal(K, { l: 13, w: 3.8, h: 2.8, tiangH: 9.5, kayu: '#9a7458', garisW: '#c8dcea', tanpaLayar: 1 })); K.di(-5.6, .7, -17.5, { ry: .30, rz: .20, rx: -.12 }"),
 ("[[-9.6, -17.6, 3.4, .7, .4], [-4.4, -16.4, 2.2, .5, -.35], [-7.2, -16.0, 1.7, .45, .1], [-11, -20, 4.4, .8, .2]]","[[-10.6, -17, 2.6, .6, .4], [-2.4, -15.8, 1.3, .4, -.35], [-6.2, -14.8, .9, .3, .1], [-12, -19, 3.4, .7, .2]]"),
 ("[[-5.2, -6.2, 3.8, .55, 1], [5.4, -7.0, 5.2, .62, 2], [6.8, -9.4, 6.8, .8, 3], [-8.0, -9.2, 5.6, .7, 4],","[[-6.0, -5.6, 2.2, .42, 1], [5.4, -7.0, 5.2, .55, 2], [6.8, -9.4, 6.8, .7, 3], [-9.4, -9.2, 3.2, .55, 4],"),
])
ganti('w/tajuk.js',[
 ("B.gugusDaun(r.cat('#2c5424', { pola: 'daun', ragam: .2 }), { n: 14, p: .34, l: .11, sebar: .3 })","B.gugusDaun(r.cat('#2c5424', { pola: 'daun', ragam: .2 }), { n: 26, p: .15, l: .042, sebar: .30 })"),
 ("D.instans(F, [...Array(26)].map(() => ({ x: (q() - .5) * 5.8, y: 4.05 + .5 * q(), z: 3 + 1.0 * q(), s: .8 + .6 * q()","D.instans(F, [...Array(64)].map((_, i) => ({ x: (i % 2 ? 1 : -1) * (.5 + 2.6 * q()), y: 4.35 + .45 * q(), z: 3 + 1.0 * q(), s: .7 + .5 * q()"),
])
# Kawah: gunung batu gelap, alur lahar mengikuti permukaan
s=open('w/kawah.js').read(); a=s.index("    // gunung meletus"); b=s.index("    const K = D.rupa().cat('#2a2228'")
s=s[:a]+'''    // gunung meletus: alur lahar dicat langsung di permukaannya
    const G = D.rupa().cat('#54403c', { pola: 'tebing', kasar: .95 }), ga = [[.10, 172, 7, 1], [-.42, 150, 6, 2], [.55, 128, 5, 3], [-.95, 110, 5, 4], [1.05, 96, 5, 5]]; G.di(-8, -8, -270, () => B.gunung(G, { r: 210, h: 172, b: 3, tajam: 1.7, kawah: .10, n: 560, m: 170, f: 1.3 }));
    for (let i = 0; i < G.p.length / 3; i++) { const x = G.p[i * 3] + 8, z = G.p[i * 3 + 2] + 270, r = hypot(x, z), e = Math.atan2(x, z); let m = r < 20 ? 1 : 0; for (const [a, l, w, b] of ga) if (r < l) { const c = a + .20 * (fb(r * .035 + b * 7, b) - .5) * 2.2 * min(1, r / 60), d = abs(e - c) * r, W = w * (.55 + .55 * r / l) * (.7 + .7 * fb(r * .12, b * 3)); if (d < W) m = max(m, 1 - .55 * d / W); } if (m > 0) { const c = aduk(hex('#ff5a14'), hex('#ffc050'), m * m); for (let k = 0; k < 3; k++) G.w[i * 3 + k] = c[k]; G.s[i * 4 + 2] = 1.6 + 3.4 * m; G.k[i] = 0; } }
    // semburan: gumpal pijar di atas mulut kawah
    G.cat('#ff9a3c', { nyala: 5, ragam: .3 }); for (let i = 0; i < 90; i++) { const a = q() * TAU, t = q(), v = 34 * t + 8; G.di(-8 + cos(a) * v * (.35 + .5 * q()), 128 + 66 * t * (1.3 - t) * (.5 + .8 * q()), -266 + sin(a) * v * .4, () => G.bola(.5 + 1.5 * q() * (1.2 - t), { n: 6 })); }
'''+s[b:]
s=s.replace("cat('#ff8a28', { nyala: 5.5, ragam: 0, logam: 0 })","cat('#ff8a28', { nyala: 2.6, ragam: 0, logam: 0 })").replace("aduk(hex('#ffb040'), hex('#5a1408'), k)","aduk(hex('#ff8a1c'), hex('#6a1406'), k)")
open('w/kawah.js','w').write(s)
ganti('w/upas.js',[
 ("langit: { atas: '#1c2c1c', tengah: '#5e7a30', bawah: '#e2e080', tanah: '#26301a', silau: '#f0f090', kuat: .74, peralihan: .52, sebar: 6 }, matahari: { az: 168, alt: 30, warna: '#e8f088'","langit: { atas: '#2a1a4a', tengah: '#6a6a4c', bawah: '#d8de84', tanah: '#2c2438', silau: '#e8ec98', kuat: .74, peralihan: .56, sebar: 9 }, matahari: { az: 168, alt: 30, warna: '#f4ecb0'"),
 ("kabut: { warna: '#a4b850', kuat: .66, rapat: .0165","kabut: { warna: '#a2b06c', kuat: .60, rapat: .0135"),
 ("ambien: 1.25, warnaAO: '#3a3a50'","ambien: 1.45, warnaAO: '#4a2a68'"),
 ("terang: '#dce488', kuat: .8, gelap: '#46602c'","terang: '#d8d8a0', kuat: .8, gelap: '#4a3a6a'"),
 ("() => B.jamur(J, { h: H, r, b, topi: w, bintik: n, nyala: 1.7 }));","() => B.jamur(J, { h: H, r, b, topi: w, bintik: n, nyala: 2.6, insang: '#c878f0' })), D.lampu.length < 6 && Math.abs(x) < 10 && D.cahaya(x, h(x, z) + H * .78, z, r * 2.6, '#b060ff', 2.6);"),
 ("'#7c2e86', '#d8ff90'], [-7.6, -10.5, 6.8, 2.8, 2, '#5a2a90'","'#b03cc0', '#d8ff90'], [-7.6, -10.5, 6.8, 2.8, 2, '#8a48d8'"),
 ("[6.0, -9.4, 5.6, 2.4, 3, '#93306a'","[6.0, -9.4, 5.6, 2.4, 3, '#d04a90'"),
])
s=open('w/upas.js').read(); s=s.replace("'#6a2e92'","'#9a4ae0'").replace("'#8a2e78'","'#b840a8'").replace("'#5a3096'","'#8048d8'").replace("'#64309a'","'#9048d8'").replace("'#8e3072'","'#c044a0'"); open('w/upas.js','w').write(s)
ganti('w/pita.js',[(" selendang(F, [-4.6, 3.6, 3.2], [-1.5, 4.5, 3.6], { w: .5, k: .5, warna: '#7a1a30', n: 30 });","")])
ganti('w/gema.js',[
 ("rapat: .0095, tinggi: .02, maks: .95, silau: .5","rapat: .0070, tinggi: .024, maks: .94, silau: .4"),
 ("B.pulauApung(T, { r: 21, h: 26, b: 4, perut: '#8a869c' });","B.pulauApung(T, { r: 21, h: 21, b: 4, perut: '#7a7690' }); T.cat('#7a7690', { pola: 'tebing' }); for (let i = 0; i < 46; i++) { const a = i * 2.39996, v = ((i + .5) / 46) ** .8 * .9, rr = 20 * (1 - v) ** .62 * .86; T.di(cos(a) * rr, -20 * v * .9 + 1, -sin(a) * rr, { rx: PI + .10 * sin(a), rz: .10 * cos(a) }, () => B.jarum(T, { h: (7 + 9 * q()) * (.7 + .8 * v), r: 2.6 - 1.2 * v, b: i, runcing: .92, lipat: .6, n: 14 })); }"),
])
ganti('w/dlaga.js',[
 ("matahari: { az: 146, alt: 25, warna: '#ffd49a', kuat: 6.4, besar: 1.1 }","matahari: { az: 64, alt: 27, warna: '#ffd49a', kuat: 6.6, besar: 1.0 }"),
 ("kabut: { warna: '#f0d8b0', kuat: .88, rapat: .0052","kabut: { warna: '#dce0d0', kuat: .92, rapat: .0044"),
 ("/ 6.4), i = floor(t), f = t - i; return [i, f, t]; };","/ 7.4), i = min(11, floor(t)), f = t - i; return [i, min(.99, f), t]; };"),
 ("return t <= 0 ? 0 : 1.15 * (i + halus(0, .14, f)) * (1 + .05 * i) + (f > .13 && f < .24 ? .22 : 0); };","return t <= 0 ? 0 : 1.0 * (i + halus(0, .14, f)) * (1 + .035 * i) + (f > .13 && f < .24 ? .22 : 0) - max(0, t - 12) * .25; };"),
 ("beringin(T, { x: 3.9, y: h(3.9, -15.2) - .1, z: -15.6, H: 10.5, b: 4 })","beringin(T, { x: 7.4, y: h(7.4, -21.6) - .1, z: -21.8, H: 12.5, b: 4 })"),
 ("ayunan(T, 1.9, 5.0, -14.4, 3.9)","ayunan(T, 4.5, 5.6, -20.6, 4.5)"),
 ("rm(6.7, -13.4, -.50, 1.05,","rm(7.6, -12.2, -.62, 1.0,"),
])
# Arus: tebing berlumut dengan air terjun ramping, bukan kotak-kotak
s=open('w/arus.js').read(); a=s.index("    // teras air terjun"); b=s.index("    const ph = D.bentuk")
s=s[:a]+'''    // teras air terjun: tebing hijau bertingkat; tiap undakan punya beberapa air terjun ramping
    const L0 = [0, 7, 15, 25, 38, 54, 72], dasar = (x, z) => jepit((-z - 36 + 12 * (fb(x * .05 + 4, z * .02, 2, 3) - .5) * 2 + abs(x + 2) * .24 + 2.2 * (fb(x * .35, 7, 1, 3) - .5)) / 14, 0, 6), undak = (x, z) => { const t = dasar(x, z), i = Math.min(5, Math.floor(t)), f = t - i; return t <= 0 ? -1 : L0[i] + (L0[i + 1] - L0[i]) * halus(0, .17, f) * (1 + .05 * fb(x * .3, i)) + (f < .26 && f > .14 ? .4 : 0); };
    const jatuh = (x, z, y) => { const i = Math.min(5, Math.floor(dasar(x, z))), S = 9 + 3.2 * i, g = (.5 + i * .31) * S, k = Math.round((x + g) / S), c = k * S - g + (fb(k * 3.7, i * 5.1) - .5) * S * 1.2, w = (.7 + 2.0 * fb(k * 1.9 + 4, i * 2.3) ** 1.5) * (1 + .32 * i); return abs(x - c + .5 * (fb(y * .35, k, 0, 2) - .5)) - w * (1 + .16 * fb(y * .5, k + 9)); };
    const T = D.rupa().cat('#76806c', { pola: 'tebing', kasar: .9, ragam: 0 }); T.permukaan(420, 300, (u, v) => { const z = -28 - 118 * v, x = (u - .5) * (54 + 175 * v); return [x, undak(x, z) + (fb(x * .25, z * .25, 1, 3) - .5) * .8, z]; }, { uvf: (u, v, p) => [p[0] * .45, p[1] * .45], w: (u, v, p, n) => { const j = jatuh(p[0], p[2], p[1]), cur = n[1] < .78; return j < 0 ? aduk(hex('#e8fbff'), hex('#8fd4e6'), jepit(-j * .7)) : cur ? aduk(hex('#7a8470'), hex('#4c7a44'), halus(.42, .60, fb(p[0] * .22, p[1] * .30, 5, 3))) : hex('#5f9a48'); }, k: (p, n) => { const j = jatuh(p[0], p[2], p[1]); return j < 0 ? 24 : n[1] < .78 ? 1 : 16; } });
'''+s[b:]
s=s.replace("x, z, y: undak(x, z), t, j: jatuh(x, z) }; }).filter((p) => p.y > 0 && p.t > .2 && (p.j < .42 || p.t < .27))","x, z, y: undak(x, z), t, j: jatuh(x, z, undak(x, z)) }; }).filter((p) => p.y > 0 && p.t > .13 && p.t < .60 && p.j > .5)").replace("[...Array(420)]","[...Array(1100)]")
open('w/arus.js','w').write(s)
