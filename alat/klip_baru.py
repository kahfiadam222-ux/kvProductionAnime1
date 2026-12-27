import re
for f in ['evolusi','evolusi_air','evolusi_naira']:
    s=open(f+'.html').read(); 
    if 'null, (t) => lin(s.hd, t)' not in s:
        a="v + 900 * exp(-(((t - b) / .28) ** 2)), 0)])"; assert s.count(a)==1,f; s=s.replace(a,a[:-1]+", null, (t) => lin(s.hd, t))"); s=s.replace("{ fase: s.id.length }","{ id: s.id, fase: s.id.length }")
    open(f+'.html','w').write(s)
s=open('evolusi_naira.html').read(); i=s.index(" { id: 'bayu'"); j=s.index("}];\nlet tA")
e=""" { id: 'mira', nm: 'Emma', w: '#b9cff5', T: 10.6, tanah: ['#2a3040','#0e1119'], langit: ['#0b0e16', '#2f3a55', '#9fb2d6'], hd: [[0, -190], [.95, 62], [1.7, 62], [2.4, 52], [3.1, 40], [3.7, 400], [4.4, 400], [5.2, 432], [5.6, 404], [6.4, 410], [7.0, 436], [7.7, 448], [8.4, 446], [10.6, 438]],
   pose: [[0, 'diam'], [1.0, 'diam'], [1.5, 'siagaKembar'], [2.05, 'silangKembar', { hy: 74 }], [2.32, 'silangKembar', { hy: 70 }], [2.42, 'bukaKembar', 1], [2.95, 'bukaKembar'], [3.35, 'tebasKiri', 1], [3.72, 'tebasKanan', 1], [4.2, 'tebasKanan'], [4.9, 'silangKembar', { hy: 76 }], [5.26, 'silangKembar', { hy: 72 }], [5.36, 'bukaKembar', 1], [5.95, 'bukaKembar', { hy: 54 }], [6.5, 'siagaKembar'], [7.45, 'silangKembar', { hy: 78 }], [7.66, 'silangKembar', { hy: 74 }], [7.95, 'duaKatana', { cepat: 1 }], [10.6, 'duaKatana', { hy: 72.5, kp: .19 }]],
   bentuk: [[2.40, 1], [5.34, 2], [7.72, 3]], nyala: [[0, .2], [1.8, .4], [2.4, 1], [3.1, .6], [3.7, .9], [4.6, .55], [5.34, 1], [6.3, .55], [7.6, .9], [8.0, 1], [10.6, .7]], kam: [[0, 5.9, 540], [1.6, 5.7, 540], [2.5, 4.9, 480], [4.4, 4.9, 480], [5.4, 4.7, 480], [6.6, 5.1, 520], [8.0, 4.6, 540], [10.6, 4.9, 540]] """
s=s[:i]+e+s[j:]; s=s.replace("bayu: 'Penari kipas serigala angin'","mira: 'Pendekar cermin'"); open('evolusi_emma.html','w').write(s)
for n in ['emma']:
    m=open('evolusi_naira.mjs').read().replace('evolusi_naira.html','evolusi_emma.html'); open('evolusi_emma.mjs','w').write(m)
s=open('pamer_r.html').read()
s=s.replace("'Anggar cermin'","'Pendekar cermin'").replace("bayu: 'tendangLangit' }","bayu: 'tendangLangit', mira: 'duaKatana' }").replace("tirta: 36, bayu: 84 }","tirta: 36, bayu: 84, mira: 86 }").replace("tirta: 4.1, bayu: 5.6 }","tirta: 4.1, bayu: 5.6, mira: 5.0 }").replace("{ fase: id.length * 1.7 }","{ id, fase: id.length * 1.7 }").replace("luwes(JW, u)","luwes(JW, u, { id: 'wira' })").replace("luwes(JG, u)","luwes(JG, u, { id: 'guntur' })")
a="1700 * halus(.45, .85, t)]);"; assert s.count(a)==1; s=s.replace(a,"1700 * halus(.45, .85, t)], null, (u) => hdp(i, u));"); open('pamer_r.html','w').write(s)
a=open('naira_audio.py').read(); i=a.index("put('kibas',.2"); j=a.index("SRD=")
a=a[:i]+"""put('kibas',.2,.35,.6); put('hisap',2.0,.45,.5); put('desing',2.38,.75,.7); put('pecah' if 'pecah' in globals().get('T',{}) else 'denting',2.42,.5,1.0); put('hampa',2.42,.55,1.0)
put('desing',3.33,.7,.6); put('kibas',3.36,.5,.6); put('desing',3.70,.8,.6); put('kibas',3.73,.6,.6); put('denting',3.8,.35,1.0)
put('hisap',4.95,.45,.5); put('desing_berat',5.32,.85,.7); put('kilatan',5.34,.4,.7); put('hampa',5.40,.7,1.1); put('gemuruh',5.45,.3,1.0)
put('hisap',7.3,.5,.5); put('gelegar',7.74,.45,1.5); put('desing',7.86,.75,.7); put('hampa',7.80,.6,1.3); put('denting',8.0,.45,1.2)
"""+a[j:].replace('naira.wav','emma.wav'); open('emma_audio.py','w').write(a)
