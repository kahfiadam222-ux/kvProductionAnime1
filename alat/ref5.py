def rd(f): return open(f).read()
def wr(f,s): open(f,'w').write(s)
def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
E='kk/engine/'
s=rd(E+'busana3d.js'); s=ganti(s,"susunGaya(C, { d, op, rg, akar, bdn }) { const P","susunGaya(C, { d, op, rg, akar, bdn }) { if (C.lembut) op = { ...op, ringan: 1, benang: null }; const P"); wr(E+'busana3d.js',s)
s=rd(E+'gaya.js')
for a in ["return { otot: .35, lengan","return { otot: .45, lengan","return { otot: .2, lengan","return { otot: 1.15, lengan"]: s=ganti(s,a,a.replace("{ otot","{ lembut: 1, otot"))
s=ganti(s,"pt = '#efeef0', K","pt = '#d9d7dd', K")
s=s.replace("lipatK(k, pt, 15, .2)","lipatK(k, pt, 15, .42)").replace("lipatK(k, pt, 13, .15)","lipatK(k, pt, 13, .36)").replace("lipatK(k, pt, 14, .26)","lipatK(k, pt, 14, .42)")
wr(E+'gaya.js',s)
s=rd(E+'petarung.js')
s=ganti(s,"badan: { jenis: 'silang', w: '#eceef5'","badan: { jenis: 'silang', w: '#d2d5e2'"); s=ganti(s,"ekor: { w: '#eceef5'","ekor: { w: '#d2d5e2'"); s=ganti(s,"badan: { jenis: 'silang', w: '#f4f4f7', w2: '#d4d4de'","badan: { jenis: 'silang', w: '#dadae3', w2: '#b9b9c9'"); s=ganti(s,"badan: { jenis: 'jubah', w: '#e4e9f6'","badan: { jenis: 'jubah', w: '#ccd3e8'"); wr(E+'petarung.js',s)
s=rd(E+'hiasan.js'); s=ganti(s,"g.rotation.set(.22, PI, 0)","g.rotation.set(-.22, PI, 0)"); s=ganti(s,"g.rotation.x = -.26; return G(g)","g.rotation.x = .24; return G(g)"); wr(E+'hiasan.js',s)
