// lembar acuan tokoh untuk Blender: latar polos, lensa panjang, empat sisi
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { execSync } from 'child_process';
const pw = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright');
const K = '/home/user/kvproductionanime1/skill/kartun-kisah', ENG = K + '/engine', TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css' };
const srv = http.createServer((q, r) => { const f = path.join(ENG, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ENG) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise((o) => srv.once('listening', o));
const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 900, height: 1350 } }); p.setDefaultTimeout(900000); p.on('pageerror', (e) => console.error('GALAT', e.message));
await p.goto(`http://127.0.0.1:${srv.address().port}/jelajah.html?uji&mutu=penuh`); await p.waitForFunction('document.body.classList.contains("siap")'); await p.evaluate(async () => uji.buka('dlaga'));
const ep = JSON.parse(fs.readFileSync(K + '/contoh/serial_eps4.json'));
const T = [['kai', ep.tokoh.kai], ['felix', null]], S = [['depan', 0], ['tiga_perempat', 40], ['samping', 90], ['belakang', 180]];
for (const [nama, spek] of T) for (const [sisi, arah] of S) {
  const id = spek ? nama : 'upas';
  const data = await p.evaluate(async ([id, spek, arah]) => {
    const m = await import('/jelajah/drone.js'); window.DN?.buang(); const P = await import('/petarung.js'); P.TOKOH.upas.ular = 0; P.TOKOH.upas.senjata = null;
    const Sc = { dur: 2, jam: 'siang', kupu: 0, burung: 0, kabur: 0, partikel: 0, alam: 0, lampu: [], aktor: [{ kerja: 'tegak', nama: id, tokoh: id, di: [0, 4], arah, angin: 0, bawa: 0, laku: [[0, P.pose({ hy: 90, kl: [0, 0], kr: [0, 0], tl: [0, 6], tr: [0, 6], zl: 34, zr: 34, jl: 'lemas', jr: 'lemas' })]] }], kamera: { goyang: 0, rendah: .1, kunci: [{ t: 0, p: [0, 0, 14.5], atas: 1.0, ke: [0, .98, 4], keTanah: 1, fov: 12, naik: 1.0 }] } };
    window.DN = await m.bidikan(Sc, spek ? { [id]: spek } : {}); DN.bingkai(.5);
    const E = uji.mesin(), punya = new Set(); for (const w of DN.W) { w.G.traverse((q) => punya.add(q)); for (let q = w.G; q; q = q.parent) punya.add(q); }
    E.ad.traverse((q) => { if ((q.isMesh || q.isPoints || q.isLine || q.isSprite) && !punya.has(q)) q.visible = false; });
    const fg = E.ad.fog, bg = E.ad.background; E.ad.fog = null; E.ad.background = new (await import('/lib/three.module.js')).Color('#b9bcc2'); E.lukis(); const hasil = document.querySelector('#layar').toDataURL('image/png').split(',')[1]; E.ad.fog = fg; E.ad.background = bg;
    return hasil;
  }, [id, spek, arah]);
  fs.writeFileSync(`${nama}_${sisi}.png`, Buffer.from(data, 'base64')); console.log(nama, sisi);
}
await b.close(); srv.close();
