// node --test skill/kartun-kisah/tests/fisika.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { lapisFisik, pasangFisika, siapkanFisika, gantung, seimbangkan, normalPermukaan } from '../engine/jelajah/fisika.js';

const diam = () => ({ hx: 0, hy: 91, cd: 0, kp: 0, kl: [-9, 0], kr: [9, 0], tl: [-24, 78], tr: [26, 80], mata: 1, mulut: 0, alis: 0 });
const tokoh = (o = {}, st = diam, x = () => 0, di = [0, 0], arah = 0) => { const w = { o, st, x, p: { z: 1 } };
  w.letak = (t) => [di[0] + Math.sin(arah) * x(t), di[1] + Math.cos(arah) * x(t), arah]; w.arahJalan = () => arah; return w; };
const lapis = (w, t, extra = {}) => lapisFisik(w.st(t), w, w.o, t, t, { D: null, W: extra.W || [w], t });

test('kaki yang menapak terkunci di tanah walau siklus langkah tidak pas dengan laju', () => {
  const st = (t) => ({ ...diam(), kl: [10 - 40 * t, 0] }); // pose mundur 40 cm/dtk
  const w = tokoh({}, st, (t) => .8 * t);                    // badan maju 80 cm/dtk
  const tanah = (t) => { const s = w.st(t); lapisFisik(s, w, w.o, t, t, { D: null, W: [w], t }); return w.x(t) * 100 + s.kl[0]; };
  assert.ok(Math.abs(tanah(.40) - tanah(.20)) < 1, `telapak bergeser ${tanah(.40) - tanah(.20)} cm`);
});

test('tokoh diam tidak diubah posisinya kakinya', () => {
  const w = tokoh(), s = w.st(1); lapisFisik(s, w, w.o, 1, 1, { D: null, W: [w], t: 1 });
  assert.deepEqual([s.kl, s.kr], [[-9, 0], [9, 0]]);
});

test('condong saat mulai bergerak, menahan saat berhenti', () => {
  const w = tokoh({}, diam, (t) => (t < 1 ? 0 : t < 2 ? 1.5 * (t - 1) : 1.5));
  const cd = (t) => { const s = w.st(t); lapisFisik(s, w, w.o, t, t, { D: null, W: [w], t }); return s.cd; };
  assert.ok(cd(1) > .05); assert.ok(cd(2) < -.05);
});

test('impact reaction terdorong ke belakang lalu kembali ke pose', () => {
  const w = tokoh({ kena: [[1, 1]] }), a = w.st(1.1), b = w.st(2.5);
  lapisFisik(a, w, w.o, 1.1, 1.1, { D: null, W: [w], t: 1.1 }); lapisFisik(b, w, w.o, 2.5, 2.5, { D: null, W: [w], t: 2.5 });
  assert.ok(a.hx < -4 && a.cd < -.1); assert.deepEqual([b.hx, b.cd], [0, 0]);
});

test('landing recovery menurunkan pinggul sesaat sesudah mendarat', () => {
  const st = (t) => (t > .5 && t < 1 ? { ...diam(), kl: [-9, 40], kr: [9, 40] } : diam()), w = tokoh({}, st);
  const hy = (t) => { const s = w.st(t); lapisFisik(s, w, w.o, t, t, { D: null, W: [w], t }); return s.hy; };
  assert.ok(hy(1.1) < 85); assert.ok(hy(2) > 90.5);
});

test('inertialization meredam pose yang melompat', () => {
  const st = (t) => (t < 1 ? diam() : { ...diam(), tr: [86, 80] }), w = tokoh({}, st), s = w.st(1.01);
  lapisFisik(s, w, w.o, 1.01, 1.01, { D: null, W: [w], t: 1.01 });
  assert.ok(s.tr[0] < 50, String(s.tr[0]));
});

test('hang time: puncak ditahan lebih lama, awal dan akhir lompatan tetap', () => {
  const Q = (t) => (t > 0 && t < 1 ? 4 * t * (1 - t) : 0), lama = (f) => [...Array(100)].filter((_, i) => f(i / 100) > .9).length;
  assert.ok(lama((t) => gantung(Q, t)) > lama(Q)); assert.equal(gantung(Q, 1.5), 0);
});

test('motion warping membawa penyerang tepat ke jarak jangkauan, collision memisahkan badan', () => {
  const S = siapkanFisika({ aktor: [{ nama: 'a' }, { nama: 'b' }], benturan: [[1, 'a', 'b']] });
  assert.equal(S.guncang.length, 1); assert.equal(S.aktor[1].kena.length, 1);
  const a = tokoh(S.aktor[0], diam, () => 0, [0, 0]), b = tokoh(S.aktor[1], diam, () => 0, [0, 1.4]);
  pasangFisika([a, b], S, null);
  const jarak = (t) => Math.hypot(a.letak(t)[0] - b.letak(t)[0], a.letak(t)[1] - b.letak(t)[1]);
  assert.ok(Math.abs(jarak(1) - .72) < .02, String(jarak(1))); assert.ok(Math.abs(jarak(3) - 1.4) < .02);
  const c = tokoh({ nama: 'c' }, diam, () => 0, [0, 0]), d = tokoh({ nama: 'd' }, diam, () => 0, [0, .1]);
  pasangFisika([c, d], {}, null);
  assert.ok(Math.hypot(c.letak(0)[0] - d.letak(0)[0], c.letak(0)[1] - d.letak(0)[1]) > .4);
});

test('surface normal hanya pada rentang yang diminta, fisika: 0 mematikan semuanya', () => {
  const o = { permukaan: [[1, 2, [1, 0, 0]]] };
  assert.equal(normalPermukaan(o, 0), null); assert.equal(normalPermukaan(o, 1.5)[1], 1);
  const S = { fisika: 0, benturan: [[1, 'a', 'b']] }; assert.equal(siapkanFisika(S), S);
});

test('badan seimbang: titik berat ditarik ke atas tumpuan, telapak tidak pindah', () => {
  const s = { ...diam(), cd: .8, kl: [-10, 0], kr: [10, 0] }; seimbangkan(s);
  assert.ok(s.hx + 32 * Math.sin(.8) <= 16.5, String(s.hx)); assert.deepEqual([s.kl, s.kr], [[-10, 0], [10, 0]]);
  const t = diam(); seimbangkan(t); assert.equal(t.hx, 0);
});
