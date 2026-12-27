// Karakter 2D digambar per frame ke canvas. Satuan: piksel lokal, (0,0) = di antara kedua kaki, y negatif = ke atas.
export const CW = 1200, CH = 1560, FOOT = 1480;       // ukuran canvas karakter
const INK = '#1a141f', LW = 24;
const TAU = Math.PI * 2;

// ---------- DAFTAR KARAKTER: tambah tokoh baru cukup dengan menambah entri di sini (atau lewat episode.tokoh) ----------
export const CAST = {
  jaka:   { nama: 'Jaka', rambut: { gaya: 'ombak', warna: '#2b2430' }, baju: { jenis: 'lurik', warna: '#b5652f', warna2: '#6d3420' }, kaki: '#5b3a28' },
  sari:   { nama: 'Sari', rambut: { gaya: 'hijab', warna: '#e2a52c' }, baju: { jenis: 'tunik', warna: '#a5304a', warna2: '#f2c25a' }, kaki: '#6d2436', bulu: true },
  karto:  { nama: 'Pak Karto', rambut: { gaya: 'blangkon', warna: '#6b3d22' }, muka: { kumis: '#d9d4cf', kerut: true }, alis: '#cfc9c4', baju: { jenis: 'beskap', warna: '#2f3f63', warna2: '#e6b84a', kain: '#7a4a28' }, kaki: '#4a2d1c' },
  tini:   { nama: 'Bu Tini', rambut: { gaya: 'sanggul', warna: '#33262b' }, baju: { jenis: 'kebaya', warna: '#e0658a', warna2: '#fff1d6', kain: '#8a5128' }, kaki: '#b0383f', bulu: true },
  willem: { nama: 'Tuan Willem', rambut: { gaya: 'helm', warna: '#efe3c4', warna2: '#c98f3f' }, muka: { kumis: '#c98f3f', kacamata: '#8a5a22' }, alis: '#b98238', baju: { jenis: 'jas', warna: '#f0e6d0', warna2: '#2f7f7a' }, kaki: '#7b4a26' },
  bimo:   { nama: 'Bimo', skala: 0.72, rambut: { gaya: 'peci', warna: '#23202b' }, baju: { jenis: 'kemeja', warna: '#fbf6ec', warna2: '#d2413a', kain: '#c93a34' }, kaki: '#3a2c30' },
};

// ---------- POSE: l/r = posisi tangan kiri/kanan layar, sikuL/R = arah tekuk ----------
const P = (o) => ({ lx: -235, ly: -395, rx: 235, ry: -395, sl: -1, sr: 1, lean: 0, tilt: 0, hy: 0, fl: 0, fr: 0, ...o });
export const POSE = {
  diam: P({}),
  pinggang: P({ lx: -165, ly: -440, rx: 165, ry: -440, sl: -1.6, sr: 1.6 }),
  tunjuk: P({ rx: 480, ry: -720, sr: -0.3, tilt: 0.05, lean: 0.03 }),
  dagu: P({ rx: 95, ry: -790, lx: 40, ly: -520, sr: 1.2, sl: -1, tilt: 0.07 }),
  angkat: P({ lx: -400, ly: -1050, rx: 400, ry: -1050, sl: 0.7, sr: -0.7, hy: -12 }),
  buka: P({ lx: -400, ly: -760, rx: 400, ry: -760, sl: 0.9, sr: -0.9, tilt: -0.05 }),
  sembah: P({ lx: -34, ly: -610, rx: 34, ry: -610, sl: -1, sr: 1, tilt: 0.04 }),
  lambai: P({ rx: 390, ry: -980, sr: -0.8, tilt: 0.05 }),
  pegang: P({ lx: -200, ly: -520, rx: 200, ry: -520, sl: -1, sr: 1 }),
  sodor: P({ rx: 400, ry: -640, sr: -0.8, tilt: 0.03 }),
  tepuk: P({ lx: -60, ly: -560, rx: 60, ry: -590 }),
};
export const EKSPRESI = ['datar', 'senang', 'tertawa', 'marah', 'kaget', 'sedih', 'bingung', 'licik'];

const mix = (a, b, k) => a + (b - a) * k;
export function mixPose(a, b, k) { const o = {}; for (const i in a) o[i] = mix(a[i], b[i], k); return o; }

function shade(hex, k) {
  const n = parseInt(hex.slice(1), 16), f = (v) => Math.max(0, Math.min(255, Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k)));
  return `rgb(${f(n >> 16)},${f((n >> 8) & 255)},${f(n & 255)})`;
}

function bodyPath(c, w1 = 158, w2 = 196, top = -800, bot = -275) {
  c.beginPath();
  c.moveTo(-w1 + 46, top); c.lineTo(w1 - 46, top);
  c.quadraticCurveTo(w1 + 2, top, w1 + 8, top + 56);
  c.lineTo(w2, bot - 40); c.quadraticCurveTo(w2 + 2, bot, w2 - 38, bot);
  c.lineTo(-w2 + 38, bot); c.quadraticCurveTo(-w2 - 2, bot, -w2, bot - 40);
  c.lineTo(-w1 - 8, top + 56); c.quadraticCurveTo(-w1 - 2, top, -w1 + 46, top);
  c.closePath();
}
const line = (c, pts, w, col) => { c.beginPath(); pts.forEach((p, i) => (i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]))); c.lineWidth = w; c.strokeStyle = col; c.stroke(); };
const fillStroke = (c, f, w = LW, s = INK) => { if (f) { c.fillStyle = f; c.fill(); } if (w) { c.lineWidth = w; c.strokeStyle = s; c.stroke(); } };
const dot = (c, x, y, r, f, w = 0) => { c.beginPath(); c.arc(x, y, r, 0, TAU); fillStroke(c, f, w); };

function batik(c, y0, y1, base) {
  c.fillStyle = base; c.fillRect(-260, y0, 520, y1 - y0);
  for (let y = y0 + 22, r = 0; y < y1 + 40; y += 44, r++) for (let x = -240 + (r % 2) * 32; x < 260; x += 64) {
    c.save(); c.translate(x, y); c.rotate(Math.PI / 4);
    c.strokeStyle = shade(base, 0.55); c.lineWidth = 6; c.strokeRect(-14, -14, 28, 28);
    c.fillStyle = shade(base, -0.5); c.fillRect(-6, -6, 12, 12); c.restore();
  }
  line(c, [[-260, y0], [260, y0]], 12, INK);
}

function outfit(c, b) {
  c.save(); bodyPath(c); c.clip();
  const g = c.createLinearGradient(-200, 0, 200, 0);
  g.addColorStop(0, shade(b.warna, 0.1)); g.addColorStop(0.55, b.warna); g.addColorStop(1, shade(b.warna, -0.22));
  c.fillStyle = g; c.fillRect(-260, -820, 520, 560);
  const T = -800;
  if (b.jenis === 'lurik') {
    for (let x = -210; x < 220; x += 42) { line(c, [[x * 0.82, T], [x, -270]], 13, b.warna2); line(c, [[x * 0.82 + 17, T], [x + 20, -270]], 4, shade(b.warna, 0.5)); }
    line(c, [[0, T], [0, -270]], 10, INK);
    [-690, -590, -490, -390].forEach((y) => dot(c, 20, y, 10, '#f7e3b4', 5));
    c.beginPath(); c.moveTo(-80, T); c.lineTo(0, -715); c.lineTo(80, T); fillStroke(c, '#f6ead6', 10);
    line(c, [[60, -430], [150, -430], [154, -345], [64, -345], [60, -430]], 9, INK);
  } else if (b.jenis === 'tunik') {
    c.beginPath(); c.moveTo(-34, T); c.lineTo(-34, -520); c.lineTo(34, -520); c.lineTo(34, T); fillStroke(c, b.warna2, 9);
    for (let y = -690; y < -530; y += 40) { c.save(); c.translate(0, y); c.rotate(Math.PI / 4); c.fillStyle = shade(b.warna, -0.2); c.fillRect(-10, -10, 20, 20); c.restore(); }
    c.fillStyle = b.warna2; c.fillRect(-260, -335, 520, 22); line(c, [[-260, -335], [260, -335]], 6, INK);
  } else if (b.jenis === 'beskap') {
    batik(c, -430, -260, b.kain);
    line(c, [[-90, T], [30, -640], [44, -430]], 12, INK);
    line(c, [[-78, T + 6], [44, -642], [58, -436]], 7, b.warna2);
    [-640, -565, -490].forEach((y) => { dot(c, 100, y, 13, b.warna2, 6); });
    c.fillStyle = b.warna2; c.fillRect(-260, -456, 520, 30); line(c, [[-260, -456], [260, -456]], 7, INK);
  } else if (b.jenis === 'kebaya') {
    batik(c, -450, -260, b.kain);
    c.beginPath(); c.moveTo(-95, T); c.lineTo(0, -610); c.lineTo(95, T); fillStroke(c, b.warna2, 10);
    line(c, [[0, -610], [0, -450]], 9, INK);
    for (let y = -590; y < -460; y += 44) dot(c, 0, y, 11, '#f5c84f', 5);
    for (const [x, y] of [[-110, -640], [-90, -520], [100, -560], [118, -680], [70, -490], [-140, -560]]) { for (let k = 0; k < 5; k++) dot(c, x + Math.cos(k * TAU / 5) * 12, y + Math.sin(k * TAU / 5) * 12, 8, shade(b.warna, 0.5)); dot(c, x, y, 6, '#f5c84f'); }
  } else if (b.jenis === 'jas') {
    c.beginPath(); c.moveTo(-85, T); c.lineTo(0, -560); c.lineTo(85, T); fillStroke(c, '#ffffff', 10);
    c.beginPath(); c.moveTo(-20, T + 6); c.lineTo(20, T + 6); c.lineTo(28, -625); c.lineTo(0, -580); c.lineTo(-28, -625); c.closePath(); fillStroke(c, b.warna2, 9);
    for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 80, T); c.lineTo(s * 120, -690); c.lineTo(s * 84, -668); c.lineTo(0, -555); c.lineTo(s * 40, T + 60); fillStroke(c, shade(b.warna, 0.25), 9); }
    line(c, [[0, -555], [0, -270]], 10, INK); dot(c, 24, -500, 12, '#a87b3e', 5); dot(c, 24, -410, 12, '#a87b3e', 5);
    for (const s of [-1, 1]) line(c, [[s * 80, -400], [s * 160, -400], [s * 163, -330], [s * 82, -330], [s * 80, -400]], 8, INK);
  } else if (b.jenis === 'kemeja') {
    c.fillStyle = b.kain; c.fillRect(-260, -430, 520, 200); line(c, [[-260, -430], [260, -430]], 12, INK);
    c.fillStyle = '#5a3a28'; c.fillRect(-260, -450, 520, 26); c.beginPath(); c.rect(-24, -456, 48, 38); fillStroke(c, '#e6b84a', 7);
    line(c, [[0, T], [0, -455]], 8, INK);
    for (const s of [-1, 1]) { c.beginPath(); c.moveTo(0, T + 40); c.lineTo(s * 85, T); c.lineTo(s * 78, T + 78); c.closePath(); fillStroke(c, '#fff', 9); }
    c.beginPath(); c.moveTo(-18, T + 40); c.lineTo(18, T + 40); c.lineTo(30, -590); c.lineTo(0, -555); c.lineTo(-30, -590); c.closePath(); fillStroke(c, b.warna2, 8);
  } else if (b.jenis === 'celemek') {
    c.beginPath(); c.moveTo(-95, -690); c.lineTo(95, -690); c.lineTo(120, -560); c.lineTo(230, -520); c.lineTo(230, -260); c.lineTo(-230, -260); c.lineTo(-230, -520); c.lineTo(-120, -560); c.closePath(); fillStroke(c, b.warna2, 10);
    for (const s of [-1, 1]) line(c, [[s * 85, -690], [s * 105, T]], 16, INK);
    line(c, [[-90, -470], [90, -470], [90, -370], [-90, -370], [-90, -470]], 9, INK);
  }
  // cahaya tepi + bayangan bawah kepala
  c.globalAlpha = 0.55; line(c, [[-150, -730], [-184, -300]], 9, '#fff'); c.globalAlpha = 1;
  const sh = c.createLinearGradient(0, T, 0, T + 110); sh.addColorStop(0, 'rgba(30,15,45,.38)'); sh.addColorStop(1, 'rgba(30,15,45,0)');
  c.fillStyle = sh; c.fillRect(-260, T, 520, 110);
  c.restore();
  bodyPath(c); fillStroke(c, null, LW);
}

function limb(c, x0, y0, x1, y1, bend, L = 205) {
  let dx = x1 - x0, dy = y1 - y0, d = Math.hypot(dx, dy) || 1; const m = 2 * L * 0.995;
  if (d > m) { x1 = x0 + dx / d * m; y1 = y0 + dy / d * m; dx = x1 - x0; dy = y1 - y0; d = m; }
  const h = Math.sqrt(Math.max(0, L * L - d * d / 4)) * Math.max(-1, Math.min(1, bend));
  // tekuk tegak lurus terhadap garis bahu-tangan; positif = keluar ke kanan layar saat lengan menggantung
  const ex = (x0 + x1) / 2 + dy / d * h, ey = (y0 + y1) / 2 - dx / d * h;
  c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo(ex * 1.35 - (x0 + x1) * 0.175, ey * 1.35 - (y0 + y1) * 0.175, x1, y1);
  c.lineWidth = 27; c.strokeStyle = INK; c.stroke();
  return [x1, y1, Math.atan2(y1 - ey, x1 - ex)];
}
function hand(c, [x, y, a], s, point) {
  c.save(); c.translate(x, y); c.rotate(a);
  if (point) { c.beginPath(); c.roundRect(12, -17, 74, 30, 15); fillStroke(c, '#fffaf2', 13); }
  c.beginPath(); c.ellipse(14, -s * 30, 17, 25, s * 0.5, 0, TAU); fillStroke(c, '#fffaf2', 13);
  c.beginPath(); c.ellipse(12, 0, 47, 40, 0, 0, TAU); fillStroke(c, '#fffaf2', 14);
  c.beginPath(); c.arc(22, 0, 20, -0.7, 0.9); c.lineWidth = 6; c.stroke();
  c.beginPath(); c.roundRect(-42, -27, 22, 54, 9); fillStroke(c, '#fff', 11);
  c.restore();
}
function shoe(c, x, y, dir, col, rot) {
  c.save(); c.translate(x, y); c.rotate(rot || 0); c.scale(dir, 1);
  c.beginPath(); c.moveTo(-28, -76); c.lineTo(26, -76); c.lineTo(30, -44); c.quadraticCurveTo(78, -40, 76, -8); c.lineTo(76, 0); c.lineTo(-32, 0); c.closePath(); fillStroke(c, col, 15);
  line(c, [[-30, -12], [72, -12]], 7, INK); c.restore();
}

const R = 232, HY = -1006;
function headShape(c) { c.beginPath(); c.ellipse(0, HY, R, R * 0.98, 0, 0, TAU); }
function hairBack(c, h) {
  if (h.gaya === 'hijab') {
    c.beginPath(); c.moveTo(-268, HY - 30); c.bezierCurveTo(-280, HY - 370, 280, HY - 370, 268, HY - 30); c.bezierCurveTo(290, HY + 150, 262, HY + 260, 180, HY + 305); c.quadraticCurveTo(0, HY + 370, -180, HY + 305); c.bezierCurveTo(-262, HY + 260, -290, HY + 150, -268, HY - 30); c.closePath(); fillStroke(c, h.warna);
  } else if (h.gaya === 'sanggul') {
    dot(c, 120, HY - 262, 98, h.warna, LW); c.beginPath(); c.arc(110, HY - 262, 52, 3.4, 5.6); c.lineWidth = 8; c.strokeStyle = shade(h.warna, 0.3); c.stroke();
  }
}
function hairFront(c, h) {
  const w = h.warna, hi = () => { c.strokeStyle = shade(w, 0.28); c.lineWidth = 8; };
  if (h.gaya === 'ombak') {
    c.beginPath(); c.moveTo(-244, HY + 40); c.bezierCurveTo(-292, HY - 180, -150, HY - 330, 30, HY - 300); c.bezierCurveTo(210, HY - 312, 292, HY - 130, 240, HY + 40);
    c.quadraticCurveTo(212, HY - 40, 196, HY - 110); c.quadraticCurveTo(140, HY - 60, 70, HY - 120); c.quadraticCurveTo(10, HY - 60, -60, HY - 128); c.quadraticCurveTo(-120, HY - 60, -188, HY - 104); c.quadraticCurveTo(-212, HY - 40, -244, HY + 40); c.closePath(); fillStroke(c, w);
    hi(); c.beginPath(); c.moveTo(-150, HY - 190); c.quadraticCurveTo(-60, HY - 268, 60, HY - 250); c.moveTo(-60, HY - 185); c.quadraticCurveTo(20, HY - 225, 120, HY - 205); c.stroke();
  } else if (h.gaya === 'hijab') {
    c.beginPath(); c.ellipse(0, HY + 6, 262, 268, 0, 0, TAU); c.ellipse(0, HY + 22, 186, 192, 0, 0, TAU, true); c.fillStyle = w; c.fill('evenodd');
    c.beginPath(); c.ellipse(0, HY + 22, 186, 192, 0, 0, TAU); fillStroke(c, null, 18);
    c.strokeStyle = shade(w, -0.28); c.lineWidth = 9; c.beginPath(); c.moveTo(-226, HY + 120); c.quadraticCurveTo(-90, HY + 262, 130, HY + 262); c.moveTo(-236, HY - 30); c.quadraticCurveTo(-190, HY - 226, 0, HY - 232); c.stroke();
    dot(c, 168, HY + 214, 17, '#fff0c9', 8);
  } else if (h.gaya === 'blangkon') {
    c.beginPath(); c.moveTo(-246, HY - 66); c.bezierCurveTo(-268, HY - 330, 268, HY - 330, 246, HY - 66); c.quadraticCurveTo(120, HY - 160, 0, HY - 104); c.quadraticCurveTo(-120, HY - 160, -246, HY - 66); c.closePath(); c.save(); c.fillStyle = w; c.fill(); c.clip();
    for (let y = -300, r = 0; y < -60; y += 44, r++) for (let x = -250 + (r % 2) * 34; x < 260; x += 68) { dot(c, x, HY + y, 13, shade(w, 0.5)); dot(c, x, HY + y, 6, shade(w, -0.5)); }
    c.restore(); c.beginPath(); c.moveTo(-246, HY - 66); c.bezierCurveTo(-268, HY - 330, 268, HY - 330, 246, HY - 66); c.quadraticCurveTo(120, HY - 160, 0, HY - 104); c.quadraticCurveTo(-120, HY - 160, -246, HY - 66); c.closePath(); fillStroke(c, null);
    c.beginPath(); c.moveTo(0, HY - 104); c.quadraticCurveTo(-30, HY - 190, -150, HY - 236); c.moveTo(0, HY - 104); c.quadraticCurveTo(30, HY - 190, 150, HY - 236); c.lineWidth = 11; c.stroke();
    for (const s of [-1, 1]) { c.beginPath(); c.roundRect(s * 226 - 17, HY - 74, 34, 74, 14); fillStroke(c, '#d9d4cf', 11); }
  } else if (h.gaya === 'sanggul') {
    c.beginPath(); c.moveTo(-240, HY + 50); c.bezierCurveTo(-292, HY - 190, -130, HY - 300, 0, HY - 292); c.bezierCurveTo(150, HY - 300, 290, HY - 180, 240, HY + 50); c.bezierCurveTo(214, HY - 80, 130, HY - 140, -20, HY - 168); c.bezierCurveTo(-130, HY - 140, -200, HY - 60, -240, HY + 50); c.closePath(); fillStroke(c, w);
    hi(); c.beginPath(); c.moveTo(-160, HY - 170); c.quadraticCurveTo(-90, HY - 236, 0, HY - 238); c.moveTo(70, HY - 226); c.quadraticCurveTo(150, HY - 200, 190, HY - 130); c.stroke();
    for (let k = 0; k < 5; k++) dot(c, 212 + Math.cos(k * TAU / 5) * 27, HY - 176 + Math.sin(k * TAU / 5) * 27, 23, '#fff6e4', 9); dot(c, 212, HY - 176, 17, '#f5b52e', 7);
  } else if (h.gaya === 'helm') {
    c.beginPath(); c.moveTo(-236, HY - 20); c.quadraticCurveTo(-250, HY + 60, -206, HY + 84); c.quadraticCurveTo(-196, HY - 20, -180, HY - 90); c.closePath(); fillStroke(c, h.warna2, 15);
    c.beginPath(); c.moveTo(236, HY - 20); c.quadraticCurveTo(250, HY + 60, 206, HY + 84); c.quadraticCurveTo(196, HY - 20, 180, HY - 90); c.closePath(); fillStroke(c, h.warna2, 15);
    c.beginPath(); c.moveTo(-222, HY - 96); c.bezierCurveTo(-226, HY - 380, 226, HY - 380, 222, HY - 96); c.closePath(); fillStroke(c, w);
    c.beginPath(); c.moveTo(-222, HY - 136); c.quadraticCurveTo(0, HY - 196, 222, HY - 136); c.lineTo(224, HY - 96); c.quadraticCurveTo(0, HY - 150, -224, HY - 96); c.closePath(); fillStroke(c, '#a8713a', 12);
    c.beginPath(); c.ellipse(0, HY - 96, 316, 50, 0, 0, TAU); fillStroke(c, shade(w, 0.25)); dot(c, 0, HY - 314, 20, w, 13);
    c.strokeStyle = shade(w, -0.2); c.lineWidth = 8; c.beginPath(); c.moveTo(-70, HY - 180); c.quadraticCurveTo(-80, HY - 260, -26, HY - 300); c.moveTo(70, HY - 180); c.quadraticCurveTo(80, HY - 260, 26, HY - 300); c.stroke();
  } else if (h.gaya === 'peci') {
    for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 238, HY - 90); c.quadraticCurveTo(s * 246, HY - 10, s * 214, HY + 24); c.lineTo(s * 190, HY - 90); c.closePath(); fillStroke(c, '#2b2430', 12); }
    c.beginPath(); c.moveTo(-240, HY - 78); c.lineTo(-216, HY - 268); c.quadraticCurveTo(0, HY - 340, 216, HY - 268); c.lineTo(240, HY - 78); c.quadraticCurveTo(0, HY - 140, -240, HY - 78); c.closePath(); fillStroke(c, w);
    c.beginPath(); c.moveTo(-206, HY - 252); c.quadraticCurveTo(0, HY - 208, 206, HY - 252); c.lineWidth = 8; c.strokeStyle = shade(w, 0.35); c.stroke();
  } else if (h.gaya === 'caping') {
    c.beginPath(); c.moveTo(-350, HY - 70); c.quadraticCurveTo(-60, HY - 260, 0, HY - 400); c.quadraticCurveTo(60, HY - 260, 350, HY - 70); c.quadraticCurveTo(0, HY - 10, -350, HY - 70); c.closePath(); fillStroke(c, w);
    c.strokeStyle = shade(w, -0.3); c.lineWidth = 8; for (const x of [-190, -70, 70, 190]) { c.beginPath(); c.moveTo(x * 0.12, HY - 330); c.lineTo(x, HY - 60); c.stroke(); }
  } else if (h.gaya === 'pendek') {
    c.beginPath(); c.moveTo(-240, HY + 10); c.bezierCurveTo(-270, HY - 340, 270, HY - 340, 240, HY + 10); c.quadraticCurveTo(200, HY - 120, 80, HY - 130); c.quadraticCurveTo(-80, HY - 90, -190, HY - 130); c.quadraticCurveTo(-216, HY - 60, -240, HY + 10); c.closePath(); fillStroke(c, w);
  }
}

function face(c, cfg, eks, st) {
  const tx = (st.turn || 0) * 46, ey = HY + 22, sp = 82, blink = st.blink || 0;
  const alis = cfg.alis || '#2a2027', s0 = cfg.rambut.gaya === 'hijab' ? 0.86 : 1;
  c.save(); c.translate(tx, 0); c.translate(0, HY); c.scale(s0, s0); c.translate(0, -HY);
  // pipi
  c.globalAlpha = 0.32; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 128, ey + 58, 34, 20, 0, 0, TAU); c.fillStyle = '#ff8d78'; c.fill(); } c.globalAlpha = 1;
  const brow = (s, y, tilt, bend = 14) => { c.save(); c.translate(s * sp, ey + y); c.rotate(-s * tilt); c.beginPath(); c.moveTo(-42, 5); c.quadraticCurveTo(0, -bend, 42, 5); c.lineWidth = 17; c.strokeStyle = alis; c.stroke(); c.restore(); };
  const lidEye = (s, tilt, open = 24, look = 0) => { c.save(); c.translate(s * sp, ey); c.rotate(-s * tilt); if (blink < 0.5) { c.save(); c.beginPath(); c.rect(-60, 0, 120, 70); c.clip(); dot(c, look, 0, open, INK); dot(c, look + 8, 9, 5, '#fff'); c.restore(); } line(c, [[-46, blink ? 8 : 0], [46, blink ? 8 : 0]], 13, INK); if (cfg.bulu) line(c, [[s * 44, 0], [s * 64, -15]], 10, INK); c.restore(); };
  const arcEye = (s) => { c.beginPath(); c.arc(s * sp, ey + 18, 38, Math.PI * 1.08, Math.PI * 1.92); c.lineWidth = 14; c.strokeStyle = INK; c.stroke(); if (cfg.bulu) line(c, [[s * (sp + 36), ey + 6], [s * (sp + 58), ey - 6]], 10, INK); };
  const bigEye = (s, r, p) => { if (blink > 0.5) return lidEye(s, 0); dot(c, s * sp, ey, r, '#fff', 12); dot(c, s * sp, ey + 2, p, INK); };
  const my = HY + 122, T = st.talk || 0;
  const curve = (a, w = 58) => { c.beginPath(); c.moveTo(-w, my - a * 0.4); c.quadraticCurveTo(0, my + a, w, my - a * 0.4); c.lineWidth = 13; c.strokeStyle = INK; c.stroke(); };
  const open = (w, h, flat = true) => { c.save(); c.beginPath(); if (flat) { c.moveTo(-w, my - 22); c.quadraticCurveTo(0, my - 10, w, my - 22); c.bezierCurveTo(w, my + h, -w, my + h, -w, my - 22); } else c.ellipse(0, my, w, h, 0, 0, TAU); c.closePath(); c.fillStyle = '#5b1524'; c.fill(); c.clip(); c.beginPath(); c.ellipse(0, my + h * 0.72, w * 0.7, h * 0.42, 0, 0, TAU); c.fillStyle = '#f0727c'; c.fill(); if (flat) { c.fillStyle = '#fff'; c.fillRect(-w, my - 26, w * 2, 20); } c.restore(); c.beginPath(); if (flat) { c.moveTo(-w, my - 22); c.quadraticCurveTo(0, my - 10, w, my - 22); c.bezierCurveTo(w, my + h, -w, my + h, -w, my - 22); } else c.ellipse(0, my, w, h, 0, 0, TAU); c.closePath(); fillStroke(c, null, 12); };
  const lk = (st.look || 0) * 18;
  let mouth = () => curve(4, 46);
  if (eks === 'datar') { for (const s of [-1, 1]) { lidEye(s, 0.02, 24, lk); brow(s, -52, 0, 8); } }
  else if (eks === 'senang') { for (const s of [-1, 1]) { lidEye(s, 0.06, 27, lk); brow(s, -66, 0.05, 22); } mouth = () => curve(38); }
  else if (eks === 'tertawa') { for (const s of [-1, 1]) { arcEye(s); brow(s, -74, 0.05, 24); } mouth = () => open(78, 92 + 14 * Math.sin((st.t || 0) * 22)); }
  else if (eks === 'marah') { for (const s of [-1, 1]) { lidEye(s, 0.26, 26, lk); brow(s, -40, 0.36, 2); } mouth = () => { c.beginPath(); c.roundRect(-62, my - 20, 124, 44, 16); fillStroke(c, '#fff', 12); line(c, [[-58, my + 2], [58, my + 2]], 6, INK); for (const x of [-30, 0, 30]) line(c, [[x, my - 18], [x, my + 22]], 6, INK); }; }
  else if (eks === 'kaget') { for (const s of [-1, 1]) { bigEye(s, 50, 13); brow(s, -92, 0, 26); } mouth = () => open(32, 44, false); }
  else if (eks === 'sedih') { for (const s of [-1, 1]) { lidEye(s, -0.22, 24, lk); brow(s, -54, -0.34, 10); } mouth = () => curve(-32, 48); c.beginPath(); c.moveTo(sp + 16, ey + 34); c.quadraticCurveTo(sp + 46, ey + 80, sp + 16, ey + 84); c.quadraticCurveTo(sp - 12, ey + 80, sp + 16, ey + 34); fillStroke(c, '#8fd3f5', 8); }
  else if (eks === 'bingung') { bigEye(-1, 44, 15); lidEye(1, 0.05, 24, lk); brow(-1, -84, -0.1, 24); brow(1, -44, 0.16, 4); mouth = () => { c.beginPath(); c.moveTo(-56, my); c.bezierCurveTo(-30, my - 34, -14, my + 32, 8, my); c.bezierCurveTo(24, my - 26, 40, my + 14, 58, my - 6); c.lineWidth = 13; c.strokeStyle = INK; c.stroke(); }; }
  else if (eks === 'licik') { for (const s of [-1, 1]) { lidEye(s, 0.12, 24, 16); } brow(-1, -44, 0.18, 4); brow(1, -76, -0.02, 26); mouth = () => { c.beginPath(); c.moveTo(-44, my + 8); c.quadraticCurveTo(30, my + 30, 72, my - 26); c.lineWidth = 13; c.strokeStyle = INK; c.stroke(); line(c, [[62, my - 36], [84, my - 22]], 10, INK); }; }
  const m = cfg.muka || {};
  if (T > 0.15 && !['tertawa', 'kaget'].includes(eks)) open(44 + 10 * T, 26 + 62 * T); else mouth();
  if (m.kerut) { c.globalAlpha = 0.45; for (const s of [-1, 1]) { line(c, [[s * 148, ey - 8], [s * 176, ey - 22]], 7, INK); line(c, [[s * 150, ey + 8], [s * 178, ey + 10]], 7, INK); line(c, [[s * 46, ey + 40], [s * 108, ey + 44]], 6, INK); } c.globalAlpha = 1; }
  if (m.kumis) { c.beginPath(); c.moveTo(0, my - 58); c.bezierCurveTo(50, my - 88, 100, my - 50, 122, my - 26); c.quadraticCurveTo(70, my - 14, 0, my - 30); c.quadraticCurveTo(-70, my - 14, -122, my - 26); c.bezierCurveTo(-100, my - 50, -50, my - 88, 0, my - 58); c.closePath(); fillStroke(c, m.kumis, 12); }
  if (m.jenggot) { c.beginPath(); c.moveTo(-90, my + 30); c.quadraticCurveTo(0, my + 60, 90, my + 30); c.quadraticCurveTo(60, my + 170, 0, my + 180); c.quadraticCurveTo(-60, my + 170, -90, my + 30); fillStroke(c, m.jenggot, 12); }
  if (m.kacamata) { for (const s of [-1, 1]) { c.beginPath(); c.arc(s * sp, ey, 62, 0, TAU); c.fillStyle = 'rgba(210,235,255,.18)'; c.fill(); c.lineWidth = 11; c.strokeStyle = m.kacamata; c.stroke(); line(c, [[s * (sp + 62), ey - 6], [s * 200, ey - 24]], 10, m.kacamata); } c.beginPath(); c.arc(0, ey - 4, 22, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); }
  c.restore();
}

// ---------- BENDA DI TANGAN ----------
function prop(c, p, L, Rr, st) {
  const mx = (L[0] + Rr[0]) / 2, y = (L[1] + Rr[1]) / 2;
  if (p.jenis === 'papan' || p.jenis === 'surat') {
    const w = p.w || 520, h = p.h || 330; c.save(); c.translate(mx, y - h * 0.16); c.rotate(-0.02);
    c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, p.jenis === 'papan' ? 26 : 6); fillStroke(c, p.jenis === 'papan' ? '#d9a45a' : '#fbf0d4', 20);
    if (p.jenis === 'papan') { c.globalAlpha = 0.3; for (let i = -2; i <= 2; i++) line(c, [[-w / 2 + 20, i * h / 6], [w / 2 - 20, i * h / 6 + 8]], 5, '#7a4a1e'); c.globalAlpha = 1; }
    const full = (p.teks || []).join('\n'), n = Math.floor(full.length * (p.tulis ?? 1)); let k = 0;
    c.fillStyle = INK; c.textAlign = 'left'; c.textBaseline = 'middle';
    let fs = p.ukuran || 108; c.font = `${fs}px PatrickHand`;
    const wide = Math.max(1, ...(p.teks || []).map((t) => c.measureText(t).width)); fs = Math.min(fs, fs * (w - 70) / wide); c.font = `${fs}px PatrickHand`;
    (p.teks || []).forEach((t, i) => { const ww = c.measureText(t).width, yy = (i - (p.teks.length - 1) / 2) * fs * 0.98 + 4; c.fillText(t.slice(0, Math.max(0, n - k)), -ww / 2, yy); if ((p.coret || []).includes(i) && (p.tulis ?? 1) >= 1) line(c, [[-ww / 2 - 14, yy + 8], [ww / 2 + 14, yy - 8]], 13, '#c8312b'); k += t.length + 1; });
    c.restore();
  } else if (p.jenis === 'gulungan') {
    c.save(); c.translate(Rr[0] + 14, Rr[1]); c.rotate(-0.5); c.beginPath(); c.roundRect(-130, -32, 260, 64, 12); fillStroke(c, '#f3dfae', 15); c.beginPath(); c.ellipse(130, 0, 15, 32, 0, 0, TAU); fillStroke(c, '#d8b97a', 12); c.fillStyle = '#b8322e'; c.fillRect(-16, -32, 30, 64); c.restore();
  } else if (p.jenis === 'cangkir') {
    c.save(); c.translate(Rr[0] + 12, Rr[1] - 44); c.beginPath(); c.arc(54, 0, 25, 0, TAU); fillStroke(c, null, 13); c.beginPath(); c.moveTo(-52, -46); c.lineTo(52, -46); c.quadraticCurveTo(48, 48, 0, 48); c.quadraticCurveTo(-48, 48, -52, -46); c.closePath(); fillStroke(c, '#eef6f8', 14); c.restore();
  } else if (p.jenis === 'hp') {
    c.save(); c.translate(Rr[0] + 10, Rr[1] - 62); c.rotate(0.1); c.beginPath(); c.roundRect(-46, -86, 92, 160, 16); fillStroke(c, '#2c2a38', 13); dot(c, -20, -58, 11, '#6fb7d8', 5); c.restore();
  } else if (p.jenis === 'pensil') {
    c.save(); c.translate(Rr[0] + 10, Rr[1] - 10); c.rotate(-0.8); c.beginPath(); c.rect(-30, -14, 130, 28); fillStroke(c, '#e4572e', 11); c.beginPath(); c.moveTo(100, -14); c.lineTo(140, 0); c.lineTo(100, 14); c.closePath(); fillStroke(c, '#f6ddb0', 11); c.restore();
  }
}

/** Gambar karakter. st: {pose(objek), eks, benda, t, jalan(0..1), fase, talk, blink, turn, look, squash, tunjuk} */
export function drawCharacter(c, cfg, st) {
  const p = st.pose || POSE.diam, k = cfg.skala || 1, w = st.jalan || 0, f = st.fase || 0;
  c.clearRect(0, 0, CW, CH); c.save(); c.lineCap = c.lineJoin = 'round';
  c.translate(CW / 2, FOOT); c.scale(k, k);
  const br = Math.sin((st.t || 0) * 2.4 + (st.seed || 0)) * 0.006, bob = -Math.abs(Math.sin(f)) * 26 * w, sq = (st.squash || 0) + br;
  const fL = Math.sin(f) * 95 * w, fR = -fL, uL = Math.max(0, Math.cos(f)) * 60 * w, uR = Math.max(0, -Math.cos(f)) * 60 * w;
  // kaki
  const bx = 80 - 52 * w;
  for (const [x, dx, up, d] of [[-bx, fL, uL, w > 0.3 ? 1 : -1], [bx, fR, uR, 1]]) { c.beginPath(); c.moveTo(x, -300 + bob); c.quadraticCurveTo(x + dx * 0.2 + 12 * w, -170 - up * 0.5, x + dx, -66 - up); c.lineWidth = 29; c.strokeStyle = INK; c.stroke(); shoe(c, x + dx, -up, d, cfg.kaki, w * up * 0.006); }
  c.translate(0, -290 + bob); c.rotate(p.lean + Math.sin(f) * 0.03 * w); c.scale(1 - sq * 0.8, 1 + sq); c.translate(0, 290);
  const hd = cfg.rambut, tilt = p.tilt + Math.sin((st.t || 0) * 1.7 + (st.seed || 0) * 2) * 0.012 + (st.tilt || 0), hy = p.hy + br * 500;
  const H = (fn) => { c.save(); c.translate(0, -790 + hy); c.rotate(tilt); c.translate(0, 790); fn(); c.restore(); };
  if (hd.gaya !== 'hijab') H(() => hairBack(c, hd));
  outfit(c, cfg.baju);
  if (hd.gaya === 'hijab') H(() => hairBack(c, hd));
  H(() => {
    headShape(c); const g = c.createRadialGradient(-60, HY - 80, 40, 0, HY, 250); g.addColorStop(0, '#ffffff'); g.addColorStop(0.72, '#fffaf1'); g.addColorStop(1, '#e6d9ea'); fillStroke(c, g);
    face(c, cfg, st.eks || 'datar', st); c.lineCap = c.lineJoin = 'round'; hairFront(c, hd);
  });
  const sw = Math.sin(f) * 70 * w;
  const wave = st.lambai ? Math.sin((st.t || 0) * 13) * 55 : 0;
  const a = limb(c, -160, -705, p.lx + sw, p.ly, p.sl), b = limb(c, 160, -705, p.rx + sw + wave, p.ry, p.sr);
  if (st.benda && ['papan', 'surat'].includes(st.benda.jenis)) prop(c, st.benda, a, b, st);
  c.lineCap = c.lineJoin = 'round';
  if (st.benda && !['papan', 'surat'].includes(st.benda.jenis)) prop(c, st.benda, a, b, st);
  hand(c, a, -1, false); hand(c, b, 1, st.tunjuk);
  c.restore();
}
