// Jalankan tiap gerakan latihan pada tiap tokoh (rangka 3D yang sama dengan video, 24 fps) dan laporkan yang tidak masuk akal.
//   node scripts/periksa_gerak.mjs [--id bara,kai] [--gerak jab,lambai] [--rinci]
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const require = createRequire(import.meta.url); let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const AKAR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), ENG = path.join(AKAR, 'engine');
const opt = (n) => { const i = process.argv.indexOf('--' + n); return i < 0 ? undefined : process.argv[i + 1] ?? true; };
const TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ENG, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ENG) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r); });
await new Promise((r) => srv.listen(0, '127.0.0.1', r));
const keluarga = JSON.parse(fs.readFileSync(path.join(AKAR, 'contoh/serial_eps2_drone.json'))).tokoh;
const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const p = await b.newPage(); p.setDefaultTimeout(0);
p.on('pageerror', (e) => console.error('ERR', e.message)); p.on('console', (m) => m.text().startsWith('>') && console.log(m.text()));
await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`); await p.waitForFunction('window.siap'); if (opt('tekuk')) await p.evaluate(() => { globalThis.TEKUK = 1; }); if (opt('urai')) await p.evaluate((u) => { globalThis.URAI = u; }, String(opt('urai')).split(',').map(Number)); await p.evaluate(async () => { await window.pilih({ gaya: 'sinema' }); });
const ids = opt('id') ? String(opt('id')).split(',') : null, gerak = opt('gerak') ? String(opt('gerak')).split(',') : null;
const hasil = await p.evaluate(async ({ keluarga, ids, gerak }) => {
  const { TOKOH, luwes } = await import('./petarung.js'), { Tubuh3D } = await import('./tubuh3d.js'), { GERAK50 } = await import('./gerak50.js');
  const semua = { ...TOKOH }; for (const i of ['kai', 'ayah', 'ibu', 'kakak']) semua[i] = keluarga[i];
  const L = ids || Object.keys(semua), G = gerak || Object.keys(GERAK50), temuan = [];
  const jarak = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), kurang = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], v = (q) => [q.x, q.y, q.z];
  const keSumbu = (q, a, c) => { const u = kurang(c, a), w = kurang(q, a), l = Math.max(0, Math.min(1, (u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) / (u[0] ** 2 + u[1] ** 2 + u[2] ** 2))); return jarak(q, [a[0] + u[0] * l, a[1] + u[1] * l, a[2] + u[2] * l]); };
  let frame = 0;
  for (const id of L) {
    Tubuh3D.lepasSemua();
    for (const n of G) {
      const J = GERAK50[n], lama = J.at(-1)[0], at = (t) => ({ hadap: 30, ...luwes(J, t) }), o = new Tubuh3D(id, semua[id]); o.siapkan(at, 0, lama, () => [-60, 0]); if (!o.a3) o.bangun3();
      const F = []; let tangkap; globalThis.CATAT_LENGAN = (_, t, SK, TG, R, m) => { tangkap = { SK: SK.map(v), TG: TG.map(v), R, m }; };
      for (let i = 0; i <= Math.round(lama * 24); i++) { const t = i / 24, st = at(t); o.atur3(st, t, {}); const { SK, TG, R, m } = tangkap, K = o.kakiP, H = [R.H[0], R.H[1], 0], e = m.elements, bahu = [e[4] * 43 + e[12], e[5] * 43 + e[13], e[6] * 43 + e[14]];
        F.push({ t, st, H, B: bahu, kep: [R.kep[0], R.kep[1], 0], bahuS: [-12.2, 12.2].map((z) => [e[4] * 43.5 + e[8] * z + e[12], e[5] * 43.5 + e[9] * z + e[13], e[6] * 43.5 + e[10] * z + e[14]]), siku: [SK[0], SK[1]], tangan: [TG[0], TG[1]], wrist: o.prg.map(v), lutut: [v(K[0][1]), v(K[1][1])], kaki: [v(K[0][2]), v(K[1][2])], pinggul: [v(K[0][0]), v(K[1][0])], r: R.r || 0 }); frame++; }
      if (globalThis.URAI) for (const f of F) if (f.t >= globalThis.URAI[0] && f.t <= globalThis.URAI[1]) console.log('> ' + n + ' ' + f.t.toFixed(2) + ' ' + [0, 1].map((k) => ['bahu', 'siku', 'genggam', 'pergelangan', 'pinggul', 'lutut', 'telapak'].map((c) => c + ' ' + { bahu: f.bahuS, siku: f.siku, genggam: f.tangan, pergelangan: f.wrist, pinggul: f.pinggul, lutut: f.lutut, telapak: f.kaki }[c][k].map((x, q) => Math.round(x - f.H[q]))).join('  ')).join(' | '));
      if (globalThis.TEKUK) { const tk = (a, b, c) => { const u = kurang(a, b), w = kurang(c, b); return Math.round(180 - Math.acos(Math.max(-1, Math.min(1, (u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) / (Math.hypot(...u) * Math.hypot(...w) || 1)))) * 180 / Math.PI); }, med = (L) => L.sort((a, b) => a - b)[L.length >> 1], L = F.flatMap((f) => [0, 1].map((k) => tk(f.pinggul[k], f.lutut[k], f.kaki[k]))), S = F.flatMap((f) => [0, 1].map((k) => tk(f.bahuS[k], f.siku[k], f.wrist[k]))); console.log(`> ${n}: lutut ${med(L)} (${Math.min(...L)}-${Math.max(...L)}), siku ${med(S)} (${Math.min(...S)}-${Math.max(...S)})`); }
      const catat = (jenis, t, nilai) => temuan.push({ id, n, jenis, t: +t.toFixed(2), nilai: +nilai.toFixed(1) });
      for (let i = 0; i < F.length; i++) { const a = F[i], z = F[i - 1], y = F[i - 2];
        const semuaTitik = [...a.siku, ...a.tangan, ...a.lutut, ...a.kaki, a.kep].flat(); if (semuaTitik.some((x) => !Number.isFinite(x))) { catat('NaN', a.t, 0); continue; }
        for (const s of [0, 1]) { const sisi = s ? 'kanan' : 'kiri';
          if (a.kaki[s][1] < -4) catat(`telapak ${sisi} tembus lantai`, a.t, -a.kaki[s][1]);
          const dT = keSumbu(a.tangan[s], a.H, a.B); if (dT < 5.5) catat(`tangan ${sisi} menembus badan`, a.t, 5.5 - dT);
          const dK = jarak(a.tangan[s], a.kep); if (dK < 11) catat(`tangan ${sisi} menembus kepala`, a.t, 11 - dK);
          // lutut harus menekuk ke depan garis pinggul-telapak selama badan tegak
          if (Math.abs(a.st.cd || 0) < .6 && !a.r && !(a.st.ay > 1) && a.pinggul[s][1] - a.kaki[s][1] > 45) { const P = a.pinggul[s], Q = a.kaki[s], M = a.lutut[s], l = Math.max(0, Math.min(1, (P[1] - M[1]) / (P[1] - Q[1] || 1))), dx = M[0] - (P[0] + (Q[0] - P[0]) * l); if (dx < -5) catat(`lutut ${sisi} menekuk ke belakang`, a.t, -dx); }
          // lengan tidak boleh terlipat rapat, dan siku tidak boleh masuk ke dalam badan
          const u = kurang(a.bahuS[s], a.siku[s]), w = kurang(a.tangan[s], a.siku[s]), sudut = Math.acos(Math.max(-1, Math.min(1, (u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) / (Math.hypot(...u) * Math.hypot(...w) || 1)))) * 180 / Math.PI;
          if (sudut < 38) catat(`lengan ${sisi} terlipat rapat`, a.t, 38 - sudut);
          const dS = keSumbu(a.siku[s], a.H, a.B); if (dS < 7) catat(`siku ${sisi} masuk badan`, a.t, 7 - dS);
          if (!z) continue;
          // loncatan: siku atau lutut berpindah jauh padahal ujungnya hampir diam, atau titik mana pun bolak-balik dalam satu bingkai
          for (const [sendi, ujung, nama] of [['siku', 'tangan', 'siku'], ['lutut', 'kaki', 'lutut']]) { const d = jarak(kurang(a[sendi][s], a.H), kurang(z[sendi][s], z.H)), du = jarak(kurang(a[ujung][s], a.H), kurang(z[ujung][s], z.H)); if (d > 14 && d > du * 1.6 + 6) catat(`${nama} ${sisi} meloncat`, a.t, d); }
          if (y) for (const k of ['siku', 'tangan', 'lutut', 'kaki']) { const p1 = kurang(y[k][s], y.H), p2 = kurang(z[k][s], z.H), p3 = kurang(a[k][s], a.H), u = kurang(p2, p1), w = kurang(p3, p2), du = Math.hypot(...u), dw = Math.hypot(...w); if (du > 7 && dw > 7 && (u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) / (du * dw) < -.6) catat(`${k} ${sisi} bergetar`, a.t, Math.min(du, dw)); }
        }
        if (jarak(a.kaki[0], a.kaki[1]) < 6) catat('kedua telapak bertumpuk', a.t, 6 - jarak(a.kaki[0], a.kaki[1]));
      }
    }
    console.log(`> ${id} selesai`);
  }
  return { temuan, frame, tokoh: L.length, gerak: G.length };
}, { keluarga, ids, gerak });
const per = {}; for (const q of hasil.temuan) { const k = `${q.n} | ${q.jenis}`; const e = (per[k] ||= { n: 0, maks: 0, contoh: q, id: new Set() }); e.n++; e.id.add(q.id); if (q.nilai > e.maks) { e.maks = q.nilai; e.contoh = q; } }
console.log(`${hasil.tokoh} tokoh x ${hasil.gerak} gerakan, ${hasil.frame} bingkai, ${hasil.temuan.length} temuan`);
for (const [k, e] of Object.entries(per).sort((a, b) => b[1].n - a[1].n).slice(0, opt('rinci') ? 500 : 80)) console.log(`${k} | ${e.n} bingkai, ${e.id.size} tokoh, terparah ${e.maks} (${e.contoh.id} dtk ${e.contoh.t})`);
await b.close(); srv.close();
