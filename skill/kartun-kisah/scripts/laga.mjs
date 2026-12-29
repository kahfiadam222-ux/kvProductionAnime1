// Isi bunyi laga otomatis: node laga.mjs episode.json keluaran.json
// Waktu tiap langkah, ayunan, elakan, dan hantaman dibaca dari koreografinya, jadi bunyi selalu pas dengan gambar.
import fs from 'node:fs'; import { susun, kurvaWaktu, iramaKena, GAYA } from '../engine/jurus.js'; import '../engine/laga.js';
const [src, dst] = process.argv.slice(2), ep = JSON.parse(fs.readFileSync(src, 'utf8')); let n = 0;
const UNSUR = { bara: 'api', guntur: 'guntur', wira: 'batu', tirta: 'air', bayu: 'angin', salju: 'beku', malam: 'hampa', kawah: 'lava', surya: 'suci', rimba: 'akar', upas: 'desis' };
ep.adegan.forEach((s, i) => { if (!s.lakon) return; const L = susun(s.lakon), kena = (k) => k.balas && !/elak|salto/i.test(k.balas), dur = (ep.adegan[i + 1]?.mulai ?? ep.durasi) - s.mulai;
  const w = kurvaWaktu(...iramaKena(s.lakon, L, s.bidik)), S = [], tr = (t, nm, g) => { const x = w.nyata(t); if (x >= -.02 && x < dur) S.push({ t: +x.toFixed(3), n: nm, g: +g.toFixed(2), oto: 1 }); };
  for (const k of L.kena) { if (!kena(k)) { tr(k.t - .05, 'kibas', .8); tr(k.t - .03, 'desing_berat', .8); continue; } if (k.kuat >= 1.4) { tr(k.t - .50, 'hisap', .8); } tr(k.t, k.kuat < .5 ? 'hantam_ringan' : k.kuat < 1 ? 'hantam' : 'hantam_berat', .7 + .3 * k.kuat); if (k.kuat >= 1) tr(k.t, 'kilatan', .45); if (k.kuat >= 1.3) tr(k.t + .02, 'gemuruh', .7); }
  for (const sisi of ['kiri', 'kanan']) { const f = L[sisi]; if (!f) continue; for (const [a, , , k] of f.sapuan) tr(a, k >= 1.1 ? 'desing_berat' : 'desing', .5 + .3 * k); for (const [a, , k] of f.tebas) { tr(a, 'desing_berat', .5 + .3 * k); tr(a + .02, 'bilah', .35 * k); } }
  for (const e of L.efek) { if (e.j === 'kepulan') tr(e.t, (e.n || 7) > 11 ? 'mendarat' : 'tapak', .8); else if (e.j === 'gesek') tr(e.t, 'gesekan', .9); else if (e.j === 'retak') tr(e.t, 'batu', .7); else if (e.j === 'gelegar') { tr(e.t - .42, 'hisap', .7); tr(e.t, 'gelegar', 1.25); tr(e.t + .10, 'tanah_retak', 1.0); } else if (e.j === 'pilar') for (let q = 0; q < 4; q++) tr(e.t + .05 + q * .055, 'tanah_retak', .5 - .06 * q); else if (e.j === 'lesat') tr(e.t, 'guntur', .5); else if (e.j === 'asal') tr(e.t, 'hisap', .45 + .12 * e.nb); else if (e.j === 'bekas') { tr(e.t + .06, 'tanah_retak', .5 + .17 * e.nb); if (e.nb > 1) tr(e.t + .22, 'batu', .35 + .15 * e.nb); } }
  for (const u of s.lakon.urut) if (u.jurus && UNSUR[s.lakon[u.siapa].id]) tr(u.t + .3, UNSUR[s.lakon[u.siapa].id], .55);
  s.sfx = [...(s.sfx || []).filter((q) => !q.oto), ...S]; n += S.length; });
fs.writeFileSync(dst, JSON.stringify(ep, null, 1)); console.log(`${n} bunyi dipasang -> ${dst}`);
