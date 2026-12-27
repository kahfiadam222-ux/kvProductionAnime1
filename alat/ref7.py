def rd(f): return open(f).read()
def wr(f,s): open(f,'w').write(s)
def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]); return s.replace(a,b)
E='kk/engine/'
s=rd(E+'jurus.js')
s=ganti(s,"tl: [30, 88], zr: 16, zl: 4,","tl: [20.5, 110], zr: 16, zl: 4,")
s=ganti(s,"tr: [22, 118], tl: [2, 79], zr: 5, zl: 24, er: [-.1, -1, .55, 1]","tr: [24, 125], tl: [2, 79], zr: 4, zl: 24, er: [.1, -1, .30, 1]")
s=ganti(s,"tl: [20, 160], tr: [-4, 86], zl: 11,","tl: [21, 157], tr: [-4, 86], zl: 13,"); s=ganti(s,"toleh: -.75,","toleh: -1.1,")
wr(E+'jurus.js',s)
s=rd(E+'rambut3d.js'); s=ganti(s,"GAYA.sanggulRendah = () => [GAYA.ikatan(4)[0],","GAYA.sanggulRendah = () => [DASAR(), { ...GAYA.ikatan(34)[0], off0: 1.09, off1: 1.06 },"); s=ganti(s,"sanggulPoni: 2, kuncirPoni: 2,","sanggulPoni: 2, sanggulRendah: 0, kuncirPoni: 2,"); wr(E+'rambut3d.js',s)
s=rd(E+'gaya.js'); s=ganti(s,"H.position.set(11.5, 13.0, -3); H.rotation.z = .62;","H.position.set(9.6, 9.6, -3); H.rotation.z = .50; H.scale.setScalar(1.22);"); wr(E+'gaya.js',s)
s=rd(E+'hiasan.js'); s=ganti(s,"0, -19, 0)); return G(g); };","0, -19, 0)); g.rotation.z = -.25; return G(g); };"); wr(E+'hiasan.js',s)
