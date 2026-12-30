// Gambar tiap gerakan latihan sebagai deretan bingkai untuk diperiksa dengan mata.
//   node scripts/lembar_gerak.mjs --out folder [--id kai] [--gerak jab,lambai] [--bingkai 5] [--hadap 30]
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
const out = opt('out', 'lembar'), ids = opt('id', 'kai').split(','), K = +opt('bingkai', 5), hadap = +opt('hadap', 30);
const daftar = opt('gerak') ? opt('gerak').split(',') : await p.evaluate(async () => Object.keys((await import('./gerak50.js')).GERAK50));
fs.mkdirSync(out, { recursive: true });
for (const id of ids) for (const n of daftar) for (let i = 0; i < K; i++) {
  const berkas = path.join(out, `${id}__${n}__${i}.png`); if (fs.existsSync(berkas)) continue; if (++dibuat % 30 === 0) { await b.close(); ({ b, p } = await buka()); }
  const s = await p.evaluate(async ([id, n, i, K, hadap, kel]) => { const { luwes } = await import('./petarung.js'), J = (await import('./gerak50.js')).GERAK50[n], lama = J.at(-1)[0], t = lama * (.12 + .76 * i / (K - 1)); return window.E.pngPetarung(id, 'diam', { def: kel && { ...kel, id }, w: 190, h: 215, cx: .5, skala: 1.5, nyala: 0, st: { ...luwes(J, t), hadap } }); }, [id, n, i, K, hadap, keluarga[id] || null]);
  fs.writeFileSync(berkas, Buffer.from(s, 'base64'));
}
console.log(`${ids.length * daftar.length * K} gambar -> ${out}`); await b.close(); srv.close();
