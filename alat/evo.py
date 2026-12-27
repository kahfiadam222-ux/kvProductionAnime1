import re
E='kk/engine/'
def ed(f,L):
    s=open(E+f).read()
    for a,b,*n in L:
        assert s.count(a)==(n[0] if n else 1),(f,s.count(a),a[:100]); s=s.replace(a,b)
    open(E+f,'w').write(s)
s=open(E+'tubuh3d.js').read(); print(s.count('SENJATA[d.senjata]'),s.count('UKUR[d.senjata]'))
s=s.replace('SENJATA[d.senjata]','SENJATA[d.rupa || d.senjata]').replace('UKUR[d.senjata]','{ ...UKUR, ...UKUR_EVO }[d.rupa || d.senjata]').replace("import { AuraBenang }","import { UKUR_EVO } from './senjataEvo.js'; import { AuraBenang }",1)
i=s.index('A.roh.atur('); print(s[i-120:i+200]); s=s.replace('A.roh.atur(','A.roh.tg2 = TG[0], A.roh.atur(',1) if s[i-1]!=')' else s.replace('A.roh.atur(','(A.roh.tg2 = TG[0], A.roh).atur(',1)
open(E+'tubuh3d.js','w').write(s)
s=open(E+'petarung.js').read(); s=s.replace('SENJATA[d.senjata]','SENJATA[d.rupa || d.senjata]'); open(E+'petarung.js','w').write(s)
ed('bentuk.js',[("if (!n || !S.d.wj) return alat(S);","if (!n || !S.d.wj) return alat(S); if (S.d.rupa) { if (/busur|cambuk/.test(s)) return alat(S); const z = n > 2 ? 1.1 : 1; return S.di(S.p, S.a, () => { for (const k of [S.c, S.g]) k.scale(z, z); alat({ ...S, p: [0, 0], a: 0 }); }); }")])
s=open(E+'bentuk.js').read().split('\n')
M={'guntur':('ninja','nodachiPetir'),'bara':('muaythai','pedangTungku'),'bayu':('pelaut','cakramAngin'),'wira':('samurai','gadaMeteor'),'salju':('arktik','glaiveGletser'),'surya':('mesir','busurFajar'),'malam':('gotik','sabitGerhana'),'rimba':('hutan','tombakTanduk'),'kawah':('capoeira','trisulaIblis'),'mira':('anggar','pedangFaset'),'upas':('penyihir','sabitRantai'),'baja':('robotkuno','borUap'),'liuk':('taekwondo','cambukBilah'),'dalang':('penyihir','jarumTakdir'),'gema':('modern','pedangPrisma')}
for k,(g,r) in M.items():
    n=[i for i,l in enumerate(s) if l.startswith(f'  {k}: {{ nama:')][0]; assert s[n].count('k2: {')==1,k
    ek=", kepalaIkut: 'serigalaAngin'" if k=='bayu' else ", kepalaIkut: 'tandukMagma'" if k=='kawah' else ''
    s[n]=s[n].replace('k2: {',f"k2: {{ gaya: '{g}', rupa: '{r}'{ek},")
open(E+'bentuk.js','w').write('\n'.join(s))
ed('gaya.js',[("C.npc = npc; return C; };","C.npc = npc; if (d.kepalaIkut) C.kepala = GAYA_BAJU[d.kepalaIkut](d.badan, { npc: 0, i: 0, b: d.bentuk || 0, kulit: d.kulit || '#fbe3cd' }).kepala; return C; };")])
# benang jari ungu tipis
s=open(E+'benangjari.js').read(); s=s.replace("W1 = '#8ffbe0', W2 = '#22c9b4'","W1 = '#f1eaff', W2 = '#a58be8'"); a="const c = cos(a) * r(i / N), s = sin(a) * r(i / N)"; 
s=s.replace("const a = j / M * TAU, c = cos(a) * r(i / N), s = sin(a) * r(i / N)","const a = j / M * TAU, rr = r(i / N) * .34, c = cos(a) * rr, s = sin(a) * rr"); assert '.34' in s; open(E+'benangjari.js','w').write(s); i=s.index('o.u.'); print(s[i-200:i+500])
ed('auraBenang.js',[("p.lerp(V(tg.x + 3","p.lerp(V((g2 = i % 2 && this.tg2 ? this.tg2 : tg).x + 3"),("tg.y + 5 * u, tg.z","g2.y + 5 * u, g2.z"),("P = []; for (let j = 0; j <= h.n","P = []; let g2 = tg; for (let j = 0; j <= h.n")])
ed('gaya.js',[("celana: { r: [6.0, 6.4, 6.2], s: .985","celana: { r: [5.6, 5.4, 4.7], s: .975")])
ed('jurus.js',[("  duaKatana: P({","  jaringBenang: P({ hx: 0, hy: 75, cd: -.05, kp: .05, kl: [-5, 0], kr: [9, 0], zkl: 24, zkr: 28, tl: [7, 78], tr: [13, 92], zl: 35, zr: 44, jl: 'mekar', jr: 'mekar', simpan: 1, alis: .1, mata: 1.0, mulut: .22, th: 0 }),\n  duaKatana: P({")])
