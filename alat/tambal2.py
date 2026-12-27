import re
def ganti(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
ganti('bahan.js',[
 # logam memantulkan langit yang lebih netral supaya emas tetap emas
 ("sk=mix(sk,pt.rgb,pt.a); }","sk=mix(sk,pt.rgb,pt.a); } if(m>.3&&vK!=17) sk=mix(sk,vec3(dot(sk,vec3(.3,.5,.2)))*vec3(1.12,1.0,.84),.78*m);"),
 # lumut dan salju tidak menempel di batu basah yang licin
 ("if (tutup.a>0. && vS.w<=0. &&","if (tutup.a>0. && vS.w<=0. && vS.x>.6 &&"),
 # kerikil tanah: lebih kecil, lebih jarang, lebih menyatu
 ("vec3 v=vor(P.xz*4.2); float bt=smoothstep(.34,.22,v.x)*step(.80,v.z), s=f3(P*2.6); a*=(.58+.80*s)*(.85+.3*b2); a=mix(a,a*1.28+vec3(dot(a,vec3(.12))),bt*.7);","vec3 v=vor(P.xz*7.5); float bt=smoothstep(.36,.20,v.x+.1*b2)*step(.90,v.z), s=f3(P*2.6); a*=(.58+.80*s)*(.85+.3*b2); a=mix(a,a*mix(.62,1.22,fract(v.z*37.)),bt*.7);"),
 ("h=s*.05+bt*.035; r=.96; }","h=s*.05+bt*.012; r=.96; }"),
])
ganti('w/basal.js',[("rapat: .0085, tinggi: .018, maks: .95, silau: .8","rapat: .0062, tinggi: .018, maks: .93, silau: .7"),("A.di(-13.5, 0, -48, { ry: .42 }, () => B.arca(A, { h: 25 })); A.di(16.5, 0, -66, { ry: -.40 }, () => B.arca(A, { h: 31 }));","A.di(-12.5, 1.5, -46, { ry: .38 }, () => B.arca(A, { h: 21 })); A.di(13.5, 1.5, -48, { ry: -.38 }, () => B.arca(A, { h: 21 })); A.cat('#b07a4a', { pola: 'balok' }); for (const s of [-1, 1]) A.di(s * 13, -1, -47, () => A.balok(23, 2.6, 16));")])
ganti('w/gerhana.js',[("bawah: '#c0708c', tanah: '#1c1230', silau: '#d080a0', kuat: .85","bawah: '#a4587c', tanah: '#1c1230', silau: '#c07090', kuat: .62, kuatSilau: .8"),("kabut: { warna: '#8a5a9c', kuat: .72","kabut: { warna: '#7a5298', kuat: .56")])
ganti('w/tempa.js',[("H = h * (.35 + .5 * q(i));","H = h * (.10 + .26 * q(i));"),("R.putar([[w * .07, 0], [w * .055, H], [w * .07, H * 1.01], [w * .07, H * 1.05]], 14);","R.putar([[w * .10, 0], [w * .075, H], [w * .095, H * 1.02], [w * .095, H * 1.10]], 14);"),("R.di(0, H * 1.05, 0, () => R.putar([[w * .06, 0], [0, .1]], 12));","R.di(0, H * 1.10, 0, () => R.putar([[w * .085, 0], [0, .1]], 12));")])
ganti('w/panggung.js',[("silau: '#ffce88', kuat: .85, peralihan: .5, sebar: 5, kuatSilau: .5","silau: '#ffce88', kuat: .95, peralihan: .5, sebar: 7, kuatSilau: .22"),("T.di(s * 10.2, 15.5, -6.2, { s: [-s, 1, 1] }, () => B.tirai(T, { w: 7.4, h: 15.5,","T.di(s * 10.6, 20, -6.2, { s: [-s, 1, 1] }, () => B.tirai(T, { w: 7.8, h: 20,"),("T.di(-9, 15.6, -5.9, () => B.tirai(T, { w: 18, h: 3.0,","T.di(-10, 20, -5.9, () => B.tirai(T, { w: 20, h: 4.4,"),("T.di(-9, 12.75, -5.72, () => B.tirai(T, { w: 18, h: .34,","T.di(-10, 15.75, -5.72, () => B.tirai(T, { w: 20, h: .34,"),("hex('#b87c48'), hex('#6e4430')","hex('#d8985c'), hex('#8a5838')")])
