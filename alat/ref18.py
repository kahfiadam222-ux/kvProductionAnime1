def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]); return s.replace(a,b)
E='kk/engine/'
s=open(E+'magma.js').read()
s=ganti(s,"[[c, 1.45, -.42, 1], [c, 1, -.12, 1], [g, 1.05, -.16, .85], [c, .55, .14, 1], [g, .5, .10, .9]]","[[c, 1.5, -.62, 1], [c, 1, -.36, 1], [g, 1.1, -.44, .55], [c, .5, -.10, 1], [g, .42, -.14, .60]]")
s=ganti(s,"rgba(suhu(.80 * panas * kd), .8)","rgba(suhu(.66 * panas * kd), .7)"); s=ganti(s,"rgba(suhu(.62 * panas), 1)); pol(g","rgba(suhu(.54 * panas), 1)); pol(g")
s=ganti(s,"rgba(suhu(p * panas), min(1, p)); g.beginPath(); g.ellipse","rgba(suhu(p * .72 * panas), min(1, p) * .8); g.beginPath(); g.ellipse")
open(E+'magma.js','w').write(s)
s=open(E+'jurus.js').read(); assert s.count("dua: 1, th: -.62, hy: 5")==2
s=s.replace("dua: 1, th: -.62, hy: 52","dua: 1, th: -.24, hy: 56").replace("dua: 1, th: -.62, hy: 53","dua: 1, th: -.24, hy: 57"); open(E+'jurus.js','w').write(s)
s=open('evolusi.html').read(); s=ganti(s,"{ dua: 1, th: -.62, hy: 52 }","{ dua: 1, th: -.24, hy: 56 }"); s=ganti(s,"q.moveTo(48, -75); q.lineTo(48, -1);","q.moveTo(40, -75); q.lineTo(40, -9); q.lineTo(48, -1);")
# pohon mengecil
s=ganti(s,"PI / 2 + .04, 36, 7, 0)","PI / 2 + .04, 32, 6.4, 0)")
s=ganti(s,"Y = max(1.2 + e * 2.4,","Y = max(-3 + ((e * 53) % 1) * 7,"); open('evolusi.html','w').write(s)
