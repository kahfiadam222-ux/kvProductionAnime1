import re
def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]); return s.replace(a,b)
E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for x in L: s=ganti(s,*x)
    open(E+f,'w').write(s)
ed('rambut3d.js',[("...s }); L.push(q);","...s }); if (gaya === 'belahDua') q.mesh.scale.z = -1; L.push(q);"),
 ("juntai: (a) => tab([[52, 6], [90, 13], [180, 20]])(a > 180 ? a - 360 : a), off1: 1.34","juntai: (a) => tab([[52, 12], [90, 20], [180, 26]])(a > 180 ? a - 360 : a), off1: 1.46"),
 ("off0: 1.07, off1: 1.52, naik: 1,","off0: 1.07, off1: 1.68, naik: 2,"),("off0: 1.10, off1: 1.54, naik: 5,","off0: 1.10, off1: 1.72, naik: 8,"),("off0: 1.11, off1: 1.56, naik: 5,","off0: 1.11, off1: 1.74, naik: 8,"),("off0: 1.08, off1: 1.42, acak: .7","off0: 1.08, off1: 1.60, acak: .7")])
s=open(E+'hiasan.js').read()
s=ganti(s,"[3.2, -l, z * 2]], 5.6, [p.w2, p.w2])","[3.2, -l, z * 2]], 6.6, [p.w2, p.w2], { lebar: () => 1 })") if re.search(r"o\.lebar\(",open(E+'gaya.js').read()) else ganti(s,"[3.2, -l, z * 2]], 5.6,","[3.2, -l, z * 2]], 9,")
s=ganti(s,"if (op < 1) { m.transparent = true; m.opacity = op; m.depthWrite = false; } return new T.Mesh(g, m); }","m.transparent = true; m.opacity = op; m.depthWrite = false; const q = new T.Mesh(g, m); q.renderOrder = 5 + r0(r); return q; }")
s=ganti(s,"const lidahApi = (z = 1) => { const L","const lidahApi = (z = 1) => { const r0 = (r) => 5 - r; const L")
s=ganti(s,"L(4.4, 21, '#f0300e', 0, .62), L(3.2, 15, '#ff7a14', .8, .75), L(1.9, 9, '#ffd84a', 1.6, 1)","L(6.0, 25, '#ff4210', -1, .70), L(4.6, 18, '#ff8c1a', -.2, .85), L(3.0, 11, '#ffe060', .6, .98)")
open(E+'hiasan.js','w').write(s)
s=open(E+'bentuk.js').read(); s=ganti(s,"w: '#ff5a1a', t: '#ffe07a', w2: '#ffd070'","w: '#f0300c', t: '#ffc04a', w2: '#ff9a20'"); open(E+'bentuk.js','w').write(s)
