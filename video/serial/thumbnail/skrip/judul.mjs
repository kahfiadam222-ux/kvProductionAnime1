import { createRequire } from 'module'; import { execSync } from 'child_process'; import fs from 'fs';
const pw=createRequire(execSync('npm root -g').toString().trim()+'/')('playwright'); const [O,FT]=process.argv.slice(2), b=(f)=>fs.readFileSync(f).toString('base64');
const L=[[1,'NEGERI','YANG PECAH','#ffc24a'],[2,'CUMA','ORANG BIASA','#ff5b3c'],[3,'DI BAWAH','BUKIT','#ffcb3d'],[4,'SIAPA','PEMBOCORNYA?','#b9a2ff'],[5,'HALAMAN YANG','DISOBEK','#ff9a45'],[6,'SEMUA','BAIK-BAIK SAJA','#ff9d5c']];
const br=await pw.chromium.launch(), p=await br.newPage({viewport:{width:1080,height:1920}});
for (const [n,a,c,w] of L) { if(!fs.existsSync(`${O}/eps${n}_polos.png`)) continue;
 await p.setContent(`<style>@font-face{font-family:J;src:url(data:font/woff2;base64,${b(FT)})}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:url(data:image/png;base64,${b(`${O}/eps${n}_polos.png`)});font-family:J;overflow:hidden}
 .k{position:absolute;left:0;right:0;bottom:${1920-1610}px;text-align:center;text-transform:uppercase;color:#fff}.k div{white-space:nowrap;line-height:1.08;transform-origin:50% 100%}.e{margin-bottom:22px;line-height:1}.e span{display:inline-block;background:${w};color:#0b0b12;font-size:54px;letter-spacing:.04em;padding:8px 22px 10px;border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,.45)}
 .j span{display:inline-block;paint-order:stroke fill;-webkit-text-stroke:14px rgba(6,6,12,.92);text-shadow:0 10px 26px rgba(0,0,0,.65)}.b span{color:${w}}</style>
 <div class=k><div class=e><span>EPS ${n}</span></div><div class="j a"><span>${a}</span></div><div class="j b"><span>${c}</span></div></div>`);
 await p.evaluate(()=>document.fonts.ready); await p.evaluate(()=>{document.querySelector('.a').style.fontSize='118px';document.querySelector('.b').style.fontSize='156px'}); console.log(n,await p.evaluate(()=>[...document.querySelectorAll('span')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.right,r.top,r.bottom].map(Math.round).join(' ')}).join(' | ')));
 await p.screenshot({path:`${O}/eps${n}.png`}); }
await br.close();
