// Pewarnaan unsur: gerak dari simulasi (ubin abu-abu 2x2), warna dari palet anime yang matang. Ruang linear, boleh > 1 (menyala).
// Ubin gas: [T panas, A asap/debu; B uap/kabut, L cahaya atas]. Ubin cair: [normal x, normal y; tebal, buih atau suhu].
const H = (h) => { const n = parseInt(h.slice(1), 16), f = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return [f(n >> 16), f((n >> 8) & 255), f(n & 255)]; };
const R = (...a) => { const o = a.map((q) => { const [h, k = 1] = Array.isArray(q) ? q : [q]; return H(h).map((v) => +(v * k).toFixed(4)); }); while (o.length < 6) o.push(o[o.length - 1]); return o; };
// tangga = 6 warna dari tepi ke inti (menyala). asap = [gelap, terang, tepi]: bergumpal, berbayang sendiri. cair = [dalam, badan, terang, buih].
export const WARNA = {
  manipulasi: { tangga: R('#0a0626', '#2b1b86', ['#5a45e0', 1.3], ['#8f86ff', 1.8], ['#d3cfff', 2.6], ['#ffffff', 3.6]), cahaya: [0.9, 0.7, 2.2] },
  meniru: { tangga: R('#0c1018', '#3a465c', ['#8291ab', 1.1], ['#c2cfe4', 1.6], ['#f0f5ff', 2.4], ['#ffffff', 3.4]), asap: R('#1b2230', '#aeb9cc', '#ffffff'), cair: R('#0b1120', ['#61728f', 1.1], ['#c3d1e6', 1.25], ['#ffffff', 1.4]), cahaya: [1.2, 1.3, 1.6] },
  api: { tangga: R('#22020a', '#8a0713', ['#e01f08', 1.1], ['#ff5a00', 1.35], ['#ff9a10', 1.45], ['#ffe9a0', 2.3]), asap: R('#0d070d', '#54303a', '#ff7a2a'), cahaya: [2.6, 0.9, 0.2] },
  air: { cair: R('#011b4d', ['#0560dd', 1.1], ['#22c4ff', 1.25], ['#f1fcff', 1.3]), asap: R('#5b6f9c', ['#f2f7ff', 1.05], '#ffffff'), cahaya: [0.15, 0.65, 1.7] },
  petir: { tangga: R('#0b0430', '#2f12a8', ['#5a3dff', 1.5], ['#7f9dff', 2.2], ['#c9e6ff', 3.2], ['#ffffff', 4.5]), cahaya: [1.1, 0.95, 2.8] },
  angin: { tangga: R('#07403a', '#10806e', ['#22b496', 1.0], ['#5fe3bd', 1.15], ['#b4fbe2', 1.4], ['#ffffff', 1.9]), asap: R('#1d2f33', '#9fc7bb', '#d9fff0'), cahaya: [0.35, 1.1, 0.8] },
  tanah: { asap: R('#2a160c', ['#d59a55', 1.0], '#ffdca0'), cahaya: [1.2, 0.7, 0.3] },
  es: { asap: R('#174a8c', ['#c6f3ff', 1.1], '#ffffff'), cahaya: [0.45, 1.1, 1.7] },
  cahaya: { tangga: R('#3a1200', '#a84a00', ['#ff9a08', 1.4], ['#ffcf4a', 2.1], ['#fff0b8', 3.0], ['#ffffff', 4.2]), cahaya: [2.6, 1.8, 0.7] },
  gelap: { tangga: R('#a457ff', '#5a16d6', '#260566', '#0e0230', '#050112', '#010005'), asap: R('#050110', '#2a0d5c', '#a457ff'), cahaya: [0.7, 0.2, 1.7] },
  alam: { asap: R('#08361b', ['#8fe06a', 1.0], '#eaffb0'), cahaya: [0.5, 1.5, 0.4] },
  magma: { lava: R('#0a0405', '#3a0705', ['#c21a03', 1.2], ['#ff5405', 2.0], ['#ffb01f', 3.0], ['#fff0a8', 4.2]), cahaya: [2.8, 0.8, 0.12] },
  cermin: { tangga: R('#33425c', '#7f97ba', ['#c4d6ee', 1.2], ['#eef5ff', 1.8], ['#ffffff', 2.6]), asap: R('#3d4a63', ['#e9f1fb', 1.05], '#ffffff'), cahaya: [1.0, 1.15, 1.4] },
  racun: { asap: R('#2a0a4f', ['#7ee019', 1.0], '#eaff8a'), cair: R('#22063f', ['#3f9a0c', 1.0], ['#b4ff22', 1.3], ['#f4ffd0', 1.2]), cahaya: [0.7, 1.5, 0.15] },
  kuat: { tangga: R('#2a0108', '#8f0518', ['#f0142c', 1.3], ['#ff5a3c', 1.9], ['#ffb48a', 2.6], ['#fff6ea', 3.8]), asap: R('#241014', ['#c79a86', 1.0], '#ffd2b8'), cahaya: [2.3, 0.5, 0.35] },
  lentur: { tangga: R('#17031c', '#450a3a', ['#8c1c4e', 1.05], ['#c24a66', 1.1], ['#e8927c', 1.15], ['#ffdcbc', 1.4]), cahaya: [1.6, 0.5, 0.6] },
};
// Klip mana memakai warna siapa. Bentuk B/A: 'tangga' = garis tajam menyala, 'asap' = gumpalan berbayang.
export const KLIP = {   // timbul = kuat tonjolan asap [A, B]; untuk 'tangga', B < 1 membuatnya lebih tembus pandang
  api_air: { T: 'api', A: ['asap', 'api'], B: ['asap', 'air'], C: 'air' }, petir_angin: { pekat: [1, .84], timbul: [1, .46], T: 'petir', A: ['asap', 'angin'], B: ['tangga', 'angin'] }, tanah_es: { T: 'api', A: ['asap', 'tanah'], B: ['asap', 'es'] },
  cahaya_gelap: { T: 'cahaya', A: ['tangga', 'gelap'], B: ['asap', 'gelap'] }, alam_magma: { T: 'api', A: ['asap', 'api'], B: ['asap', 'alam'], C: 'magma' }, cermin_racun: { T: 'cermin', A: ['asap', 'cermin'], B: ['asap', 'racun'], C: 'racun', timbul: [1, .30] },
  manipulasi: { T: 'manipulasi', A: ['tangga', 'manipulasi'], B: ['tangga', 'manipulasi'], C: 'air' },
  meniru: { T: 'meniru', A: ['asap', 'meniru'], B: ['asap', 'meniru'], C: 'meniru' },
  kuat_lentur: { pekat: [1, .92], timbul: [1, .52], T: 'kuat', A: ['asap', 'kuat'], B: ['tangga', 'lentur'] }, pusaran: { T: 'api', A: ['asap', 'api'], B: ['asap', 'air'], C: 'air' },
};
for (const [k, a, b] of [['api_air', 'api', 'air'], ['petir_angin', 'petir', 'angin'], ['tanah_es', 'tanah', 'es'], ['cahaya_gelap', 'cahaya', 'gelap'], ['alam_magma', 'alam', 'magma'], ['cermin_racun', 'cermin', 'racun'], ['kuat_lentur', 'kuat', 'lentur']]) KLIP[a] = KLIP[b] = KLIP[k];
export function seragamKlip(nama) { const k = KLIP[nama], w = (n, j) => WARNA[n]?.[j] || WARNA.api.tangga; return { uT: w(k.T, 'tangga'), uA: w(k.A[1], k.A[0]), uB: w(k.B[1], k.B[0]), uC: k.C ? WARNA[k.C].cair || WARNA[k.C].lava : WARNA.air.cair, bentuk: [k.A[0] === 'tangga' ? 1 : 0, k.B[0] === 'tangga' ? 1 : 0, k.C && WARNA[k.C].lava ? 1 : 0], pekat: k.pekat || [1, .95], timbul: k.timbul || [1, 1] }; }
export const GLSL_UNSUR = /* glsl */`
// butuh fb() dari GLSL_BISING (latar.js)
uniform sampler2D tG, tC; uniform float adaC, pxU; uniform vec3 uT[6], uA[6], uB[6], uC[6], bentuk; uniform vec2 pekat, timbul;
float pinggir(vec2 q) { float d = min(min(q.x,1.-q.x),1.-q.y); if (d>.24) return 1.; return smoothstep(.015,.13, d+(fb(q*8.)-.5)*.17); } // klip memudar di tepinya, tidak pernah terpotong lurus
vec2 ubin(vec2 q, float i, float j) { return vec2((clamp(q.x,.0015,.9985)+i)*.5, (clamp(1.-q.y,.0015,.9985)+j)*.5); }
#define GAS(q,i,j) texture(tG, ubin(q,i,j)).r
#define CAIR(q,i,j) texture(tC, ubin(q,i,j)).r
vec3 tangga6(vec3 c[6], float h, float tajam) { // batas antar warna tajam seperti cat anime, isinya tetap berpadu
  float x = clamp(h,0.,1.)*5., i = floor(x), q = x-i; q = mix(q, smoothstep(.5-tajam,.5+tajam,q), .7); int a = int(min(i,4.)); if (i>4.5) q = 1.; return mix(c[a], c[a+1], q); }
float tepi(vec2 q, float i, float j) { float e = 1.4*pxU; return length(vec2(GAS(q+vec2(e,0),i,j)-GAS(q-vec2(e,0),i,j), GAS(q+vec2(0,e),i,j)-GAS(q-vec2(0,e),i,j))); }
vec3 dalam3(vec2 q, vec3 c, out float h) { h = GAS(q,0.,0.); return mix(c, tangga6(uT, smoothstep(.05,1.02,h), .14), smoothstep(.05,.12,h)); }
float relief(vec2 q, float i, float j) { vec2 d = vec2(-.45,.89)*pxU; float a = GAS(q,i,j); return clamp((a-GAS(q+d*2.2,i,j))*1.5 + (a-GAS(q+d*7.,i,j))*1.0, -.32, .38); } // tonjolan asap yang menghadap cahaya
vec3 gumpal(vec3 c[6], float a, float L, float panas, vec3 api) { float s = smoothstep(.22,.36,L)*.5 + smoothstep(.55,.66,L)*.5; s = mix(L, s, .62); return mix(c[0], c[1], s) + c[2]*.35*smoothstep(.45,.1,a)*s + api*panas; }
// Warnai satu titik klip di atas latar bg. LATAR(uv) mengambil latar untuk pembiasan air.
vec4 warnaiKlip(vec2 q, vec3 bg, out float terang) {
  float h = GAS(q,0.,0.), a = GAS(q,1.,0.), b = GAS(q,0.,1.), L = GAS(q,1.,1.); vec3 col = bg; float tutup = 0., pg = pinggir(q); terang = 0.;
  float pn = 0.; for (int k=0;k<6;k++) { float an = float(k)*1.047; pn += GAS(q+vec2(cos(an),sin(an))*.06,0.,0.); } pn /= 6.; vec3 nyala = uT[3];
  if (bentuk.x > .5) { float x = a, al = smoothstep(.10,.30,x)*pg; vec3 c = tangga6(uA, smoothstep(.12,.92,x), .2); c += uA[0]*1.1*smoothstep(.05,.22,tepi(q,1.,0.))*(1.-smoothstep(.5,.95,x)); col = mix(col, c, al); tutup = max(tutup, al); }
  else { float al = smoothstep(.02,.80,a)*pg; col = mix(col, gumpal(uA, a, L+relief(q,1.,0.)*timbul.x, pn, nyala*.55), al); tutup = max(tutup, al); }
  if (bentuk.y > .5) { float al = smoothstep(.07,.40/timbul.y,b)*pg; vec3 c = tangga6(uB, smoothstep(.10,.98,b), .16); c += uB[4]*.30*smoothstep(.06,.22,tepi(q,0.,1.)); col = mix(col, c, al*pekat.y); tutup = max(tutup, al*pekat.y); terang += al*smoothstep(.6,1.,b)*.3; }
  else { float al = smoothstep(.02,.85,b)*pg; col = mix(col, gumpal(uB, b, L+relief(q,0.,1.)*timbul.y, pn, nyala*.8), al); tutup = max(tutup, al); }
  { float al = smoothstep(.05,.12,h)*pg; vec3 f = tangga6(uT, smoothstep(.05,1.02,h), .14); f += uT[3]*.35*smoothstep(.03,.14,tepi(q,0.,0.)); col = mix(col, f, al); tutup = max(tutup, al); terang += al*h; }
  if (adaC > .5) {
    float nx = CAIR(q,0.,0.)*2.-1., ny = CAIR(q,1.,0.)*2.-1., th = CAIR(q,0.,1.), fo = CAIR(q,1.,1.), tb = -log(max(1.-th,.004))/6., nz = sqrt(max(1.-nx*nx-ny*ny,0.)), cv = smoothstep(.015,.09,th)*pg; fo *= pg;
    float li = clamp(dot(vec3(nx,ny,nz), normalize(vec3(-.35,.8,.5))),0.,1.), c1 = smoothstep(.42,.52,li), c2 = smoothstep(.80,.86,li), sp = pow(clamp(dot(vec3(nx,ny,nz), normalize(vec3(-.3,.62,.72))),0.,1.),70.); vec3 w;
    if (bentuk.z > .5) { // lava: suhu jadi warna, permukaan dingin menjadi kerak
      float s = clamp(fo,0.,1.); w = tangga6(uC, s, .22); w += mix(uC[1],uC[2],.5)*c2*.25*(1.-s); w += vec3(.5,.3,.25)*smoothstep(.3,.55,sp)*(1.-s)*.6; float bt = (1.-cv)*fo; col = mix(col, w, cv); col = mix(col, tangga6(uC,.45+.55*bt,.2), smoothstep(.05,.4,bt)); terang += cv*s*s*.6; tutup = max(tutup, max(cv, smoothstep(.05,.4,bt))); }
    else {
      vec2 rq = q + vec2(nx,ny)*(.012+.10*tb); float rh; vec3 rb = dalam3(rq, LATAR(rq), rh); float rB = GAS(rq,0.,1.); rb = mix(rb, uB[1]*.5, rB*.6*(1.-bentuk.y));
      vec3 bd = mix(uC[0], uC[1], .25+.75*c1); bd = mix(bd, uC[2], c2*.75 + .25*(1.-smoothstep(0.,.05,tb)));
      w = mix(rb*exp(-tb*(vec3(14.)-uC[1]*11.)), bd, .55+.35*smoothstep(0.,.10,tb)); float fr = pow(1.-nz,3.); w += mix(uC[2],uC[3],.4)*fr*.55 + uC[3]*smoothstep(.25,.5,sp)*1.6 + nyala*pn*.35*c1;
      float fm = smoothstep(.38,.56,fo); w = mix(w, mix(mix(uC[1],uC[2],.8)*1.1, uC[3], .25+.75*c1), fm*.9); col = mix(col, w, cv);
      float bt = (1.-cv)*fo; col = mix(col, mix(uC[2]*.8, uC[3], smoothstep(.25,.8,bt)), smoothstep(.02,.6,bt)*.9); tutup = max(tutup, max(cv, smoothstep(.02,.6,bt)*.9)); } }
  return vec4(col, tutup); }
`;
