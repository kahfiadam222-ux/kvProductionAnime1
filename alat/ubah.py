import re
s=open('anime.js').read()
# aksen kontras tiap elemen
ak=dict(api='#ff1f7a',air='#7a4bff',petir='#00d4ff',angin='#2f6bff',tanah='#ff5a2a',es='#b45cff',cahaya='#ff5a9a',gelap='#ff1f6e',alam='#ffc821',magma='#ff1f5a',cermin='#ff6fd0',racun='#ff2fb8',kuat='#ffb81f',lentur='#6a3dff',manipulasi='#ff3d8f',meniru='#3fd0ff')
for k,v in ak.items():
    s,n=re.subn(r"(\b%s: \{ nama: '[A-Z]+', w: \[[^\]]+)\]"%k, r"\1, '%s']"%v, s); assert n==1,k
i=s.index("function buku(");j=s.index("// ---------- 16 PETARUNG"); buku=s[i:j]
a=s.index("const APOSE") if "const APOSE" in s else 0
pre=s[:s.index("export const AW")]+'''export const AW = 2300, AH = 2200, AFOOT = 1820;
// Tubuh tabung ramping + anggota gerak stick. Bahu (+-104,-850), pinggul -430, kepala -1062.
const P = (o) => ({ lx: -165, ly: -470, rx: 175, ry: -480, sl: -1, sr: 1, lean: 0, tilt: 0, hy: 0, sj: 1.9, rot: 0, kk: 0, ...o });
export const APOSE = {
  diam: P({}), siaga: P({ lx: -190, ly: -560, rx: 285, ry: -560, sj: -0.75, lean: 0.08, kk: 85, tilt: 0.06 }),
  ancang: P({ lx: 210, ly: -640, rx: -170, ry: -960, sr: -1, sj: -2.75, lean: -0.16, kk: 105, tilt: 0.1 }),
  tebas: P({ lx: -300, ly: -720, rx: 430, ry: -560, sj: 0.38, lean: 0.34, kk: 165, tilt: -0.12 }),
  tusuk: P({ lx: -300, ly: -790, rx: 500, ry: -800, sj: -0.03, lean: 0.28, kk: 175, tilt: -0.08 }),
  rapal: P({ lx: -230, ly: -640, rx: 480, ry: -880, sj: -0.3, lean: 0.07, kk: 80 }),
  angkat: P({ lx: -260, ly: -620, rx: 200, ry: -1230, sr: 0.5, sj: -1.4, kk: 70 }),
  melayang: P({ lx: -390, ly: -760, rx: 390, ry: -760, sl: 0.8, sr: -0.8, sj: -0.95, kk: -34, tilt: 0.05 }),
  terpental: P({ lx: -330, ly: -1060, rx: 360, ry: -1000, sl: 0.6, sr: -0.6, sj: -0.3, rot: -0.7, kk: 110, tilt: -0.22 }),
  sedekap: P({ lx: 70, ly: -690, rx: -70, ry: -660, sj: 2.0 }), hening: P({ lx: -34, ly: -700, rx: 34, ry: -700, sj: -1.5, tilt: 0.1 }),
};
APOSE.pinggang = APOSE.sedekap; APOSE.tunjuk = APOSE.rapal;

'''+s[s.index("const sh = (hex"):i]
pre=pre.replace("sh(w[1], -0.3); c.fillRect(342","w[0]; c.fillRect(342")
pre=pre.replace("'#d9a63a'","'#2a2338'")
hair=s[s.index("const HY = -700"):s.index("function badan(")]
hair=hair.replace("dot(c, c","dot(c, c")
# rambut: isi gradasi dasar -> aksen
hair=hair.replace("const w = sh(k.warnaRambut, -0.2), o","const w = grad(c, k, -0.45), o").replace("fs(c, k.warnaRambut)","fs(c, grad(c, k, 0))").replace("const w = k.warnaRambut, g = k.rambut, P0","const w = grad(c, k, 0), g = k.rambut, P0")
hi=hair.index("c.globalAlpha = 0.55; c.beginPath()"); he=hair.index("c.restore();",hi)
hair=hair[:hi]+"c.fillStyle = 'rgba(12,4,30,.38)'; poly(c, [[30, HY - 420], [420, HY - 420], [420, HY + 200], [120, HY + 200], [70, HY - 60], [110, HY - 160]]); c.fill(); c.fillStyle = sh(k.warnaRambut, 0.6); for (const [x, l] of [[-190, 90], [-140, 130], [-84, 80]]) { poly(c, [[x, HY - 190], [x + 34, HY - 214 - l * 0.4], [x + 16, HY - 190 + l * 0.6]]); c.fill(); } "+hair[he:]
hair=hair.replace("fs(c, k.warna2, 14)","fs(c, '#2a2338', 14)").replace("fs(c, '#e6b84a', 14)","fs(c, '#2a2338', 14)")
body='''
const grad = (c, k, d) => { const g = c.createLinearGradient(-140, HY - 380, 170, HY + 330); g.addColorStop(0, sh(k.warnaRambut, d)); g.addColorStop(0.55, sh(k.warnaRambut, d - 0.12)); g.addColorStop(1, d ? sh(k.ujung, d) : k.ujung); return g; };
// ---------- 16 PETARUNG ORISINAL ----------
const A = (nama, el, senjata, rambut, warnaRambut, baju, warna, extra = {}) => ({ jenis: 'anime', nama, el, senjata, rambut, warnaRambut, baju, warna, mata: ELEMEN[el].w[1], ujung: ELEMEN[el].w[4], ...extra });
export const PETARUNG = {
  bara: A('Bara', 'api', 'pedang_raksasa', 'duri', '#d42a1a', 'mantel', '#241a26', { syal: 1 }),
  tirta: A('Tirta', 'air', 'trisula', 'kuncir', '#1c5fb8', 'zirah', '#16253f'),
  guntur: A('Guntur', 'petir', 'katana', 'samping', '#f2c62a', 'mantel', '#231c3d'),
  bayu: A('Bayu', 'angin', 'kipas', 'acak', '#8fe6c2', 'rompi', '#17302f', { syal: 1 }),
  wira: A('Wira', 'tanah', 'palu', 'cepak', '#5b3a22', 'zirah', '#3a2a22', { parut: 1 }),
  salju: A('Salju', 'es', 'tombak', 'panjang', '#dcecff', 'mantel', '#1f3050'),
  surya: A('Surya', 'cahaya', 'busur', 'bob', '#f5dc8c', 'zirah', '#e9e2d2', { mata: '#e0901a' }),
  malam: A('Malam', 'gelap', 'sabit', 'kerudung', '#3a3550', 'mantel', '#120c20', { mata: '#c25cff' }),
  rimba: A('Rimba', 'alam', 'tongkat', 'panjang', '#2f7a35', 'rompi', '#20301c', { syal: 1 }),
  kawah: A('Kawah', 'magma', 'kapak', 'api', '#ff5a14', 'zirah', '#2a1518', { parut: 1, mata: '#ff9a1f' }),
  mira: A('Mira', 'cermin', 'rapier', 'bob', '#a9bce6', 'mantel', '#2c3550', { monokel: 1, mata: '#5f86d8' }),
  upas: A('Upas', 'racun', 'belati', 'samping', '#5a2490', 'mantel', '#1b1228', { masker: 1, mata: '#9be83a' }),
  baja: A('Baja', 'kuat', 'sarung_tinju', 'duri', '#2a2028', 'rompi', '#2a1418', { ikat: 1 }),
  liuk: A('Liuk', 'lentur', 'cambuk', 'kuncir', '#d43a84', 'rompi', '#2a1530'),
  dalang: A('Dalang', 'manipulasi', 'cakram', 'panjang', '#1c4a56', 'mantel', '#0e2229', { kacamata: 1 }),
  gema: A('Gema', 'meniru', 'pedang_gema', 'acak', '#e6e6f2', 'mantel', '#26263a', { heterokrom: '#ff3d8f', mata: '#3fd0ff', syal: 1 }),
};
'''
rest='''
const K = (c, fn) => { c.save(); c.translate(0, -1084); c.scale(0.66, 0.66); c.translate(0, -HY); fn(); c.restore(); };
function duo(c, k, y0, y1) { const E = ELEMEN[k.el].w, g = c.createLinearGradient(-120, y0, 120, y1); g.addColorStop(0, k.warna); g.addColorStop(0.5, k.warna); g.addColorStop(0.5, sh(k.warna, k.warna === '#e9e2d2' ? -0.2 : 0.1)); g.addColorStop(1, sh(E[0], -0.15)); return g; }
function ekor(c, k, t, w) { // ujung mantel bersudut tajam, gradasi ke warna aksen
  const E = ELEMEN[k.el].w, a = Math.sin(t * 4) * 26 - w * 90, g = c.createLinearGradient(0, -560, 0, -130); g.addColorStop(0, k.warna); g.addColorStop(0.45, sh(E[0], -0.2)); g.addColorStop(0.75, E[1]); g.addColorStop(1, E[4]);
  poly(c, [[-108, -600], [-196 + a * 0.5, -300], [-268 + a, -128], [-170 + a * 0.7, -214], [-120 + a * 0.5, -96], [-52, -230], [10, -120], [58, -236], [128 + a * 0.3, -110], [164 + a * 0.4, -226], [236 + a * 0.6, -160], [172, -330], [108, -600]]); fs(c, g, 18); }
function syal(c, k, t) { const E = ELEMEN[k.el].w; for (const [o, y, l] of [[0, -900, 1], [1.4, -880, 0.76]]) { const q = (u) => [-60 - u * 400 * l, y - Math.sin(u * 4 - t * 6 + o) * 52 * u - u * 70], up = [], dn = []; for (let i = 0; i <= 12; i++) { const u = i / 12, [x, yy] = q(u), h = 34 * (1 - u * 0.5); up.push([x, yy - h]); dn.unshift([x, yy + h]); } const e = q(1.14); poly(c, [...up, [e[0], e[1] - 30], [e[0] + 60, e[1] + 4], [e[0] - 6, e[1] + 40], ...dn]); const g = c.createLinearGradient(0, 0, -470, 0); g.addColorStop(0, E[0]); g.addColorStop(0.5, E[1]); g.addColorStop(1, E[4]); fs(c, g, 17); } }
function badan(c, k) {
  const E = ELEMEN[k.el].w, path = () => { poly(c, [[-84, -908], [84, -908], [112, -870], [122, -440], [104, -412], [-104, -412], [-122, -440], [-112, -870]]); }; path(); c.save(); c.fillStyle = duo(c, k, -900, -420); c.fill(); c.clip();
  const g = c.createLinearGradient(-120, -900, 120, -420); g.addColorStop(0, E[1]); g.addColorStop(1, E[4]);
  if (k.baju === 'mantel') { poly(c, [[-60, -912], [0, -760], [60, -912]]); fs(c, '#0f0a18', 9); poly(c, [[-14, -760], [14, -760], [40, -412], [-6, -412]]); fs(c, g); for (const [x, y] of [[-46, -700], [-46, -630], [-46, -560]]) { poly(c, [[x - 14, y], [x, y - 10], [x + 14, y], [x, y + 10]]); fs(c, E[2]); } }
  else if (k.baju === 'zirah') { poly(c, [[-130, -912], [130, -912], [96, -700], [0, -640], [-96, -700]]); fs(c, g, 12); poly(c, [[-130, -912], [0, -912], [0, -640], [-96, -700]]); fs(c, 'rgba(255,255,255,.2)'); poly(c, [[-40, -850], [0, -880], [40, -850], [0, -720]]); fs(c, '#140d1e', 9); for (let i = 0; i < 3; i++) { const y = -610 + i * 62; poly(c, [[-130, y], [0, y + 34], [130, y], [130, y + 34], [0, y + 68], [-130, y + 34]]); fs(c, sh(k.warna, 0.14), 9); } }
  else { poly(c, [[-130, -912], [-34, -912], [30, -412], [-130, -412]]); fs(c, sh(k.warna, 0.08), 9); poly(c, [[-34, -912], [-4, -912], [62, -412], [30, -412]]); fs(c, g); for (let i = 0; i < 3; i++) { poly(c, [[-130, -610 + i * 34], [6 + i * 4, -580 + i * 34]], false); fs(c, null, 8, '#d9d2c6'); } }
  c.fillStyle = '#120b1a'; c.fillRect(-140, -500, 280, 30); poly(c, [[-30, -504], [30, -504], [20, -462], [0, -448], [-20, -462]]); fs(c, E[2], 8);
  poly(c, [[34, -920], [140, -920], [140, -400], [76, -400], [98, -640], [52, -760]]); c.fillStyle = 'rgba(8,2,24,.42)'; c.fill(); poly(c, [[-112, -870], [-98, -880], [-108, -440], [-122, -440]]); fs(c, E[4]); c.restore(); path(); fs(c, null, 19);
  if (k.baju === 'zirah') for (const s of [-1, 1]) { poly(c, [[s * 58, -926], [s * 196, -930], [s * 178, -868], [s * 214, -838], [s * 140, -790], [s * 84, -846]]); fs(c, s < 0 ? g : E[0], 17); poly(c, [[s * 74, -916], [s * 176, -920], [s * 160, -888]]); fs(c, 'rgba(255,255,255,.5)'); }
  if (k.baju === 'mantel') for (const s of [-1, 1]) { poly(c, [[s * 12, -872], [s * 118, -1010], [s * 146, -906], [s * 96, -840]]); fs(c, s < 0 ? sh(k.warna, 0.12) : k.warna, 16); seg(c, [[s * 112, -990], [s * 134, -908]], 8, E[4]); }
}
function lengan(c, k, x0, y0, x1, y1, bend) {
  const L = 212, E = ELEMEN[k.el].w; let dx = x1 - x0, dy = y1 - y0, d = Math.hypot(dx, dy) || 1; const m = 2 * L * 0.985; if (d > m) { x1 = x0 + dx / d * m; y1 = y0 + dy / d * m; dx = x1 - x0; dy = y1 - y0; d = m; }
  const h = Math.sqrt(Math.max(0, L * L - d * d / 4)) * bend, ex = (x0 + x1) / 2 + dy / d * h, ey = (y0 + y1) / 2 - dx / d * h; c.lineJoin = 'round'; seg(c, [[x0, y0], [ex, ey], [x1, y1]], 30, INK);
  if (k.baju !== 'rompi') { seg(c, [[x0, y0], [x0 + (ex - x0) * 0.8, y0 + (ey - y0) * 0.8]], 54, INK); seg(c, [[x0, y0], [x0 + (ex - x0) * 0.76, y0 + (ey - y0) * 0.76]], 24, sh(k.warna, 0.1)); }
  const a = Math.atan2(y1 - ey, x1 - ex); c.save(); c.translate(x1, y1); c.rotate(a); poly(c, [[-118, -20], [-34, -36], [-18, 0], [-34, 36], [-118, 20]]); const g = c.createLinearGradient(-118, 0, -18, 0); g.addColorStop(0, E[0]); g.addColorStop(1, E[4]); fs(c, g, 13); c.restore(); return [x1, y1, a];
}
function wajah(c, k, st) {
  const e = st.eks || 'datar', CY = -1062, r = 164, bl = st.blink; c.save();
  const mk = () => { c.beginPath(); c.moveTo(-r, CY - 20); c.bezierCurveTo(-r, CY - 215, r, CY - 215, r, CY - 20); c.bezierCurveTo(r, CY + 82, 78, CY + 142, 0, CY + 168); c.bezierCurveTo(-78, CY + 142, -r, CY + 82, -r, CY - 20); c.closePath(); };
  mk(); c.fillStyle = '#f7f3f2'; c.fill(); c.save(); c.clip(); poly(c, [[40, CY - 240], [240, CY - 240], [240, CY + 200], [30, CY + 200], [92, CY + 60], [58, CY + 10], [108, CY - 60]]); c.fillStyle = '#b9aed0'; c.fill(); poly(c, [[-200, CY - 240], [200, CY - 240], [200, CY - 56], [90, CY - 34], [40, CY - 62], [-30, CY - 30], [-90, CY - 62], [-200, CY - 40]]); c.fillStyle = 'rgba(70,45,110,.38)'; c.fill(); c.restore(); mk(); fs(c, null, 19);
  c.translate((st.turn || 0) * 26 + (st.look || 0) * 4, 0); const y = CY + 22, lebar = e === 'kaget' ? 30 : e === 'datar' ? 14 : e === 'marah' ? 18 : 19;
  for (const s of [-1, 1]) { const col = s > 0 && k.heterokrom ? k.heterokrom : k.mata; c.save(); c.translate(s * 68, y); c.scale(s, 1);
    const mir = e === 'sedih' ? 10 : e === 'kaget' ? -6 : -16; // sudut luar naik
    if (bl || e === 'tertawa') { seg(c, [[-40, 10], [0, e === 'tertawa' ? -6 : 14], [46, e === 'tertawa' ? 6 : mir + 6]], 12, INK); }
    else { const q = () => poly(c, [[-42, 8], [-22, -lebar * 0.75], [20, -lebar + mir * 0.4], [54, mir], [30, lebar * 0.8], [-14, lebar * 0.95]]); q(); c.fillStyle = '#fff'; c.fill(); c.save(); c.clip(); const g = c.createLinearGradient(0, -30, 0, 30); g.addColorStop(0, sh(col, -0.55)); g.addColorStop(1, sh(col, 0.35)); poly(c, [[-16, 0], [4, -40], [24, 0], [4, 40]].map((p) => [p[0] * (e === 'kaget' ? 0.6 : 1) + (st.look || 0) * 8 * s, p[1] * (e === 'kaget' ? 0.5 : 1)])); fs(c, g); poly(c, [[2, -16], [7, 0], [2, 16], [-3, 0]]); fs(c, INK); c.fillStyle = '#fff'; c.fillRect(-8, -9, 8, 7); c.restore(); q(); fs(c, null, 5); seg(c, [[-46, 6], [-22, -lebar * 0.8], [20, -lebar + mir * 0.4], [64, mir - 6]], 14, INK); }
    const by = e === 'kaget' ? -58 : e === 'marah' || e === 'licik' ? -30 : -38, bt = e === 'sedih' ? [-10, 10] : e === 'bingung' && s > 0 ? [-10, -18] : [14, -16]; poly(c, [[-46, by + bt[0]], [16, by + bt[1] * 0.4 - 8], [66, by + bt[1]], [16, by + bt[1] * 0.4 + 6]]); fs(c, sh(k.warnaRambut, -0.65)); c.restore(); }
  const my = CY + 98; if (!k.masker) { if (st.talk > 0.15 || e === 'kaget') { poly(c, [[-24, my - 4], [24, my - 4], [14, my + 10 + (st.talk || 0.7) * 18], [-14, my + 10 + (st.talk || 0.7) * 18]]); fs(c, '#4a0f22', 9); } else if (e === 'marah') { poly(c, [[-42, my - 8], [42, my - 8], [34, my + 16], [-34, my + 16]]); fs(c, '#fff', 9); seg(c, [[-38, my + 4], [38, my + 4]], 5, INK); for (const x of [-16, 4, 20]) seg(c, [[x, my - 6], [x, my + 14]], 4, INK); } else if (e === 'tertawa') { poly(c, [[-56, my - 22], [0, my - 4], [56, my - 22], [30, my + 26], [-30, my + 26]]); fs(c, '#4a0f22', 9); poly(c, [[-48, my - 18], [-30, my + 2], [-18, my - 9], [0, my + 4], [18, my - 9], [30, my + 2], [48, my - 18], [0, my - 4]]); fs(c, '#fff'); } else if (e === 'licik' || e === 'senang') seg(c, [[-28, my + 4], [14, my + 8], [44, my - 12]], 9, INK); else seg(c, e === 'sedih' ? [[-22, my + 8], [0, my], [22, my + 8]] : [[-22, my + 2], [20, my]], 9, INK); }
  else { poly(c, [[-160, CY + 40], [0, CY + 66], [160, CY + 40], [112, CY + 122], [0, CY + 172], [-112, CY + 122]]); const g = c.createLinearGradient(-150, 0, 150, 0); g.addColorStop(0, '#2a1c40'); g.addColorStop(1, '#120a1e'); fs(c, g, 15); for (const s of [-1, 1]) { poly(c, [[s * 34, CY + 92], [s * 92, CY + 82], [s * 74, CY + 112], [s * 36, CY + 120]]); fs(c, k.mata); } }
  if (k.parut) { seg(c, [[-96, CY - 26], [-62, CY + 84]], 9, '#a3243c'); }
  if (k.monokel) { c.beginPath(); c.arc(70, y, 58, 0, TAU); fs(c, 'rgba(180,215,255,.22)', 8, '#2a2338'); seg(c, [[124, y + 18], [150, y + 130]], 5, '#8f8aa8'); }
  if (k.kacamata) { for (const s of [-1, 1]) { poly(c, [[s * 12, y - 26], [s * 132, y - 38], [s * 118, y + 26], [s * 30, y + 32]]); fs(c, 'rgba(23,184,196,.24)', 9); poly(c, [[s * 30, y - 24], [s * 62, y - 28], [s * 38, y + 26]]); fs(c, 'rgba(255,255,255,.45)'); } }
  c.restore();
}
/** st sama dengan drawCharacter; tambahan: st.rapal, st.buku, st.tanpaSenjata */
export function drawAnime(c, k, st) {
  const p = { ...APOSE.diam, ...st.pose }, t = st.t || 0, w = st.jalan || 0, f = st.fase || 0, E0 = ELEMEN[k.el].w; c.clearRect(0, 0, AW, AH); c.save(); c.lineCap = 'butt'; c.lineJoin = 'miter'; c.miterLimit = 4; c.translate(AW / 2, AFOOT);
  const br = Math.sin(t * 2.6 + (st.seed || 0)) * 0.006, sq = (st.squash || 0) * 0.5 + br, bob = -Math.abs(Math.sin(f)) * 26 * w + Math.abs(p.kk) * 0.42; c.translate(0, -600); c.rotate(p.rot); c.translate(0, 600);
  const T = () => { c.translate(0, -430 + bob); c.rotate(p.lean + Math.sin(f) * 0.03 * w); c.scale(1 - sq, 1 + sq); c.translate(0, 430); };
  if (k.syal) { c.save(); T(); syal(c, k, t); c.restore(); }
  if (k.baju === 'mantel') { c.save(); T(); ekor(c, k, t, w + Math.max(0, p.lean)); c.restore(); }
  for (const s of [-1, 1]) { const fx = s * (62 + p.kk) + s * -Math.sin(f) * 130 * w, up = Math.max(0, s * -Math.cos(f)) * 90 * w + (p.kk < 0 && s < 0 ? 130 : 0), hip = [s * 52, -420 + bob]; const kn = [(hip[0] + fx) / 2 + 26 + (p.kk > 60 ? s * 22 : 0), (hip[1] - 60 - up) / 2 - 14]; c.lineJoin = 'round'; seg(c, [hip, kn, [fx, -60 - up]], 33, INK); c.save(); c.translate(fx, -up); c.scale(p.kk > 60 ? s : 1, 1); poly(c, [[-34, -150], [34, -146], [36, -52], [100, -16], [100, 0], [-38, 0]]); const g = c.createLinearGradient(0, -150, 0, 0); g.addColorStop(0, E0[4]); g.addColorStop(0.3, sh(E0[0], -0.25)); g.addColorStop(1, '#150d1e'); fs(c, g, 15); c.restore(); }
  T(); const tl = p.tilt + Math.sin(t * 1.7 + (st.seed || 0)) * 0.01 + (st.tilt || 0) * 0.5, Hd = (fn) => { c.save(); c.translate(0, -915 + p.hy); c.rotate(tl - p.lean * 0.55); c.translate(0, 915); fn(); c.restore(); };
  Hd(() => K(c, () => rambutBelakang(c, { ...k, warna2: E0[4] }, t))); const dk = p.lx > -40; let tk; if (!dk) tk = lengan(c, k, -100, -858, p.lx + Math.sin(f) * 80 * w, p.ly, p.sl); badan(c, k);
  Hd(() => { wajah(c, k, st); c.lineJoin = 'miter'; K(c, () => { rambutDepan(c, { ...k, warna2: E0[4] }, t); if (k.ikat) { poly(c, [[-268, HY - 96], [0, HY - 128], [268, HY - 96], [268, HY - 40], [0, HY - 72], [-268, HY - 40]]); fs(c, '#d9d2c6', 20); poly(c, [[-60, HY - 126], [60, HY - 126], [46, HY - 66], [-46, HY - 66]]); fs(c, '#3a3448', 16); lambang(c, 'kuat', 1, '#fff'); } }); });
  if (st.buku !== false) { c.save(); c.translate(-330, -900); c.lineJoin = 'round'; buku(c, k.el, 0, 0, t, st.rapal); c.restore(); }
  if (dk) tk = lengan(c, k, -100, -858, p.lx, p.ly, p.sl); const kn = lengan(c, k, 100, -858, p.rx - Math.sin(f) * 80 * w, p.ry, p.sr);
  const tangan = (q) => { c.save(); c.translate(q[0], q[1]); c.rotate(q[2]); poly(c, [[-20, -32], [30, -34], [50, -8], [46, 22], [16, 36], [-20, 30]]); fs(c, '#1d1526', 13); poly(c, [[4, -26], [30, -28], [42, -6], [10, -4]]); fs(c, E0[4]); c.restore(); };
  if (k.senjata && !st.tanpaSenjata) { const G = c.createLinearGradient(40, -60, 640, 60); G.addColorStop(0, E0[1]); G.addColorStop(0.62, E0[1]); G.addColorStop(1, E0[4]); const E = [E0[0], G, E0[2], E0[3], E0[4]], sk = 1.12;
    if (['sarung_tinju', 'belati', 'kipas'].includes(k.senjata)) { c.save(); c.translate(tk[0], tk[1]); c.rotate(k.senjata === 'sarung_tinju' ? tk[2] : Math.PI - p.sj * 0.9); c.scale(k.senjata === 'sarung_tinju' ? 0.8 : 0.9, k.senjata === 'sarung_tinju' ? 0.8 : -0.9); SENJATA[k.senjata](c, E, t); c.restore(); }
    c.save(); c.translate(kn[0], kn[1]); c.rotate(k.senjata === 'sarung_tinju' ? kn[2] : p.sj); c.scale(k.senjata === 'sarung_tinju' ? 0.8 : sk, k.senjata === 'sarung_tinju' ? 0.8 : sk); const g = c.createRadialGradient(300, 0, 30, 300, 0, 400); g.addColorStop(0, E0[4]); g.addColorStop(1, 'rgba(255,255,255,0)'); c.globalAlpha = st.rapal ? 0.5 : 0.22; c.fillStyle = g; c.fillRect(-100, -400, 800, 800); c.globalAlpha = 1; SENJATA[k.senjata](c, E, t); c.restore(); }
  if (k.senjata !== 'sarung_tinju' || st.tanpaSenjata) { tangan(tk); tangan(kn); }
  c.restore();
}
'''
buku=buku.replace("fs(c, null, 8, '#e6b84a')","fs(c, null, 8, w[4])").replace("dot(c, a, b, 15, '#e6b84a', 9)","{ poly(c, [[a - 20, b], [a, b - 20], [a + 20, b], [a, b + 20]]); fs(c, w[4], 8); }").replace("fs(c, w[0], 17)","fs(c, '#17101f', 17)").replace("fs(c, w[0], 16)","fs(c, '#17101f', 16)")
open('anime.js','w').write(pre+buku+hair.split("const spikes")[0]+body+"const spikes"+hair.split("const spikes",1)[1]+rest)

s=open('efek.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("glow(c, 0, 0, 500, w[1], 0.6);","glow(c, 0, 0, 500, w[4], 0.55);")
r("fs(c, null, 5, g); c.restore(); } c.restore();","fs(c, null, 8, w[4]); c.restore(); } c.restore();")
r("glow(c, 0, 60, 500 * (0.9 + 0.05 * Math.sin(t * 17)), el === 'gelap' ? w[2] : w[1], 0.75 * k);","glow(c, 0, 60, 500, w[4], 0.55 * k); glow(c, 0, 120, 380, el === 'gelap' ? w[2] : w[1], 0.8 * k); for (let i = 0; i < 9; i++) { const x = (i - 4) * 62, h = (520 + 200 * Math.sin(t * 13 + i * 2.1)) * k; poly(c, [[x - 26, 420], [x + Math.sin(t * 9 + i) * 24, 420 - h], [x + 26, 420]]); c.fillStyle = rgba(i % 2 ? w[4] : w[2], 0.3); c.fill(); }")
# peluru: kepala runcing, bukan bola
i=s.index("glow(c, 240, 0, 260, w[2], 0.95);"); j=s.index("c.restore(); },",i)
s=s[:i]+"glow(c, 250, 0, 250, w[4], 0.95); for (const [q, col] of [[1, w[0]], [0.82, w[4]], [0.66, w[1]], [0.46, w[2]], [0.27, w[3]]]) { c.save(); c.translate(250, 0); c.scale(q, q); poly(c, [[245, 0], [60, -92], [-30, -178], [-20, -88], [-330, -60], [-120, 0], [-330, 60], [-20, 88], [-30, 178], [60, 92]]); c.fillStyle = col; c.fill(); if (q === 1) fs(c, null, 14); c.restore(); } "+s[j:]
r("g.addColorStop(0, rgba(w[1], 0)); g.addColorStop(1, rgba(w[2], 0.85)); c.beginPath(); c.moveTo(-490, 0); c.quadraticCurveTo(0, -210, 260, -130); c.arc(260, 0, 130, -Math.PI / 2, Math.PI / 2); c.quadraticCurveTo(0, 210, -490, 0);","g.addColorStop(0, rgba(w[4], 0)); g.addColorStop(0.5, rgba(w[4], 0.8)); g.addColorStop(1, rgba(w[1], 0.9)); poly(c, [[-500, -20], [-200, -70], [-330, -120], [240, -120], [240, 120], [-360, 110], [-180, 60], [-500, 20]]);")
# ledakan: paku tajam dua warna
i=s.index("glow(c, 0, 0, 505 * cl(0.4 + e)"); j=s.index("for (let i = 0; i < 38; i++)",i)
s=s[:i]+"glow(c, 0, 0, 505 * cl(0.4 + e), w[4], f); const paku = (n, r0, r1, col, o) => { poly(c, [...Array(n * 2)].map((_, i) => { const a = i / (n * 2) * TAU + o, q = i % 2 ? r0 : r1 * (0.7 + 0.3 * Math.sin(i * 5.3 + o * 7)); return [Math.cos(a) * q, Math.sin(a) * q]; })); c.fillStyle = col; c.fill(); }; c.globalAlpha = cl(f * 1.7); paku(17, 130 + 140 * e, 220 + 290 * e, w[0], 0); paku(15, 110 + 130 * e, 190 + 270 * e, w[4], 0.12); paku(13, 95 + 110 * e, 150 + 230 * e, w[1], 0.3); paku(11, 75 + 80 * e, 110 + 170 * e, w[2], 0.5); if (u < 0.5) paku(9, 55 + 50 * e, 80 + 110 * e, '#fff', 0.7); if (u > 0.3) { c.globalCompositeOperation = 'destination-out'; c.globalAlpha = 1; paku(13, 330 * (u - 0.3), 560 * (u - 0.3), '#000', 0.2); c.globalCompositeOperation = 'source-over'; } c.globalAlpha = 1; "+s[j:]
# tebasan: sabit berujung runcing
i=s.index("for (const [r1, r2, col] of [[470, 300, w[0]]"); j=s.index("const R = rng(3);",i)
s=s[:i]+"const am = (a0 + a1) / 2, sab = (ro, th, col) => { const A = [], B = [], n = 40; for (let i = 0; i <= n; i++) { const v = i / n, a = a0 + (a1 - a0) * v, h = th * Math.sin(Math.PI * Math.pow(v, 0.62)); A.push([Math.cos(a) * ro, Math.sin(a) * ro]); B.unshift([Math.cos(a) * (ro - h), Math.sin(a) * (ro - h)]); } poly(c, [...A, ...B]); c.fillStyle = col; c.fill(); }; sab(490, 215, w[0]); sab(480, 176, w[4]); sab(470, 132, w[1]); sab(462, 80, w[2]); sab(456, 34, '#fff'); "+s[j:]
# jurus: kesan lebih keras
r("dot(c, 180 + Math.cos(a) * r, (-250 + Math.sin(a) * r) * k + 470 * (1 - k), 38 + 12 * Math.sin(t * 9 + i * 2), w[3], 8, w[1]);","at(c, 180 + Math.cos(a) * r, (-250 + Math.sin(a) * r) * k + 470 * (1 - k), a, 1 + 0.2 * Math.sin(t * 9 + i * 2), () => { poly(c, [[-26, -34], [86, 0], [-26, 34], [6, 0]]); fs(c, w[3], 8, w[4]); });")
r("c.closePath(); c.fillStyle = col; c.fill(); if (s === 1) fs(c, null, 14);","c.closePath(); const g = c.createLinearGradient(-440, 0, 440, -800); g.addColorStop(0, col); g.addColorStop(0.55, col); g.addColorStop(1, s === 0.74 ? w[3] : w[4]); c.fillStyle = g; c.fill(); if (s === 1) fs(c, null, 14);")
r("lidah(c, 900 * k, 230, [w[0], w[1], w[2]]","lidah(c, 900 * k, 230, [w[4], w[1], w[2]]")
r("i % 2 ? [w[0], w[1], w[2]] : [w[1], w[2], w[3]]","i % 2 ? [w[0], w[4], w[1]] : [w[4], w[1], w[2]]")
i=s.index("const e = P[P.length - 1]; if (k > 0.9)"); j=s.index("} for (let i = 0; i < 12; i++) { const p = (t * 0.4",i)
s=s[:i]+"P.forEach((p, i) => { if (i % 3 === 1) at(c, p[0], p[1], i % 2 ? 0 : Math.PI, 1, () => { poly(c, [[16, -16], [64, -10], [16, 14]]); fs(c, w[4], 8); }); }); const e = P[P.length - 1]; at(c, e[0], e[1], -Math.PI / 2, 1, () => { poly(c, [[-30, -34], [96, 0], [-30, 34], [0, 0]]); fs(c, w[4], 10); }); "+s[j:]
r("fs(c, w[2], 20, w[0]); for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 92, -70, 62, 74, s * 0.25, 0, TAU); fs(c, w[0]); dot(c, s * 92, -62, 21 + 6 * Math.sin(t * 12), w[3]); } poly(c, [[0, 6], [-24, 52], [24, 52]]); fs(c, w[0]);","fs(c, '#1a0b2a', 20, w[2]); for (const s of [-1, 1]) { poly(c, [[s * 30, -30], [s * 160, -118], [s * 150, -34], [s * 84, 6]]); fs(c, w[2]); poly(c, [[s * 62, -36], [s * 140, -88], [s * 130, -44], [s * 88, -18]]); fs(c, w[3]); } poly(c, [[0, 10], [-22, 58], [22, 58]]); fs(c, w[4]);")
r("fs(c, null, 13, w[0]); } c.restore(); for (let i = 0; i < 20","fs(c, null, 13, w[2]); } c.restore(); for (let i = 0; i < 20")
r("[[w[0], 1, 0], [w[1], 0.88, 1]]","[[w[0], 1, 0], [w[4], 0.92, 0.4], [w[1], 0.82, 1]]")
r("fs(c, i % 2 ? w[2] : w[3]); c.restore(); } for (let i = 0; i < 3","fs(c, i % 2 ? w[4] : w[1]); c.restore(); } for (let i = 0; i < 3")
r("[[128, INK], [98, w[1]], [30, w[2]]]","[[128, INK], [98, w[4]], [58, w[1]], [16, w[3]]]")
r("tinju = (c, r, w) => { c.beginPath(); c.roundRect(-r, -r * 0.78, r * 1.7, r * 1.56, r * 0.42); fs(c, w[1], r * 0.12);","tinju = (c, r, w) => { poly(c, [[-r, -r * 0.6], [-r * 0.2, -r * 0.8], [r * 0.6, -r * 0.76], [r * 0.7, r * 0.7], [-r * 0.3, r * 0.8], [-r, r * 0.55]]); fs(c, '#1d1424', r * 0.12); poly(c, [[-r * 0.9, -r * 0.5], [-r * 0.2, -r * 0.7], [r * 0.2, -r * 0.7], [-r * 0.4, r * 0.1], [-r * 0.9, r * 0.2]]); fs(c, w[1]);")
s=re.sub(r"c\.roundRect\((r \* 0\.34, -r \* 0\.76 \+ i \* r \* 0\.38, r \* 0\.56, r \* 0\.38), r \* 0\.16\); fs\(c, w\[2\]",r"c.roundRect(\1, r * 0.05); fs(c, i % 2 ? w[4] : w[1]",s)
r("r * 0.42, r * 0.2); fs(c, w[2], r * 0.1); };","r * 0.42, r * 0.06); fs(c, w[0], r * 0.1); };")
r("const el2 = (e, w) => (e === 'gelap' ? '#d9a8ff' : e === 'magma' ? w[2] : w[2]);","const el2 = (e, w) => (e === 'gelap' ? '#d9a8ff' : w[2]);")
r("g.fillRect(-60, h * 0.72 - 9 * s, W + 120, 9 * s);","g.fillStyle = w[4]; g.fillRect(-60, h * 0.72 - 9 * s, W + 120, 9 * s);")
open('efek.js','w').write(s)

s=open('engine.js').read()
r("tD; uniform mat4","tD; uniform float tajam,jenuh; uniform mat4")
r("  s=pow(max(kurva(s),0.)","  if(tajam>0.&&coc<4.&&vl<2.5){ vec3 b=(texture2D(tC,v+vec2(px.x,0.)*1.3).rgb+texture2D(tC,v-vec2(px.x,0.)*1.3).rgb+texture2D(tC,v+vec2(0.,px.y)*1.3).rgb+texture2D(tC,v-vec2(0.,px.y)*1.3).rgb)*.25; s=max(s+(texture2D(tC,v).rgb-b)*tajam,0.); }\n  s=pow(max(kurva(s),0.)")
r("s=mix(vec3(l),s,1.12);","s=mix(vec3(l),s,1.12*jenuh);")
r("ao: { value: 0.55 }","ao: { value: 0.55 }, tajam: { value: ep.tajam ?? 0.35 }, jenuh: { value: ep.jenuh ?? 1 }")
open('engine.js','w').write(s)
s=open('sets.js').read()
for a,b in [("'#2a1a5e'","'#070716'"),("'#7a2f8a'); a.addColorStop(0.58, '#f0705a'); a.addColorStop(0.72, '#ffc46a')","'#24123f'); a.addColorStop(0.58, '#6a1c4a'); a.addColorStop(0.74, '#e0482f')"),("'rgba(255,190,150,.42)', 'rgba(120,50,130,.4)'","'rgba(200,60,90,.35)', 'rgba(20,10,40,.6)'"),("color: '#fff0c8', fog: false })); bl","color: '#ff5a48', fog: false })); bl"),("'#b7a2a8', '#a8939c', '#c2adb0', '#9c8893'","'#5c5670', '#524c66', '#686080', '#484260'"),("g.fillStyle = '#9a8792'","g.fillStyle = '#2c2740'"),("'#e8b860'; g.lineWidth = 9; for (const q of [150","'#ff6a3a'; g.lineWidth = 9; for (const q of [150"),("'#5a4654'","'#1c172c'"),("M('#b9a3ac'), b2 = M('#94808c')","M('#6f6884'), b2 = M('#4d4764')"),("M('#7a5566', { roughness: 1 })","M('#2a2036', { roughness: 1 })"),("M('#8a7480')","M('#3c3650')"),("M('#8a6474')","M('#3f3450')"),("M('#7fa05a')","M('#4a5a4a')"),("M('#8fbf5a')","M('#54685a')"),
 ("cahaya: '#ffc890', kuat: 3.6, atasBawah: ['#c9a8f0', '#a85a60', 2.0], tint: '#ffffff', kabut: ['#e08a80', 16, 70]","cahaya: '#ff9a6a', kuat: 3.4, atasBawah: ['#7f86e8', '#8a2f4a', 2.1], tint: '#ffffff', kabut: ['#5a1f42', 15, 60]")]: r(a,b)
open('sets.js','w').write(s)