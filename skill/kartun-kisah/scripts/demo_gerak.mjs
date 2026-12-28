// Video peragaan gerakan latihan: tiap gerakan diperagakan tokoh yang bergantian, 24 bingkai per detik.
//   node scripts/demo_gerak.mjs --out folder [--bagian 0/4]  lalu gabungkan folder/*.jpg dengan ffmpeg
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const require = createRequire(import.meta.url); let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const AKAR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), ENG = path.join(AKAR, 'engine');
const opt = (n, d) => { const i = process.argv.indexOf('--' + n); return i < 0 ? d : process.argv[i + 1]; };
const TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ENG, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ENG) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r); });
await new Promise((r) => srv.listen(0, '127.0.0.1', r));
const keluarga = JSON.parse(fs.readFileSync(path.join(AKAR, 'contoh/serial_eps2_drone.json'))).tokoh;
const buka = async () => { const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const p = await b.newPage(); p.setDefaultTimeout(0);
p.on('pageerror', (e) => console.error('ERR', e.message));
await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`); await p.waitForFunction('window.siap'); await p.evaluate(async () => { await window.pilih({ gaya: 'sinema' }); }); return { b, p }; };
let { b, p } = await buka(), dibuat = 0; // halaman dimulai ulang berkala supaya memori tidak habis
const out = opt('out', 'demo'), [ke, dari] = opt('bagian', '0/1').split('/').map(Number), FPS = 24;
const daftar = await p.evaluate(async () => Object.keys((await import('./gerak50.js')).GERAK50)), ids = [...await p.evaluate(async () => Object.keys((await import('./petarung.js')).TOKOH)), 'kai', 'ayah', 'ibu', 'kakak'];
const urut = ['kai', 'ayah', 'ibu', 'kakak', ...ids.filter((i) => !keluarga[i] || !['kai', 'ayah', 'ibu', 'kakak'].includes(i))];
fs.mkdirSync(out, { recursive: true });
for (let g = ke; g < daftar.length; g += dari) {
  const n = daftar[g], id = urut[g % urut.length];
  const jumlah = await p.evaluate(async ([id, n, kel]) => {
    const { luwes, TOKOH } = await import('./petarung.js'), { Tubuh3D } = await import('./tubuh3d.js'), J = (await import('./gerak50.js')).GERAK50[n], lama = J.at(-1)[0];
    globalThis.PW_MAKS = 2400; Tubuh3D.lepasSemua(); const d = kel ? { ...kel, id } : TOKOH[id], o = new Tubuh3D(id, d), at = (t) => ({ ...luwes(J, t), hadap: 30, nyala: 0 }); o.siapkan(at, 0, lama, () => [-60, 0]);
    window.DEMO = (t) => { const W = 1080, H = 1920, z = 7, c = document.createElement('canvas'), gl = document.createElement('canvas'), h = document.createElement('canvas'); for (const k of [c, gl, h]) { k.width = W; k.height = H; } const a = c.getContext('2d'), b = gl.getContext('2d'), x = h.getContext('2d'); b.fillStyle = '#000'; b.fillRect(0, 0, W, H); for (const k of [a, b]) { k.translate(W * .5, H * .86); k.scale(z, -z); }
      o.gambar({ c: a, g: b, px: z, garis: 2.4 / z, cahaya: { x: 160, y: 130, w: '#ffe2bd', k: .3 }, bulan: { x: -200, y: 380, w: '#9fb6ea', k: .5, lb: .8 } }, at(t), t);
      x.fillStyle = '#4a4d5e'; x.fillRect(0, 0, W, H); x.drawImage(c, 0, 0); x.globalCompositeOperation = 'lighter'; x.drawImage(gl, 0, 0); x.globalCompositeOperation = 'source-over';
      x.fillStyle = '#ffe9a8'; x.font = 'bold 60px sans-serif'; x.textAlign = 'center'; x.fillText(n.replaceAll('_', ' '), W / 2, 110); x.fillStyle = '#d7d9e4'; x.font = '42px sans-serif'; x.fillText(d.nama || id, W / 2, 175);
      return h.toDataURL('image/jpeg', .95).split(',')[1]; };
    return Math.round(lama * 24);
  }, [id, n, keluarga[id] || null]);
  for (let i = 0; i < jumlah; i++) fs.writeFileSync(path.join(out, `${String(g).padStart(2, '0')}_${String(i).padStart(3, '0')}.jpg`), Buffer.from(await p.evaluate((t) => window.DEMO(t), i / FPS), 'base64'));
  await b.close(); ({ b, p } = await buka());
}
await b.close(); srv.close();
