E='kk/engine/'
def ed(f,R):
    s=open(f).read()
    for a,b in R:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
ed(E+'roh.js',[
 ("W = ['#050c07', '#12331a', '#3f8f2e', '#a4ff3a']","W = ['#070c08', '#1b2f1c', '#54702f', '#8a9c3e']"),
 ("smoothstep(.90, .97, sin(u.x * 88. + 1.9)); c = mix(c, w3, pg * .75 * (1. - si));","smoothstep(.86, .99, sin(u.x * 88. + 1.9)); c = mix(c, w3 * (.55 + .6 * L), pg * .45 * (1. - si));"),
 ("c = mix(c, w3, pow(f, 3.) * .55);","c = mix(c, w3 * .8, pow(f, 4.) * .30);"),
 ("(1. - si) * .30); \n","(1. - si) * .30);\n") if False else ("smoothstep(.0, .30, nv + (al - .5) * .3), hd);","smoothstep(.0, .30, nv + (al - .5) * .3), hd); A *= mix(.60, 1., hd);"),
 ("this.tt.length < 330 && k < 9000","this.tt.length < 520 && k < 12000"),
 ("new Kepul(460, 'asap', .12)","new Kepul(660, 'asap', .12)"),
 ("z = 26 + 16 * ac(s + 2); }","z = 38 + 24 * ac(s + 2); }"),
 ("z = (n < 2 ? 20 : 25) * (.7 + .7 * ac(s + 2)); }","z = (n < 2 ? 28 : 38) * (.6 + .8 * ac(s + 2)); }"),
])
# air sungguhan
s=open(E+'rohair.js').read(); a=s.index("/** Bahan air bergaya"); b=s.index("class Arus {")
s=s[:a]+"""/** Air sungguhan: riak mengalir, serapan biru kehijauan menurut tebal, pantulan langit, kilau matahari, dan buih halus. */
const bahanAir = (pj, tr = 0) => { const m = new T.ShaderMaterial({ transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendEquation: T.AddEquation, uniforms: { t: { value: 0 }, pj: { value: pj }, tr: { value: tr }, q: { value: 0 } }, vertexShader: 'varying vec2 u; varying vec3 n, e; void main(){ u = uv; n = normalize(normalMatrix * normal); vec4 v = modelViewMatrix * vec4(position, 1.); e = v.xyz; gl_Position = projectionMatrix * v; }',
  fragmentShader: `varying vec2 u; varying vec3 n, e; uniform float t, pj, q, tr;
float h(vec3 v){ return fract(sin(dot(v, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float ns(vec3 v){ vec3 i = floor(v), f = fract(v); f = f * f * (3. - 2. * f); return mix(mix(mix(h(i), h(i + vec3(1,0,0)), f.x), mix(h(i + vec3(0,1,0)), h(i + vec3(1,1,0)), f.x), f.y), mix(mix(h(i + vec3(0,0,1)), h(i + vec3(1,0,1)), f.x), mix(h(i + vec3(0,1,1)), h(i + 1.), f.x), f.y), f.z); }
float rk(vec3 p){ return ns(p) * .55 + ns(p * vec3(1.7, 2.3, 2.3) + 4.) * .28 + ns(p * vec3(3.6, 5., 5.) + 9.) * .17; }
vec3 lg(vec3 d){ float y = d.y; vec3 c = mix(vec3(.05, .11, .15), vec3(.36, .50, .60), smoothstep(-.5, .15, y)); c = mix(c, vec3(.80, .90, .97), smoothstep(.10, .75, y)); return c; }
void main(){ float a = u.y * 6.28318, s = u.x * pj; vec3 p = vec3(s * .75 - t * 1.5, cos(a + s * .35) * 1.15, sin(a + s * .35) * 1.15); float H = rk(p * 1.5);
  vec3 dx = dFdx(e), dy = dFdy(e), N = normalize(n), E = normalize(-e); if (dot(N, E) < 0.) N = -N; vec3 R1 = cross(dy, N), R2 = cross(N, dx); float dt = dot(dx, R1); vec3 gr = sign(dt) * (dFdx(H) * R1 + dFdy(H) * R2); N = normalize(abs(dt) * N - gr * 5.5);
  float nv = clamp(dot(N, E), 0., 1.), F = .03 + .97 * pow(1. - nv, 4.); vec3 R = reflect(-E, N), S = normalize(vec3(-.45, .75, .5));
  vec3 dl = mix(vec3(.16, .46, .56), vec3(.015, .13, .24), smoothstep(.15, .95, nv)); dl *= .62 + .7 * smoothstep(.25, .75, H); dl += vec3(.10, .36, .38) * pow(clamp(dot(E, -S) * .5 + .5, 0., 1.), 2.) * .5; dl += vec3(.22, .42, .44) * smoothstep(.55, .72, rk(p * 2.4 + 20.)) * .45;
  vec3 c = mix(dl, lg(R), min(.92, F + .10)); c += vec3(1., .98, .92) * (pow(max(0., dot(R, S)), 90.) * 1.6 + pow(max(0., dot(R, S)), 14.) * .16);
  float bu = smoothstep(.56, .80, rk(vec3(s * 1.9 - t * 1.9, p.yz * 2.6)) + .10 * N.y + tr * .6) * smoothstep(.40, .62, rk(p * 7.)); c = mix(c, vec3(.90, .95, .97), bu * .85);
  float A = mix(.80, .97, max(F, bu)); 
#ifdef PASNYALA
  c = c * .03 + vec3(1.) * pow(max(0., dot(R, S)), 90.) * .5;
#endif
  gl_FragColor = vec4(c * A, A); }` }); m.userData = { asli: 1, kembar: () => { if (!m.kb) { const k = m.kb = m.clone(); k.uniforms = m.uniforms; k.defines = { PASNYALA: 1 }; k.userData = { asli: 1 }; } return m.kb; } }; return m; };
"""+s[b:]
s=s.replace("import { bahan } from './tubuh3d.js';","import { bahan } from './tubuh3d.js'; import { Kepul, warnaA, ac } from './asap.js';",1)
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("const bt = bahan('#4fb2ea', { kasar: .12, kilap: 1, nyala: '#2f8fe0', kNyala: .28 });","this.kp = new Kepul(150, 'asap', .05); G.add(this.kp.mesh); this.kw = [warnaA('#ffffff'), warnaA('#a5c4d2')]; const bt = bahanAir(1, 0);")
r("atur(t, tg, H, kp, mo, roh, kpl) { for","atur(t, tg, H, kp, mo, roh, kpl, hd = 0) { for")
r("    for (let i = 0; i < 46; i++) {","""    // percikan halus: kabut air di sekujur badan naga
    { const S = this.kp; S.mulai(); if (roh > .1 && this.P) for (let i = 0; i < 140; i++) { const Tp = .8 + .7 * ac(i + 3), x = t / Tp + ac(i * 3.7), u = x - Math.floor(x), c = Math.floor(x) % 83, v = i * 6.3 + c * 4.1, p = this.P[Math.floor((.12 + .86 * ac(v)) * B.n)], a = ac(v + 1) * TAU, R = 7 + 12 * u; S.tambah(V(p.x + cos(a) * R, p.y + sin(a) * R * .8 + 10 * u - 26 * u * u, p.z + sin(a * 1.9) * R), 12 + 20 * u, .12 + .85 * u, (i + c) % 6, .46 * roh * hal(0, .15, u) * (1 - hal(.3, 1, u)), (ac(v + 2) - .5) * 1.4, this.kw[0], this.kw[1], 0); } S.selesai(hd); }
    for (let i = 0; i < 46; i++) {""")
r("q.scale.setScalar(k); });","q.scale.setScalar(k * .62); });")
r("const s = z * (i < 14 ? .75 : 0) + z * 1.1 * mo * (i < 14 ? .5 : 1);","const s = (z * (i < 14 ? .75 : 0) + z * 1.1 * mo * (i < 14 ? .5 : 1)) * .8;")
open(E+'rohair.js','w').write(s)
# kucing kaca kecil: tanpa wajah emotikon; kaca bening, dua mata menyala, ekor asap simulasi
s=open(E+'rohkaca.js').read()
r("import * as T from './lib/three.module.js';","import * as T from './lib/three.module.js'; import { Kepul, warnaA, ac } from './asap.js';")
a=s.index("  vec3 c = mix(vec3(.26, .36, .58)"); b=s.index("gl_FragColor = vec4(c * a, a); }` }); m.userData = { asli: 1 }; return m; };\nconst bahanAsap",a)
s=s[:a]+"""  vec3 R = reflect(vec3(0., 0., -1.), N), S = normalize(vec3(-.45, .75, .5)); float Fr = .05 + .95 * pow(f, 3.); vec3 lg = mix(vec3(.16, .20, .27), vec3(.82, .89, .97), smoothstep(-.35, .55, R.y + .12 * sin(R.x * 7. + t * .6)));
  vec3 c = mix(vec3(.46, .54, .66), lg, min(1., Fr + .25)); c += vec3(1.) * pow(max(0., dot(R, S)), 60.) * 1.4 + vec3(.5, .6, .7) * pow(max(0., dot(-R, S)), 6.) * .25; float a = min(1., .30 + .62 * Fr + pow(max(0., dot(R, S)), 60.)); k *= 1.; """+s[b:]
a=s.index("const mk = new T.MeshBasicMaterial({ map: rt[0]"); b=s.index("const ma = bahanAsap();",a)
s=s[:a]+"const mk = new T.MeshBasicMaterial({ color: '#9fdcff' }); mk.toneMapped = false; mk.userData = { asli: 1 }; for (const q of [1, -1]) { const mu = new T.Mesh(new T.SphereGeometry(1, 14, 10), mk); mu.scale.set(.5, .62, 1.5); mu.rotation.x = -q * .38; mu.position.set(6.1, .9, q * 2.7); K.add(mu); const pp = new T.Mesh(new T.SphereGeometry(1, 8, 8), new T.MeshBasicMaterial({ color: '#0a1420' })); pp.scale.set(.3, .6, .24); pp.position.set(6.5, .9, q * 2.65); K.add(pp); } { const mo = new T.Mesh(new T.SphereGeometry(1, 20, 14), kc); mo.scale.set(2.6, 1.9, 2.8); mo.position.set(5.6, -1.9, 0); K.add(mo); } "+s[b:]
r("this.rt = rt; }","this.rt = rt; this.kp = new Kepul(180, 'asap', .08); G.add(this.kp.mesh); this.kw = [warnaA('#ffffff'), warnaA('#aebbd0')]; }")
r("    this.r.forEach(({ K, mk, ma, ek }, i) => {","    const S = this.kp; S.mulai();\n    this.r.forEach(({ K, mk, ma, ek }, i) => { ek.mesh.visible = false;")
a=s.index("      mk.map = this.rt["); b=s.index(" });\n  }",a) if " });\n  }" in s[a:] else s.index("}); }",a)
s=s[:a]+"      for (let j = 0; j < 26; j++) { const v = (j + (t * 9) % 1) / 26, q = jl(i, t - v * (.60 + .2 * mo)); q.y += 12 * v * v; q.x += 4 * (ac(j + i * 9) - .5) * v * 3; q.z += 4 * (ac(j + i * 5) - .5) * v * 3; S.tambah(q, z * (9 + 15 * v), .08 + .9 * v, (j + i) % 6, .52 * (1 - v) * hal(0, .1, v + .04), (ac(j + 3 * i) - .5) * 1.4, this.kw[0], this.kw[1], .05); } });\n    S.selesai(hd); }\n}\n"
open(E+'rohkaca.js','w').write(s)
