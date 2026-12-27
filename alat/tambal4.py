import os
os.chdir('/home/user/kartun-kisah/engine/dunia')
def ganti(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
s=open('w/arus.js').read(); a=s.index("    const jatuh = (x, z, y) =>"); b=s.index("\n",a)
s=s[:a]+"""    const AT = [[-1.2, 2.7], [10.5, 1.0], [-12.5, 1.3], [21.5, 1.5], [-23, 1.1], [4.9, .55]], jatuh = (x, z, y) => { const i = Math.min(5, Math.floor(dasar(x, z))), Z = (7 - z) / 45; let m = 9; AT.forEach(([X, w], k) => { const c = (X + (fb(k * 3.7, i * 5.1) - .5) * 3.4) * Z, W = w * Z * (.62 + .85 * fb(k * 1.9 + 4, i * 2.3 + 1)); m = min(m, abs(x - c + .7 * (fb(y * .30, k, 0, 2) - .5)) - W * (1 + .22 * (fb(y * .5, k + 9) - .5))); }); return m; };"""+s[b:]
open('w/arus.js','w').write(s)
ganti('w/kawah.js',[("kabut: { warna: '#c44c28', kuat: .60, rapat: .0068, tinggi: .02, maks: .93, silau: .9 }","kabut: { warna: '#a43c26', kuat: .52, rapat: .0034, tinggi: .02, maks: .90, silau: 1.0 }"),("G.cat('#ff9a3c', { nyala: 5, ragam: .3 }); for (let i = 0; i < 90; i++)","G.cat('#ff9a3c', { nyala: 5, ragam: .3 }); for (let i = 0; i < 190; i++)"),("v = 34 * t + 8;","v = 60 * t + 6;"),("128 + 66 * t * (1.3 - t) * (.5 + .8 * q())","126 + 190 * t * (1.15 - t) * (.35 + .9 * q())")])
ganti('w/dlaga.js',[("i = min(11, floor(t))","i = min(15, floor(t))"),("1.0 * (i + halus(0, .14, f)) * (1 + .035 * i)","1.45 * (i + halus(0, .14, f)) * (1 + .055 * i)"),("- max(0, t - 12) * .25","- max(0, t - 16) * .5"),("[[-130, -300, 90, 74, 1], [110, -320, 110, 92, 2], [-10, -390, 120, 78, 3], [210, -390, 110, 80, 4], [-240, -390, 120, 86, 5]]","[[-120, -300, 100, 118, 1], [96, -320, 116, 150, 2], [-20, -390, 130, 172, 3], [210, -390, 110, 130, 4], [-240, -390, 120, 140, 5]]")])
