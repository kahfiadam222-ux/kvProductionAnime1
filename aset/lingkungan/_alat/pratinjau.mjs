// Muat ulang semua .glb dengan GLTFLoader lalu simpan pratinjau.  node pratinjau.mjs <folder node_modules/three> [aset...]
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const require = createRequire(import.meta.url); let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const AKAR = path.dirname(path.dirname(fileURLToPath(import.meta.url))), THREE = path.resolve(process.argv[2]), pilih = process.argv.slice(3);
const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage(); p.on('console', (m) => { if (m.type() !== 'log') console.log('[halaman]', m.text()); });
await p.route('http://aset/**', (r) => { const u = new URL(r.request().url()).pathname.slice(1);
  if (!u) return r.fulfill({ contentType: 'text/html', body: `<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script><script type="module" src="/_alat/adegan.js"></script>` });
  const f = u.startsWith('three/') ? path.join(THREE, u.slice(6)) : path.join(AKAR, u);
  r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('js') ? 'text/javascript' : f.endsWith('png') ? 'image/png' : 'application/octet-stream' }); });
await p.goto('http://aset/'); await p.waitForFunction(() => window.siap, null, { timeout: 60000 });
const DAFTAR = { rumput: 'rumput_tanah/pratinjau.png', batu: 'batu/pratinjau.png', gunung: 'pegunungan/pratinjau.png', langit: 'langit/pratinjau.png', gabungan: 'pratinjau_gabungan.png', angin: 'rumput_tanah/pratinjau_angin.png' };
for (const [k, f] of Object.entries(DAFTAR)) { if (pilih.length && !pilih.includes(k)) continue;
  const d = await p.evaluate((n) => window.gambar(n), k); fs.writeFileSync(path.join(AKAR, f), Buffer.from(d.split(',')[1], 'base64')); console.log(f); }
await b.close();
