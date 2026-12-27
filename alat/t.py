import sys
E='kk/engine/'
def ed(f,a,b):
    s=open(E+f).read(); assert s.count(a)==1,(s.count(a),a[:90]); open(E+f,'w').write(s.replace(a,b))
ed('tangan3d.js',"mekar: J([[4, 10, 24], [8, 14, 5], [6, 14, -14], [2, 14, -32]], [66, 6, 6], [90, -14, 0])","mekar: J([[2, 10, 26], [10, 16, 4], [8, 18, -18], [4, 18, -40]], [70, 4, 4], [-90, 16, -16])")
ed('jurus.js',"tl: [34, 158], tr: [-6, 80], zl: 25,","tl: [33, 157], tr: [-6, 80], zl: 31,"); ed('jurus.js',"besarL: .75","besarL: 1.05")
ed('benangjari.js',".62 * dn","  .52 * dn"); ed('benangjari.js',"1.55 * (1","1.35 * (1")
