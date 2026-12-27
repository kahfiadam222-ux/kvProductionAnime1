p='bahan.js'; s=open(p).read()
def ganti(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
s=ganti(s,"rt=smoothstep(.05,.0,abs(c-.5)), hl=f3(P*4.7); a*=(.50+.95*s)*(.80+.42*hl)*(1.-.55*rt);","rt=smoothstep(.030,.0,abs(c-.5))*smoothstep(.46,.60,f3(P*.7+40.)), hl=f3(P*4.7); a*=(.50+.95*s)*(.80+.42*hl)*(1.-.45*rt);")
s=ganti(s,"step(.62,v.z), s=f3(P*2.6); a*=(.58+.80*s)*(.85+.3*b2); a=mix(a,vec3(dot(a,vec3(.33)))*vec3(1.5,1.42,1.32),bt*.8);","step(.80,v.z), s=f3(P*2.6); a*=(.58+.80*s)*(.85+.3*b2); a=mix(a,a*1.28+vec3(dot(a,vec3(.12))),bt*.7);")
s=ganti(s,"  else if (k==22) {","  else if (k==25) { vec2 w=vec2(1.15); float q=pudar(.4,u); vec2 b=u/w, id=floor(b), f=fract(b), d=min(f,1.-f)*w; float g=smoothstep(.004,.016,min(d.x,d.y)), t=ak(vec3(id,6.)), s=f3(P*1.1+t*9.)*3.4, v=pow(1.-abs(sin((P.x*.8+P.z*.6+s)*1.7)),10.); a*=(.86+.20*t)*(.92+.14*b1); a=mix(a,a*vec3(.66,.62,.60),v*.55); a*=mix(1.,mix(.42,1.,g),q); r=mix(.16,.46,b1)+(1.-g)*.3; h=g*.006*q; }\n  else if (k==22) {")
open(p,'w').write(s)
p='rupa.js'; s=open(p).read(); s=ganti(s,"lapis: 23, terjun: 24 }","lapis: 23, terjun: 24, ubin: 25 }"); open(p,'w').write(s)
p='tempat.js'; s=open(p).read()
s=ganti(s,"  /** Sebar titik acak","""  /** Lembar air di ketinggian y; warnanya mengikuti dalamnya dasar. */
  air({ y = 0, dangkal = '#58c4b8', dalam = '#0e5a78', X = 13, Z0 = 2, Z1 = 500, alir = .3, jurang = 1.6, w } = {}) { const a = hex(dangkal), b = hex(dalam), R = this.rupa('lantai').cat(dangkal, { pola: 'air', kasar: .05, logam: alir, ragam: 0 }), H = this.h; R.permukaan(150, 170, (u, v) => { const Z = Z0 * pow(Z1 / Z0, v); return [campur(-X, X, u) * Z / DK, y, DK - Z]; }, { w: (u, v, p) => (w ? w(p[0], p[2]) : aduk(a, b, jepit((y - (H ? H(p[0], p[2]) : -jurang)) / jurang))) }); return R; }
  /** Sebar titik acak""")
open(p,'w').write(s)
