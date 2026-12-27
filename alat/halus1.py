import re
E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:110]); s=s.replace(a,b)
    open(E+f,'w').write(s)
ed('watak.js',[("return ({ ...M","return ({ ...M") if 0 else ("export const mataDari = (d) => ({ ...M, ...MATA[d.jenisMata || WATAK[d.id]?.[0] || 'biasa'] });","/** Sifat mata dilebihkan sedikit (T) supaya tetap terbaca di layar ponsel. */\nconst T = 1.32; export const mataDari = (d) => { const q = { ...M, ...MATA[d.jenisMata || WATAK[d.id]?.[0] || 'biasa'] }; for (const k of ['s', 'i', 'al']) q[k] *= T; q.l = Math.min(.82, q.l * 1.3); q.b = 1 + (q.b - 1) * T; q.ir = 1 + (q.ir - 1) * T; return q; };")])
s=open(E+'tubuh3d.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]); s=s.replace(a,b)
r("function ototBadan(k, X, Y, f, terang) {","function ototBadan(k, X, Y, f, terang, cw) { if (cw) { /* wanita: garis tengah perut dan lekuk pinggang yang lembut saja */ k.save(); k.filter = 'blur(6px)'; k.lineCap = 'round'; for (const [L, lb, w, a] of [[[[0, .52], [0, .10]], 8, terang || '#3a1c1c', .30], ...[1, -1].flatMap((s) => [[[[s * 30, .50], [s * 25, .32], [s * 22, .10]], 9, terang || '#3a1c1c', .26], [[[s * 10, .605], [s * 30, .585], [s * 52, .64]], 12, terang || '#3a1c1c', .34], [[[s * 24, .80], [s * 36, .79]], 26, terang || '#ffffff', .24]])]) { k.globalAlpha = a * min(1, f * 1.4); k.strokeStyle = w; k.lineWidth = lb; k.beginPath(); L.forEach((p, i) => k[i ? 'lineTo' : 'moveTo'](X(p[0]), Y(p[1]))); k.stroke(); } k.restore(); return; }")
r("(d.proporsi?.sp ?? 1)), C.ototTerang)","(d.proporsi?.sp ?? 1)), C.ototTerang, d.cewek)")
r("? .55 : .85) : 0, mp","? .6 : 1.12) : 0, mp")
r("nm = i ? st.jr : st.jl, q0 = uraiJari(nm,","nm = (i ? st.jr : st.jl) ?? (!i && d.senjata === 'busur' && !(st.simpan > .5) && !st.lepasL ? 'genggam' : undefined), q0 = uraiJari(nm,")
open(E+'tubuh3d.js','w').write(s)
