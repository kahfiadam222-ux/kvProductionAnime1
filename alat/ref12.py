def ganti(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]); return s.replace(a,b)
import re
s=open('pamer_r.html').read()
s=ganti(s,"salju: 'caping'","salju: 'lariBunga'"); s=ganti(s,"salju: 88,","salju: 64,"); s=ganti(s,"salju: 6.6","salju: 5.4")
s=re.sub(r"(\['salju', *'[^']*', *)'[^']*'",r"\1'Penari pedang es'",s,count=1)
s=ganti(s,"RF[id] ? () => [-150, 0]","id === 'salju' ? (x, y, t) => [-120 - 900 * halus(.45, 1, t) * (1 + .18 * Math.sin(t * 7 + y * .03)), 260 * halus(.45, 1, t)] : RF[id] ? () => [-150, 0]")
open('pamer_r.html','w').write(s)
s=open('lembar_baju4.py').read(); s=ganti(s,"'Pengembara caping'","'Penari pedang'"); open('lembar_baju4.py','w').write(s)
