import json
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert a in s,(p,a[:70]); s=s.replace(a,b,1)
    open(p,'w').write(s)
cmd=None
for l in open('/root/.claude/projects/-home-user/70102fbd-ed10-501e-87f2-ca33983499f8.jsonl'):
    if 'const siapFilm = async' in l:
        for c in (json.loads(l).get('message',{}).get('content') or []):
            if isinstance(c,dict) and c.get('type')=='tool_use': cmd=c['input'].get('command') or cmd
        if cmd: break
i=cmd.index("ed('sinema.js',["); j=cmd.index("\nE\n",i); blk=cmd[i:j]
blk=blk.replace('''("const q = proyeksi(C, w.x(t),","if ((o.sampai''','''("const o = w.o, z = o.z || 0, q = proyeksi(C, w.x(t),","const o = w.o; if ((o.sampai''').replace("continue; const q = proyeksi(C, w.x(t),","continue; const z = o.z || 0, q = proyeksi(C, w.x(t),").replace(''' ("const w of A.warga) { const o = w.o,","const w of A.warga) { const o = w.o,"),\n''','')
exec(blk)
ed('dunia/peta.js',[("dur: 8.2, f: (t) => { const pecah = t < 4.4 ? .012 * halus(3.4, 4.2, t) : .012 + .62 * halus(4.3, 7.6, t), retak = halus(2.6, 4.0, t) * (1 - .92 * halus(5.0, 7.4, t))","dur: 9, f: (t) => { const pecah = t < 2.85 ? .012 * halus(1.9, 2.7, t) : .012 + .62 * halus(2.8, 6.6, t), retak = halus(1.4, 2.7, t) * (1 - .92 * halus(3.8, 6.2, t))"),("halus(.0, 3.4, t)), 205, halus(4.2, 7.8, t))","halus(.0, 2.4, t)), 205, halus(2.6, 7.4, t))"),("halus(0, 3.2, t)), 285, halus(4.2, 7.8, t))","halus(0, 2.4, t)), 285, halus(2.6, 7.4, t))"),("halus(4, 7, t))], fov: 52","halus(2.6, 6, t))], fov: 52"),
("dlaga: { dur: 3.4, f: (t) => { const u = halus(0, 3.3, t)","lintas: { dur: 2, f: (t) => { const a = .5 + t * .06; return { S: { pecah: .632, retak: 0, t: t + 9 }, kam: { dari: [sin(a) * 175, 150 - t * 6, cos(a) * 175], ke: [0, -2, 10], fov: 50, n: 1 } }; } },\n  dlaga: { dur: 4, f: (t) => { const u = halus(0, 3.8, t)")])
