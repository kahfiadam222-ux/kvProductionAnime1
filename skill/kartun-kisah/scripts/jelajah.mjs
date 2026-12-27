// Gambar latar dari penjelajah dunia 3D.
// node scripts/jelajah.mjs folder wilayah:waktu:sudut ... [--ukuran 1920x1080] [--lensa 55]
// sudut: nomor tempat 0-7 | d0-d2 interior | x_y_z_tx_ty_tz (meter). lensa = sudut pandang tegak dalam derajat.
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import { execSync } from 'child_process';
let chromium; for (const d of [import.meta.url, '/opt/', () => execSync('npm root -g').toString().trim() + '/']) { try { ({ chromium } = createRequire(typeof d === 'function' ? d() : d)('playwright')); break; } catch {} }
if (!chromium) throw new Error('Playwright belum terpasang: jalankan scripts/siapkan.sh');
const AK = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'engine'), A = process.argv.slice(2), ops = (n, b) => { const i = A.indexOf('--' + n); return i < 0 ? b : A.splice(i, 2)[1]; };
const [w, h] = ops('ukuran', '1920x1080').split('x').map(Number), fov = +ops('lensa', 0), [dir, ...L] = A; if (!dir || !L.length) { console.log('node scripts/jelajah.mjs folder wilayah:waktu:sudut ... [--ukuran 1920x1080] [--lensa 55]'); process.exit(1); }
const MM = { js: 'text/javascript', html: 'text/html' }, sv = http.createServer((q, r) => { const f = path.join(AK, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MM[f.split('.').pop()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise((o) => sv.once('listening', o));
fs.mkdirSync(dir, { recursive: true }); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await b.newPage({ viewport: { width: w, height: h } }); pg.setDefaultTimeout(300000); let galat = 0; pg.on('pageerror', (e) => { galat = 1; console.error('GALAT', e.message); });
await pg.goto(`http://127.0.0.1:${sv.address().port}/jelajah.html?uji`); await pg.waitForFunction('document.body.classList.contains("siap")'); await pg.addStyleTag({ content: 'body > *:not(canvas){visibility:hidden!important} canvas{visibility:visible!important}' });
let kini = ''; for (const s of L) { const [id, jam = 'siang', v = '1'] = s.split(':'); if (id !== kini) { await pg.evaluate((i) => uji.buka(i), id); kini = id; }
  await pg.evaluate(([j, v, f]) => { uji.jam(j); if (/^d\d$/.test(v)) uji.masuk(+v[1]); else if (v.includes('_')) { const a = v.split('_').map(Number); uji.kirim(a.slice(0, 3), a.slice(3, 6), f); } else { uji.pergi(+v); if (f) { uji.lensa(f); } } }, [jam, v, fov]);
  await pg.evaluate(() => uji.gambar(3)); const f = path.join(dir, `${id}_${jam}_${v}.png`); await pg.screenshot({ path: f }); console.log(f); if (/^d\d$/.test(v)) await pg.evaluate(() => uji.keluar()); }
await b.close(); sv.close(); process.exit(galat);
