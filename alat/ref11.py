def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]); return s.replace(a,b)
E='kk/engine/'
def ed(f,L):
    s=open(f).read()
    for x in L: s=ganti(s,*x)
    open(f,'w').write(s)
ed(E+'petarung.js',[("[g] || 52, { berat: 430, angin: 1.4, kaku: .005 });","[g] || 52, { berat: 430, angin: 1.4, kaku: g === 'kuncirDua' ? .0006 : .005 });"),
 ("[[...dk(-7, 12), -1, .35], [...dk(-6, 13), -1, .5]]","[[...dk(-6, 12), -.7, -.5], [...dk(-5, 13), -.6, -.6]]"),("w2: '#a9a6d6'","w2: '#c9c5ec'")])
ed(E+'hiasan.js',[("[[-4, -30], [-4, -14], [-4, 4]].map(","...[[-4, -30], [-4, -14], [-4, 4]].map("),
 ("q.rotation.x = r; q.scale.setScalar(.82);","q.rotation.set(r, PI / 2, 0); q.scale.setScalar(1.02);"),
 ("30 + 50 * cos(r), 50 * sin(r)","30 + 53 * cos(r), 53 * sin(r)")])
ed(E+'rambut3d.js',[("ujung: () => -36, juntai: tab([[0, 14], [56, 17], [78, 12]])","ujung: () => -36, juntai: tab([[0, 6], [56, 8], [78, 6]])"),("juntai: () => 14, off0: 1.05, off1: 1.22","juntai: () => 7, off0: 1.05, off1: 1.24"),("juntai: tab([[46, 9], [80, 13], [180, 12]])","juntai: tab([[46, 4], [80, 6], [180, 6]])")])
