// Jejak unsur saat petarung bergerak: kabut unsur yang tertinggal di jalur badan, dan serbuk yang terlempar dari ujung senjatanya.
// Tingkat 0 (wujud normal) tipis dan pendek; tiap evolusi menambah tebal, jumlah, dan jenis serbuknya.
import { T, r, hl, PI, TAU, sin, cos, min, max, floor, daftarUnsur } from './efek3d.js';
import { batu, kristal, daun, keping, BATU, ES, KACA, DAUN, pita, banyak, kilat } from './efek3d_unsur.js';
const WARNA = { petir: '.55,.62,3.6', api: '3.4,1.0,.12', angin: '.55,1.3,1.0', air: '.35,.9,1.4', tanah: '1.5,1.0,.55', es: '.6,1.1,1.6', cahaya: '2.4,1.5,.5', gelap: '.75,.25,1.7', alam: '.7,1.2,.25', magma: '4.6,1.1,.10', racun: '.45,.95,.06', benang: '.9,.62,1.25', kuat: '1.6,1.2,.7', cermin: '.8,1.,1.35', lentur: '1.6,.6,.95', meniru: '1.,1.,1.5' };
// alb = warna kabut, nya = nyala, pdt = kepekatan, lebar, n = serbuk per detik, g = gravitasi, naik = dorongan ke atas, h = umur, garis = percikan memanjang, padat = benda kecil
const U = {
  petir: { alb: [.30, .31, .42], nya: [.35, .40, 1.9], pdt: .35, lebar: .8, n: 70, g: 5, naik: 1, h: .35, kilat: 1 },
  api: { alb: [.06, .05, .045], nya: [5.4, 1.35, .14], pdt: .9, lebar: 1.25, n: 90, g: -2.2, naik: .8, h: .8, api: 1 },
  angin: { alb: [.46, .52, .46], nya: [0, 0, 0], pdt: .8, lebar: 1.35, n: 30, g: .8, naik: .5, h: 1.0, padat: 'daun', np: 34 },
  air: { alb: [.55, .66, .72], nya: [0, 0, 0], pdt: 1.0, lebar: 1.0, n: 120, g: 9, naik: 1.6, h: .7, terang: .35 },
  tanah: { alb: [.42, .33, .23], nya: [0, 0, 0], pdt: 1.3, lebar: 1.2, n: 14, g: 9, naik: 1.8, h: .8, padat: 'tanah', np: 44, rendah: 1 },
  es: { alb: [.60, .72, .80], nya: [0, 0, 0], pdt: .9, lebar: 1.0, n: 40, g: 2.5, naik: .6, h: .9, padat: 'es', np: 40 },
  cahaya: { alb: [.6, .5, .35], nya: [2.4, 1.5, .52], pdt: .05, lebar: .8, n: 80, g: -.8, naik: .3, h: .9 },
  gelap: { alb: [.012, .008, .02], nya: [.22, .05, .62], pdt: 2.6, lebar: 1.35, n: 26, g: -.8, naik: .3, h: .8 },
  alam: { alb: [.30, .34, .20], nya: [0, 0, 0], pdt: .45, lebar: 1.0, n: 10, g: 1.5, naik: .8, h: 1.2, padat: 'daun', np: 70 },
  magma: { alb: [.05, .04, .035], nya: [4.8, .85, .05], pdt: 1.5, lebar: 1.1, n: 80, g: 7, naik: 2.2, h: .8, api: 1, padat: 'magma', np: 22, rendah: 1 },
  racun: { alb: [.16, .30, .05], nya: [.10, .30, .02], pdt: 1.8, lebar: 1.15, n: 40, g: 4, naik: .4, h: .9 },
  benang: { alb: [.36, .30, .42], nya: [.25, .14, .40], pdt: .25, lebar: .7, n: 20, g: .5, naik: .2, h: .9, serat: 1 },
  kuat: { alb: [.40, .36, .31], nya: [0, 0, 0], pdt: 1.2, lebar: 1.1, n: 50, g: 7, naik: 1.4, h: .5, padat: 'tanah', np: 16, rendah: 1 },
  cermin: { alb: [.62, .68, .76], nya: [.10, .14, .22], pdt: .35, lebar: .8, n: 30, g: 3, naik: .5, h: .8, padat: 'kaca', np: 46 },
  lentur: { alb: [.52, .36, .42], nya: [.35, .10, .18], pdt: .35, lebar: .9, n: 24, g: 1, naik: .3, h: .9, serat: 1 },
  meniru: { alb: [.52, .54, .66], nya: [.22, .24, .44], pdt: .45, lebar: .9, n: 40, g: 2, naik: .5, h: .8, padat: 'kaca', np: 20 },
};
const TEBAL = [.55, .9, 1.3, 1.75], BANYAK = [.45, .95, 1.55, 2.2], SENJATA_KABUT = 2;
const PADAT = { daun: [daun, () => DAUN('alam'), .10], tanah: [() => batu(2), () => BATU('tanah', '', ''), .06], es: [kristal, ES, .05], magma: [() => batu(1), () => BATU('magma', '.030,.022,.020', '.085,.060,.052', 1), .06], kaca: [keping, KACA, .09] };
daftarUnsur({
  alur: { nv: 'alur', lama: (e) => e.lama + .8, R: (e) => .30 * TEBAL[e.nb || 0],
    // kapsul dari letak badan sekarang ke letak sekejap lalu, tepinya terurai oleh derau
    vol: `vec3 a=X, ba=gar.xyz-X; float s=clamp(dot(p-a,ba)/max(dot(ba,ba),1e-4),0.,1.); vec3 q=p-a-ba*s; float rd=R*(1.-.45*s)*(1.+.35*length(ba)); float n=n3(vec3(p.x*.55,p.y*.42-w*.30,p.z*.55))*.6+n3(vec3(p.x*1.7,p.y*1.3-w*.85,p.z*1.7))*.4; float f=hl(rd*1.3,rd*.15,length(q*vec3(1.,.55,1.))+(n-.5)*rd*2.2)*gar.w*hl(1.05,.35,s); float ht=hl(.40,.64,n); d=f*ht*pdt*4.2; al=alb; em=nya*f*pow(ht,1.6)*(.35+.65*hl(.5,.8,n))*.75;`,
    kotak: (S) => { const a = [S.x, S.y, S.z], b = S.gar, m = S.R * 1.9 + .15; return [[min(a[0], b[0]) - m, max(-.02, min(a[1], b[1]) - m * 1.7), min(a[2], b[2]) - m], [max(a[0], b[0]) + m, max(a[1], b[1]) + m * 1.7, max(a[2], b[2]) + m], 14]; },
    bangun(o) { const q = U[o.unsur] || U.kuat, I = { q, p: pita(o, 'alur_' + o.unsur, WARNA[o.unsur] || WARNA.kuat, 2600), H: new Map() }; if (q.padat) { const [g, m, z] = PADAT[q.padat]; I.b = banyak(o, g(), m(), 170); I.z = z; } return I; },
    gerak(o, S, I) { const { e, q } = { e: o.e, q: I.q }, nb = e.nb || 0, L = e.lama, di = (t) => { const n = floor(t * 96); let v = I.H.get(n); if (!v) { const c = S.pos(max(0, n / 96)); I.H.set(n, v = { x: c.x, y: c.y, z: c.z || 0, h: c.h, a: c.arah, uj: c.uj || [c.x, c.y + .9], ta: c.tampak ?? 1 }); } return v; };
      const A = di(min(S.t, e.t + L)), lag = .16 + .05 * nb, B = di(min(S.t, e.t + L) - lag), jr = Math.hypot(A.x - B.x, A.y - B.y, A.z - B.z), kr = hl(0, .08, S.u) * hl(L + .35, L - .1, S.u), gerak = .30 + .70 * hl(.1, .9, jr), rn = q.rendah ? .38 : .52;
      S.x = A.x; S.y = A.y + A.h * rn; S.z = A.z - .22; S.gar = [B.x, B.y + B.h * rn * .9, B.z - .22, kr * gerak * (q.api && !nb ? .55 : 1)]; S.alb = q.alb; S.nya = q.nya.map((v) => v * (.55 + .25 * nb)); S.pdt = q.pdt * (.6 + .25 * nb);
      const p = I.p; p.mulai(); if (I.b) I.b.mulai();
      // serbuk: lahir di ujung senjata (dua dari tiga) atau di badan dan telapak
      const N = floor(q.n * BANYAK[nb] * L * 1.6), Np = I.b ? floor(q.np * BANYAK[nb] * L * 1.3) : 0, letak = (i, b) => { const tb = e.t + L * r(i, 1 + b), a = S.t - tb, H = q.h * (.5 + .9 * r(i, 2 + b)); if (a < 0 || a > H) return null; const c = di(tb), d = di(tb - 1 / 48), senj = i % 3 < SENJATA_KABUT, s0 = senj ? c.uj : [c.x + (r(i, 5 + b) - .5) * .35, c.y + (q.rendah ? .06 : c.h * r(i, 6 + b)), 0], s1 = senj ? d.uj : [d.x, d.y, 0], v = 48, vx = (s0[0] - s1[0]) * v, vy = (s0[1] - s1[1]) * v, l = Math.hypot(vx, vy) + 1e-3, kv = min(1, 5 / l) * .55; if (c.ta < .5) return null; if (senj && l < 1.2 && !nb) return null; const th = r(i, 7 + b) * TAU, sb = .5 + 1.3 * r(i, 8 + b), Vx = vx * kv + cos(th) * sb, Vy = vy * kv + sin(th) * sb * .6 + q.naik, Vz = (r(i, 9 + b) - .5) * 1.6; return { a, H, th, P: (s) => { const f = (1 - Math.exp(-2.2 * s)) / 2.2; return [s0[0] + Vx * f, max(.012, s0[1] + Vy * f - q.g * s * s / 2), c.z + .04 + (r(i, 10 + b) - .5) * .3 + Vz * f]; } }; };
      for (let i = 0; i < N; i++) { const c = letak(i, 0); if (!c) continue; const k = 1 - c.a / c.H; p.garis([c.P(max(0, c.a - .04)), c.P(c.a)], (v) => (.004 + .008 * r(i, 11)) * (.8 + .25 * nb) * (.15 + .85 * v), (q.terang ?? 1) * 2.4 * k); }
      for (let i = 0; i < Np; i++) { const c = letak(i, 20); if (!c) continue; const P = c.P(c.a), k = c.a / c.H, z = I.z * (.5 + 1.0 * r(i, 31)) * (.8 + .22 * nb) * hl(0, .08, c.a) * hl(1, .75, k); I.b.taruh(...P, c.a * 9 + i, c.a * 7 + c.th, c.a * 5, q.padat === 'es' ? z * .55 : z, z * (q.padat === 'es' ? 1.7 : 1), q.padat === 'es' ? z * .55 : z, r(i, 32), q.padat === 'magma' ? 1 - k : 0); }
      // tanda khas unsur di sepanjang jalur
      if (q.kilat) for (let i = 0; i < 2 + nb * 2; i++) { if (r(i, S.f) < .3) continue; const c = di(S.t - lag * 1.6 * i / (2 + nb * 2)), y = c.y + c.h * (.2 + .7 * r(i, S.f + 1)); if (S.t > e.t + L + .15) break; kilat(p, i % 2 ? [c.uj[0], c.uj[1], c.z + .1] : [c.x, y, c.z + .15], [c.x - c.a * (.3 + .5 * r(i, S.f + 2)), i % 3 ? .03 : y + (r(i, S.f + 4) - .5) * .8, c.z + (r(i, S.f + 5) - .5) * .5], S.f * 7 + i, .005 + .0022 * nb, 1.5 * kr, 1 + nb, .2); }
      if (q.serat) for (let i = 0; i < 3 + nb * 3; i++) { const M = 30, P = [], hl2 = (s) => { const a = di(s - .03), b = di(s), c = di(s + .03), m = (k) => (a[k] + b[k] * 2 + c[k]) / 4; return { x: m('x'), y: m('y'), z: m('z'), h: b.h, uj: [0, 1].map((k) => (a.uj[k] + b.uj[k] * 2 + c.uj[k]) / 4) }; }; for (let j = 0; j <= M; j++) { const s = min(S.t, e.t + L) - (.05 + .30 * (1 + .25 * nb)) * j / M, c = hl2(s), g = i % 2 ? c.uj : [c.x, c.y + c.h * (.25 + .5 * r(i, 3))]; P.push([g[0] + .17 * sin(j * .28 + i * 2 + S.t * 5) * j / M, max(.02, g[1] + .15 * cos(j * .24 + i * 1.7 + S.t * 4) * j / M), c.z + .12 - .24 * (i % 2)]); } p.garis(P, (v) => (.0045 + .002 * nb) * (1 - v), (v) => 1.5 * kr * (1 - v) ** .7); }
      p.selesai(); I.b?.selesai(); if (I.H.size > 700) I.H.clear(); const g = kr * gerak * (.35 + .22 * nb); return { lampu: [A.x, A.y + .9, A.z + .4, q.nya[0] * .7 * g, q.nya[1] * .7 * g, q.nya[2] * .7 * g], panas: q.api ? .0022 * g : 0 }; } },
});
void PI; void T;
