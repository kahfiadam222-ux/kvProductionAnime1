// lengan.mjs siap.json langkah bagian/jumlah : ukur tembus kepala/badan dan lonjakan siku/tangan
import { createRequire } from 'module'; import fs from 'fs'; import http from 'http'; import path from 'path'; import { spawn } from 'child_process';
const src = fs.readFileSync('kk/scripts/render.mjs', 'utf8'); const [,, f, st = '2', bg = '0/1'] = process.argv, [k, n] = bg.split('/').map(Number);
// pakai server dan pembuka halaman milik render.mjs, potong bagian sesudahnya
const i = src.indexOf("const save = (f, s)"); const kepala = src.slice(0, i).replaceAll('import.meta.url', JSON.stringify('file://' + path.resolve('kk/scripts/render.mjs')));
fs.writeFileSync(`_l${process.pid}.mjs`, kepala + `
const ep = JSON.parse(fs.readFileSync(${JSON.stringify(f)})); ep.lebar=180; ep.tinggi=320; ep.kaburGerak=0; ep.lebur=0; const { b, p } = await open(ep);
const R = await p.evaluate(async ([st,k,n]) => { const L=[]; let T=0; globalThis.CATAT_LENGAN=(o,t,SK,TG,R,M,lokal)=>{ if (R.r) return; const q=(v)=>[+v.x.toFixed(1),+v.y.toFixed(1),+v.z.toFixed(1)]; L.push([+T.toFixed(3),o.id,o.d.senjata||'',SK.map(q),TG.map(q),R.kep.map((v)=>+v.toFixed(1)),R.H.map((v)=>+v.toFixed(1)),+R.cd.toFixed(2)]); }; const N=Math.floor(E.durasi?.()||${JSON.parse(fs.readFileSync(f)).durasi}*24), a=Math.floor(N*k/n), z=Math.floor(N*(k+1)/n); for(let i=a;i<z;i+=st){ T=i/24; await E.renderAt(T);} return L; }, [${+st},${k},${n}]);
fs.writeFileSync(${JSON.stringify(f)}.replace('.json', '_lengan${k}.json'), JSON.stringify(R)); console.log(R.length); await b.close(); srv.close(); process.exit(0);`);
spawn('node', [`_l${process.pid}.mjs`], { stdio: 'inherit' }).on('close', () => fs.unlinkSync(`_l${process.pid}.mjs`));
