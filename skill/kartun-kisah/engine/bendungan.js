// Bendungan besar yang sedang dibangun. Koordinat meter, y ke atas, alas di y = 0.
const acak = (a) => () => (a = (a * 16807) % 2147483647) / 2147483647;
export function bendungan(c, b, t) {
  const r = acak(97), L = b.lebar ?? 7.4, T = b.tinggi ?? 2.3, x0 = -L / 2, kotak = (x, y, w, h, isi, garis = '#2b2420') => { c.fillStyle = isi; c.fillRect(x, y, w, h); if (garis) { c.strokeStyle = garis; c.lineWidth = .018; c.strokeRect(x, y, w, h); } };
  const balok = (x1, y1, x2, y2, lb = .07, w = '#6d4a2e') => { c.lineCap = 'round'; c.strokeStyle = '#33231a'; c.lineWidth = lb + .03; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); c.strokeStyle = w; c.lineWidth = lb; c.stroke(); };
  // air yang tertahan di belakang dinding
  const air = c.createLinearGradient(0, T + .75, 0, T - .2); air.addColorStop(0, '#8fd3da'); air.addColorStop(1, '#1f6f8c');
  c.fillStyle = air; c.beginPath(); c.moveTo(x0 - .5, T - .3); c.lineTo(x0 - .5, T + .5); for (let x = x0 - .5; x <= -x0 + .5; x += .2) c.lineTo(x, T + .5 + .05 * Math.sin(x * 4 + t * 3)); c.lineTo(-x0 + .5, T - .3); c.fill();
  c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = .025; for (let i = 0; i < 14; i++) { const x = x0 + ((r() * L + t * .12) % L), y = T + .08 + r() * .34; c.beginPath(); c.moveTo(x, y); c.lineTo(x + .18 + r() * .2, y); c.stroke(); }
  // badan bendungan: susunan batu, dasar lebih lebar
  const n = 7, hb = T / n, warna = ['#8f8577', '#a0968a', '#7f766b', '#ada293'];
  for (let k = 0; k < n; k++) { const lebar = L + (n - k) * .09; let x = -lebar / 2; while (x < lebar / 2 - .02) { const w = Math.min(.34 + r() * .3, lebar / 2 - x), isi = warna[r() * 4 | 0]; kotak(x, k * hb, w, hb, isi); c.fillStyle = 'rgba(255,240,215,.22)'; c.fillRect(x + .02, k * hb + hb - .06, w - .04, .04); x += w; } }
  // lapis teratas masih dipasang satu per satu
  let x = x0, i = 0; const pasang = Math.floor(10 + t * 3); while (x < -x0 - .1 && i < pasang) { const w = .36 + r() * .2; kotak(x, T, w, hb * .9, warna[r() * 4 | 0]); x += w + .01; i++; }
  c.fillStyle = 'rgba(20,14,10,.30)'; c.fillRect(x0 - .4, 0, L + .8, .16);
  // perancah kayu
  for (const [a, w] of [[x0 + .5, 1.1], [-.55, 1.1], [-x0 - 1.6, 1.1]]) { for (const q of [a, a + w]) balok(q, 0, q, T + .5); for (const y of [.75, 1.5]) balok(a - .1, y, a + w + .1, y, .08, '#8a6038'); balok(a, 0, a + w, .75, .04); balok(a + w, .75, a, 1.5, .04); }
  // derek menurunkan batu besar
  const bx = x0 + 1.05, atas = T + 1.75, ux = .25 + .07 * Math.sin(t * 1.7), turun = Math.min(1, t / 2.4), by = atas - .55 - turun * .75;
  balok(bx - .6, 0, bx - .6, atas, .12); balok(bx - .6, atas, bx + 1.0, atas + .1, .1); balok(bx - .6, atas - .7, bx + .2, atas + .03, .07);
  c.strokeStyle = '#d8c59a'; c.lineWidth = .025; c.beginPath(); c.moveTo(bx + .9, atas + .08); c.lineTo(bx + .9 + ux - .25, by + .36); c.stroke(); kotak(bx + .55 + ux - .25, by, .7, .36, '#b3a794');
}

/** Panji pasukan: kain berkibar dengan lambang unsur yang menyala. L = [{x, z, unsur, tinggi}] meter. */
const UNSUR_P = { api: ['#a8301c', '#ffb04a'], petir: ['#3a2c7a', '#ffe66a'], es: ['#1e5a82', '#c8f4ff'], angin: ['#2c6a50', '#d0ffe0'], gelap: ['#1c1230', '#c48aff'], air: ['#12507a', '#7ae0ff'] };
export function panji(c, p, t) {
  const [kain, lambang] = UNSUR_P[p.unsur] || UNSUR_P.api, T = p.tinggi ?? 3.1, x = p.x, kib = (u) => .07 * Math.sin(t * 5 + u * 4 + x * 3) * u;
  c.save(); c.lineJoin = c.lineCap = 'round';
  c.fillStyle = '#2a1a12'; c.fillRect(x - .03, 0, .06, T + .15); c.fillRect(x - .03, T - .03, .78, .06);
  c.beginPath(); c.moveTo(x + .06, T - .04); c.lineTo(x + .72, T - .04);
  c.lineTo(x + .72 + kib(1), T - 1.15); c.lineTo(x + .39 + kib(.8), T - .92); c.lineTo(x + .06 + kib(.6), T - 1.15); c.closePath();
  c.fillStyle = kain; c.fill(); c.lineWidth = .035; c.strokeStyle = lambang; c.stroke();
  c.translate(x + .39 + kib(.5), T - .5); c.fillStyle = c.strokeStyle = lambang; c.lineWidth = .055; c.shadowColor = lambang; c.shadowBlur = 14;
  const G = (P, isi) => { c.beginPath(); P.forEach((q, i) => (i ? c.lineTo(...q) : c.moveTo(...q))); isi ? (c.closePath(), c.fill()) : c.stroke(); };
  if (p.unsur === 'petir') G([[.04, .26], [-.13, -.02], [0, -.01], [-.05, -.26], [.14, .05], [.01, .04]], 1);
  else if (p.unsur === 'es') for (let i = 0; i < 3; i++) { const a = i * Math.PI / 3; G([[-Math.cos(a) * .22, -Math.sin(a) * .22], [Math.cos(a) * .22, Math.sin(a) * .22]]); }
  else if (p.unsur === 'angin') { c.beginPath(); for (let i = 0; i < 34; i++) { const a = i * .33, r = .015 + i * .0068; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.stroke(); }
  else if (p.unsur === 'gelap') { c.beginPath(); c.arc(0, 0, .2, .7, Math.PI * 2 - .7); c.quadraticCurveTo(-.09, 0, .153, .129); c.fill(); }
  else G([[0, .27], [.09, .06], [.17, .12], [.16, -.1], [0, -.24], [-.16, -.1], [-.13, .1], [-.06, .03]], 1);
  c.restore();
}
