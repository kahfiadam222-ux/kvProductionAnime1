E='kk/engine/'
def r(f,a,b,n=1):
    s=open(E+f).read(); assert s.count(a)==n,(f,s.count(a),a[:60]); open(E+f,'w').write(s.replace(a,b))
r('rambut3d.js',"function lukisRambut(w, t, n, kilau = .36, seed = 1) { const kunci = [w, t, n, kilau].join();","/** Warna ujung helai ketiga (rambut.u), dikenali lewat warna pangkalnya. */\nconst UJUNG = new Map();\nfunction lukisRambut(w, t, n, kilau = .36, seed = 1) { const uj = UJUNG.get(w), kunci = [w, t, n, kilau, uj].join();")
r('rambut3d.js',"g.addColorStop(.62, campurW(w, t, .35)); g.addColorStop(1, campurW(w, t, .85));","if (uj) { g.addColorStop(.42, campurW(w, t, .75)); g.addColorStop(.66, t); g.addColorStop(1, uj); } else { g.addColorStop(.62, campurW(w, t, .35)); g.addColorStop(1, campurW(w, t, .85)); }")
r('hiasan.js',"const g = sarungKatana(w), ht = bahan(lilit","const ht = bahan(lilit"); r('hiasan.js',"m.quaternion.copy(q); m.userData.gagangPinggang = 1; L.push(m); };","m.quaternion.copy(q); L.push(m); };"); r('hiasan.js',"em, 22.4); return G(g, ...L); };","em, 22.4); return G(...L); };")
r('hiasan.js',"""benda: [P_(-PI * .40, katanaPinggang(p.w2, '#e9e4f4'), { ayun: .2, y: 7.6 }), P_(-PI * .50, katanaPinggang(p.w2, '#2a2350'), { ayun: .22, y: 3.6 }), P_(-PI * .60, katanaPinggang('#c9c4dc', '#6a2a3c'), { ayun: .25, y: -.4 })] })""","""benda: [[.40, p.w2, '#e9e4f4', 7.6], [.50, p.w2, '#2a2350', 3.6], [.60, '#c9c4dc', '#6a2a3c', -.4]].flatMap(([a, w, l, y]) => [P_(-PI * a, sarungKatana(w), { ayun: .2, y }), P_(-PI * a, katanaPinggang(w, l), { ayun: .2, y, gagang: 1 })]) })""")
r('hiasan.js',"luar = new T.Group(); luar.add(g);","luar = new T.Group(); luar.add(g); if (q.gagang) luar.userData.gagangPinggang = 1;")
r('bentuk.js',"rambut: { gaya: 'jabrik', w: '#ecd68c', t: '#fff3c8' }","rambut: { gaya: 'jabrik', w: '#a898de', t: '#f4f1ff', u: '#a4e8c4' }")
s=open(E+'bentuk.js').read(); i=s.index("  guntur: {"); j=s.index("\n",i); l=s[i:j]; l2=l.replace("w: '#ffffff', t: '#d8ccff'","w: '#bfb2f4', t: '#ffffff', u: '#9df5cb'"); assert l!=l2; open(E+'bentuk.js','w').write(s[:i]+l2+s[j:])
s=open(E+'gaya.js').read(); i=s.index("jubahBadai: (p, o)"); t=s[i:]
def q(a,b):
    global t; assert a in t,a; t=t.replace(a,b,1)
q("k.fillRect(x ? x - 6 : 48, 0, 7, 512); }","k.fillRect(x ? x - 6 : 48, 0, 7, 512); k.fillStyle = '#8fdcb6'; k.fillRect(x ? x - 14 : 58, 0, 4, 512); }")
q("k.fillRect(x, 0, 16, 512); }","k.fillRect(x, 0, 16, 512); k.fillStyle = '#8fdcb6'; k.fillRect(x ? x - 9 : 21, 0, 4, 512); }")
q("blok(k, un, 452, 12);","blok(k, '#8fdcb6', 456, 7);")
open(E+'gaya.js','w').write(s[:i]+t)
