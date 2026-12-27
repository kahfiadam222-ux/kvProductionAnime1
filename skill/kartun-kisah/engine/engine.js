// Mesin render deterministik: renderAt(t) selalu menghasilkan gambar yang sama untuk t yang sama.
import * as THREE from './lib/three.module.js';
import { CAST, POSE, EKSPRESI, mixPose, drawCharacter, CW, CH, FOOT } from './characters.js';
import { SETS, rng } from './sets.js';

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const EASE = {
  linear: (x) => x, halus: (x) => x * x * (3 - 2 * x), keluar: (x) => 1 - (1 - x) ** 3,
  cambuk: (x) => (x < 0.5 ? 16 * x ** 5 : 1 - (-2 * x + 2) ** 5 / 2), pantul: (x) => { const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; },
};
const UNIT = 1.72 / 1270; // meter per piksel karakter

let W, H, ep, renderer, rt, post, postCam, postScene, cam, out, octx, clean, cctx, shots = {}, prevVP = new THREE.Matrix4();

const FRAG = `
precision highp float; varying vec2 v; uniform sampler2D tC,tD; uniform mat4 iVP,pVP; uniform vec2 px; uniform float near,far,fokus,kabur,gerak,ao;
float lin(float d){ return near*far/(far-d*(far-near)); }
float hash(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
vec3 kurva(vec3 c){ vec3 hi=.8+(1.-exp(-(c-.8)*4.))*.2; return mix(c,hi,step(.8,c)); }
void main(){
  float d=texture2D(tD,v).r, z=lin(d);
  vec4 w=iVP*vec4(v*2.-1.,d*2.-1.,1.); w/=w.w; vec4 q=pVP*w; vec2 vel=(v-(q.xy/q.w*.5+.5))*gerak;
  float vl=length(vel/px); if(vl>90.) vel*=90./vl;
  float coc=clamp(abs(z-fokus)/z*kabur-.12*kabur,0.,1.)*13.; float n=hash(gl_FragCoord.xy);
  vec3 s=texture2D(tC,v).rgb; float tw=1.;
  if(coc>.6||vl>1.5) for(int i=0;i<14;i++){ float f=(float(i)+.5)/14.; float a=float(i)*2.39996+n*.8; vec2 o=vec2(cos(a),sin(a))*sqrt(f)*coc*px + vel*(f-.5+(n-.5)*.07);
    vec2 u=clamp(v+o,vec2(.001),vec2(.999)); float zz=lin(texture2D(tD,u).r); float cc=clamp(abs(zz-fokus)/zz*kabur-.12*kabur,0.,1.)*13.;
    float wt=(zz<z-.25)?clamp(cc/ max(coc,1.)+vl*.1,0.05,1.):1.; s+=texture2D(tC,u).rgb*wt; tw+=wt; }
  s/=tw;
  if(ao>0.){ float occ=0.; float r=clamp(.16/z*1.3,.004,.05); for(int i=0;i<8;i++){ float a=float(i)*2.399+n*6.28; vec2 u=v+vec2(cos(a),sin(a)*px.y/px.x)*r*(float(i)+1.)/8.; float zz=lin(texture2D(tD,u).r); float dz=z-zz; occ+=smoothstep(.015,.09,dz)*(1.-smoothstep(.18,.45,dz)); } s*=1.-ao*occ/8.; }
  s=pow(max(kurva(s),0.),vec3(1./2.2));
  float l=dot(s,vec3(.299,.587,.114)); s=mix(vec3(l),s,1.12); s=mix(s,s*vec3(1.02,1.,.965)+vec3(.012,.004,0.),.8);
  vec2 e=v-.5; s*=1.-dot(e,e)*.42; s+=(n-.5)*.012;
  gl_FragColor=vec4(s,1.);
}`;

function resolveCast(id) { return (ep.tokoh && ep.tokoh[id]) || CAST[id] || (() => { throw new Error('Tokoh tidak dikenal: ' + id); })(); }

function buildShot(i) {
  if (shots[i]) return shots[i];
  // simpan maksimal 2 adegan di memori
  for (const k of Object.keys(shots)) if (Object.keys(shots).length > 1) { shots[k].scene.traverse((o) => { o.geometry?.dispose(); if (o.material) { o.material.map?.dispose(); o.material.dispose(); } }); delete shots[k]; }
  const sh = ep.adegan[i], scene = new THREE.Scene(), G = new THREE.Group(); scene.add(G);
  if (!SETS[sh.set]) throw new Error('Set tidak dikenal: ' + sh.set);
  const L = { ...SETS[sh.set](G), ...(sh.cahaya || {}) };
  scene.fog = new THREE.Fog(L.kabut[0], L.kabut[1], L.kabut[2]); scene.background = new THREE.Color(L.kabut[0]);
  const sun = new THREE.DirectionalLight(L.cahaya, L.kuat); sun.position.set(...L.arah); sun.target.position.set(0, 0.6, -1.4); scene.add(sun, sun.target); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -5.5, right: 5.5, top: 5.5, bottom: -5.5, near: 0.1, far: 26 }); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.025; sun.shadow.radius = 5;
  scene.add(new THREE.HemisphereLight(...L.atasBawah));
  const goyang = []; G.traverse((o) => { if (o.userData.goyang !== undefined) goyang.push(o); });
  const blobTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 4, 64, 64, 62); q.addColorStop(0, 'rgba(40,18,10,.62)'); q.addColorStop(1, 'rgba(40,18,10,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const cast = (sh.tokoh || []).map((a, n) => {
    const cfg = resolveCast(a.id), c = document.createElement('canvas'); c.width = CW; c.height = CH;
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
    const geo = new THREE.PlaneGeometry(CW * UNIT, CH * UNIT); geo.translate(0, (FOOT - CH / 2) * UNIT, 0);
    const mat = new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.35, color: new THREE.Color(L.tint), side: THREE.DoubleSide, fog: false });
    const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: 0.5, side: THREE.DoubleSide });
    const blob = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.5), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false })); blob.rotation.x = -Math.PI / 2; blob.renderOrder = -1;
    scene.add(m, blob); return { a, cfg, ctx: c.getContext('2d'), t, m, blob, seed: n * 1.9 + i };
  });
  // partikel melayang (debu cahaya)
  const R = rng(i + 3), dust = []; const dm = new THREE.MeshBasicMaterial({ color: '#fff2c8', transparent: true, opacity: 0.55, depthWrite: false });
  for (let q = 0; q < (sh.debu ?? 26); q++) { const m = new THREE.Mesh(new THREE.CircleGeometry(0.006 + R() * 0.012, 8), dm); m.userData.p = [(R() - 0.5) * 5, 0.3 + R() * 3, -4 + R() * 6, R() * 6]; scene.add(m); dust.push(m); }
  return (shots[i] = { sh, scene, cast, goyang, dust });
}

const find = (keys, t) => { let i = 0; while (i < keys.length - 1 && keys[i + 1].t <= t) i++; return i; };

function camAt(sh, t) {
  const K = sh.kamera, i = find(K, t), a = K[i], b = K[i + 1]; let p = [...a.dari], l = [...a.ke], f = a.fov ?? 40, z = a.fokus, kb = a.kabur ?? 0.85, r = a.miring || 0;
  if (b) { const e = EASE[b.gerak || 'halus'](clamp((t - a.t) / Math.max(1e-6, b.t - a.t))); const m = (x, y) => x + (y - x) * e; p = p.map((x, q) => m(x, b.dari[q])); l = l.map((x, q) => m(x, b.ke[q])); f = m(f, b.fov ?? 40); kb = m(kb, b.kabur ?? 0.85); r = m(r, b.miring || 0); if (z !== undefined && b.fokus !== undefined) z = m(z, b.fokus); }
  const h = sh.genggam ?? 1; p[0] += (Math.sin(t * 1.3) * 0.012 + Math.sin(t * 2.9 + 1) * 0.005) * h; p[1] += (Math.sin(t * 1.7 + 2) * 0.01) * h;
  for (const g of sh.guncang || []) { const q = t - g.t; if (q >= 0 && q < 0.45) { const A = (g.kuat || 1) * 0.05 * (1 - q / 0.45) ** 2; p[0] += Math.sin(q * 70) * A; p[1] += Math.cos(q * 61) * A; } }
  return { p, l, f, z: z ?? Math.hypot(p[0] - l[0], p[1] - l[1], p[2] - l[2]), kb, r };
}

function castAt(o, t) {
  const K = o.a.kunci, i = find(K, t), a = K[i], b = K[i + 1];
  // nilai yang diwariskan dari kunci sebelumnya
  const inh = (k, d, upto = i) => { for (let q = upto; q >= 0; q--) if (K[q][k] !== undefined) return K[q][k]; return d; };
  const pose = POSE[inh('pose', 'diam')], prev = i ? POSE[inh('pose', 'diam', i - 1)] : pose; if (!pose) throw new Error('Pose tidak dikenal: ' + inh('pose'));
  const dt = t - a.t, st = { t, seed: o.seed }; st.pose = i ? mixPose(prev, pose, EASE.pantul(clamp(dt / 0.32))) : pose;
  st.eks = inh('eks', 'datar'); if (!EKSPRESI.includes(st.eks)) throw new Error('Ekspresi tidak dikenal: ' + st.eks);
  if (i && a.eks !== undefined && a.eks !== inh('eks', 'datar', i - 1) && dt < 0.4) st.squash = -0.055 * Math.sin(dt / 0.4 * Math.PI * 2) * (1 - dt / 0.4);
  let x = inh('x', 0), z = inh('z', 0); const j = b && (b.x !== undefined || b.z !== undefined) ? b : null; st.turn = inh('hadap', 0); st.look = inh('lirik', 0);
  if (j) { const tx = j.x ?? x, tz = j.z ?? z, D = b.t - a.t, go = Math.hypot(tx - x, tz - z); if (go > 0.02) { const e = clamp(dt / D), env = clamp(Math.min(dt / 0.12, (D - dt) / 0.16)); st.jalan = env * (o.a.geser ? 0 : 1); st.fase = dt * 9.5; x += (tx - x) * e; z += (tz - z) * e; if (st.turn === 0) st.turn = Math.sign(tx - x) * 0.9 * env; } }
  const bl = (t * 0.37 + o.seed * 0.31) % 1; st.blink = bl < 0.035 ? 1 : 0;
  const bicara = (o.a.bicara || []).find((q) => t >= q[0] && t < q[1]); if (bicara) st.talk = Math.abs(Math.sin(t * 15)) * 0.7 + Math.abs(Math.sin(t * 9.1)) * 0.3;
  const pn = inh('pose', 'diam'); st.tunjuk = pn === 'tunjuk'; st.lambai = pn === 'lambai' && dt > 0.25; if (st.eks === 'tertawa') st.tilt = Math.sin(t * 13) * 0.03;
  if (inh('lompat', 0) && dt < 0.42) o.jump = Math.sin(dt / 0.42 * Math.PI) * inh('lompat', 0); else o.jump = 0; if (a.lompat === undefined) o.jump = 0;
  const bd = inh('benda', null); if (bd) { st.benda = { ...bd }; if (bd.tulisDari !== undefined) st.benda.tulis = clamp((t - bd.tulisDari) / (bd.tulisLama || 1)); }
  return { st, x, z, balik: inh('balik', false), tampil: inh('tampil', true) };
}

export async function init(episode) {
  ep = episode; W = ep.lebar || 1080; H = ep.tinggi || 1920;
  await Promise.all([document.fonts.load('800 80px Montserrat'), document.fonts.load('80px PatrickHand')]);
  renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.NoToneMapping; renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 }); rt.depthTexture = new THREE.DepthTexture(W, H, THREE.UnsignedIntType);
  post = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, vertexShader: 'varying vec2 v; void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: FRAG, uniforms: { tC: { value: rt.texture }, tD: { value: rt.depthTexture }, iVP: { value: new THREE.Matrix4() }, pVP: { value: new THREE.Matrix4() }, px: { value: new THREE.Vector2(1 / W, 1 / H) }, near: { value: 0.1 }, far: { value: 60 }, fokus: { value: 4 }, kabur: { value: 1 }, gerak: { value: 0.6 }, ao: { value: 0.55 } } });
  postScene = new THREE.Scene(); postScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), post)); postCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  cam = new THREE.PerspectiveCamera(40, W / H, 0.1, 60);
  out = document.createElement('canvas'); out.width = W; out.height = H; octx = out.getContext('2d'); clean = document.createElement('canvas'); clean.width = W; clean.height = H; cctx = clean.getContext('2d'); document.body.append(out);
}

function setCam(sh, t) { const c = camAt(sh, t); cam.position.set(...c.p); cam.fov = c.f; cam.up.set(Math.sin(c.r), Math.cos(c.r), 0); cam.lookAt(...c.l); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); return c; }
const vp = () => new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse);

function subtitle(g, t) {
  const S = ep.subtitle || []; const s = S.find((q) => t >= q.t0 && t < q.t1); if (!s) return; const gaya = ep.gayaSubtitle || {};
  const k = 0.82 + 0.18 * EASE.pantul(clamp((t - s.t0) / 0.13)), fs = (gaya.ukuran || 74) * W / 1080; g.save(); g.translate(W / 2, H * (gaya.y || 0.7)); g.scale(k, k); g.font = `800 ${fs}px Montserrat`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  const mw = g.measureText(s.teks).width; if (mw > W * 0.88) g.scale(W * 0.88 / mw, W * 0.88 / mw);
  g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 14; g.shadowOffsetY = 7; g.lineWidth = fs * 0.24; g.strokeStyle = gaya.garis || '#15101a'; g.strokeText(s.teks, 0, 0); g.shadowColor = 'transparent'; g.fillStyle = s.aksen ? (gaya.aksen || '#ffd54a') : (gaya.warna || '#ffffff'); g.fillText(s.teks, 0, 0); g.restore();
}
function watermark(g) { if (!ep.watermark) return; g.save(); g.font = `800 ${24 * W / 1080}px Montserrat`; g.globalAlpha = 0.55; g.fillStyle = '#fff'; g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 6; g.textAlign = 'right'; if ('letterSpacing' in g) g.letterSpacing = '2px'; g.fillText(ep.watermark, W * 0.94, H * 0.145); g.restore(); }

export function renderAt(t) {
  const A = ep.adegan; let i = A.length - 1; while (i > 0 && A[i].t0 > t) i--; const S = buildShot(i), lt = t - A[i].t0, fps = ep.fps || 30;
  setCam(A[i], Math.max(0, lt - 1 / fps)); prevVP = vp(); const c = setCam(A[i], lt);
  for (const o of S.goyang) o.rotation.x = Math.sin(t * 1.6 + o.userData.goyang) * 0.05;
  for (const d of S.dust) { const [x, y, z, s] = d.userData.p; d.position.set(x + Math.sin(t * 0.4 + s) * 0.25, y + Math.sin(t * 0.3 + s * 2) * 0.2, z); d.lookAt(cam.position); }
  for (const o of S.cast) {
    const q = castAt(o, lt); o.m.visible = o.blob.visible = q.tampil; if (!q.tampil) continue;
    drawCharacter(o.ctx, o.cfg, q.st); o.t.needsUpdate = true; const y = (o.a.tinggi || 0) + o.jump;
    o.m.position.set(q.x, y, q.z); o.m.scale.x = q.balik ? -1 : 1; o.m.rotation.y = Math.atan2(cam.position.x - q.x, cam.position.z - q.z) * 0.8; o.m.userData.d = 0;
    o.blob.position.set(q.x, 0.018 + (o.a.tinggi || 0), q.z + 0.02); const bs = (o.cfg.skala || 1) * (1 - Math.min(0.5, o.jump)); o.blob.scale.set(bs, bs, 1);
  }
  renderer.setRenderTarget(rt); renderer.render(S.scene, cam);
  const u = post.uniforms; u.iVP.value.copy(vp()).invert(); u.pVP.value.copy(prevVP); u.fokus.value = c.z; u.kabur.value = c.kb; u.gerak.value = ep.motionBlur ?? 0.7; renderer.setRenderTarget(null); renderer.render(postScene, postCam);
  cctx.drawImage(renderer.domElement, 0, 0); octx.drawImage(clean, 0, 0);
  const kd = A[i].kedip; if (kd && lt < kd) { octx.fillStyle = cctx.fillStyle = `rgba(255,250,235,${(1 - lt / kd) * 0.8})`; octx.fillRect(0, 0, W, H); cctx.fillRect(0, 0, W, H); }
  watermark(octx); if (!ep.tanpaSubtitle) subtitle(octx, t);
}
const b64 = (c, fmt, q) => c.toDataURL(fmt, q).split(',')[1];
export function frame(t, wantClean, fmt = 'image/jpeg') { renderAt(t); return [b64(out, fmt, 0.96), wantClean ? b64(clean, fmt, 0.96) : null]; }

// Ekspor PNG transparan satu karakter
export async function pngKarakter(id, pose, eks, benda) {
  await document.fonts.load('80px PatrickHand'); const c = document.createElement('canvas'); c.width = CW; c.height = CH;
  drawCharacter(c.getContext('2d'), CAST[id], { pose: POSE[pose], eks, benda, tunjuk: pose === 'tunjuk', t: 0 }); return b64(c, 'image/png');
}
export { CAST, POSE, EKSPRESI, SETS };
