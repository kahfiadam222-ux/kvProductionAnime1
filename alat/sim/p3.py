E='kk/engine/'
def ed(f,R):
    s=open(f).read()
    for a,b in R:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
ed(E+'roh.js',[
 ("g ? this.cG[0] : this.cT[0], g ? this.cG[1] : this.cT[1], g ? 0 : .04 + .10 * mo); }","this.trg(g, n)[0], this.trg(g, n)[1], g ? 0 : .06 * mo); }"),
 ("(ac(i + c) - .5) * 1.2, this.cT[0], this.cT[1], .05 + .12 * mo); }","(ac(i + c) - .5) * 1.2, this.tr[2][0], this.tr[2][1], .06 * mo); }"),
 ("this.cG = [rt(w[0], w[1], .25), w[0].map((v) => v * .35)]; }","this.cG = [rt(w[0], w[1], .25), w[0].map((v) => v * .35)]; const kl = (q, k) => q.map((v) => v * k); this.tr = [0, 1, 2, 3, 4].map((i) => { const k = .46 + .12 * i; return [kl(this.cT[0], k), kl(this.cT[1], k)]; }); this.trG = [0, 1, 2, 3, 4].map((i) => [kl(this.cG[0], .6 + .15 * i), this.cG[1]]); }\n  /** Terang gumpalan menurut arah permukaannya, supaya otot dan punggung roh tetap terbaca. */\n  trg(g, n) { const l = max(0, min(4, Math.round(2 + 2.4 * (-.35 * n.x + .80 * n.y + .30 * n.z)))); return (g ? this.trG : this.tr)[l]; }"),
])
ed(E+'rohair.js',[
 ("float H = rk(p * 1.5);","float H = rk(p * .95);"),("- gr * 5.5)","- gr * 3.4)"),("rk(p * 7.)","rk(p * 4.5)"),
 ("12 + 20 * u, .12 + .85 * u, (i + c) % 6, .46 *","20 + 30 * u, .55 + .44 * u, (i + c) % 6, .20 *"),
])
