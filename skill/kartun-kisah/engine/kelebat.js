// Jurus kelebat: petarung lenyap lalu muncul di empat titik (samping, belakang, atas, depan) dan menebas di tiap titik.
// Hanya untuk tokoh yang unsurnya memang bisa hilang: petir, cermin, bayangan, cahaya, angin, dan peniru.
// Di tiap titik ada letupan unsur (efek 'kelebat'), jadi mata penonton selalu dituntun ke tempat muncul berikutnya.
const { min, max } = Math, UDARA = { kl: [-32, 44], kr: [18, 50] };
// [ancang, tebas] untuk titik samping, belakang, atas, depan. jauh = jarak bidik untuk pemanah.
const RUPA = {
  guntur: { P: [['iaiRapat', 'iaiLepas'], ['iaiRapat', 'iaiSilang'], ['tinggi', 'bacok3', { dua: 1 }], ['iaiRapat', 'iaiLepas']], usai: 'iai', awal: 'iaiRapat', sarung: 1 },
  mira: { P: [['silangKembar', 'tebasKiri'], ['silangKembar', 'tebasKanan'], ['silangKembar', 'bukaKembar'], ['silangKembar', 'bukaKembar']], usai: 'siagaKembar', awal: 'silangKembar' },
  malam: { P: [['sapuAncang', 'sapu'], ['sapuAncang', 'sapu', { th: -.9 }], ['tinggi', 'hantam', { dua: 1 }], ['sapuAncang', 'sapu']], usai: 'tenggelam', awal: 'tenggelam' },
  bayu: { P: [['kibasBalik', 'kibas'], ['kibasBalik', 'kibas'], ['kibasBalik', 'kibas', { th: .2 }], ['kibasBalik', 'kibas']], usai: 'ringan', awal: 'ringan' },
  gema: { P: [['iaiRapat', 'iaiLepas'], ['iaiRapat', 'iaiSilang'], ['iaiRapat', 'iaiLepas'], ['iaiRapat', 'iaiLepas']], usai: 'usaiCermin', awal: 'iaiRapat' },
  surya: { P: [['tarik', 'tarik'], ['tarik', 'tarik'], ['busurUdara', 'busurUdara'], ['busurLutut', 'busurLepas']], usai: 'siaga', awal: 'siaga', panah: 1 },
};
const lepas = { tarik: { tl: [55, 118], tr: [-20, 120], sr: 1, lepas: 1 }, busurUdara: { tl: [48, 92], tr: [-20, 110], cd: .3, lepas: 1 }, busurLepas: {} };
/** Waktu tiap titik: lenyap sebelumnya, muncul, kena. */
const M = [[.16, .235, .31], [.42, .495, .57], [.68, .765, .86], [.98, 1.075, 1.19]];
const buat = (id) => ({ D, lv }) => { const R = RUPA[id], j = R.panah ? 1 : 0, T = [[j ? max(.2, D - 2.2) : D - 1.0, 0, j ? -1.3 : .75, 1], [D + (j ? 1.7 : 1.0), 0, j ? .5 : -.45, -1], [j ? D - 1.5 : D - .75, j ? 1.7 : 1.15, -.1, 1], [j ? max(.1, D - 2.1) : D - 1.0, 0, 0, 1]];
  const pose = [[0, R.awal], [.15, R.awal, 'lembut', { hy: 66 }]], x = [[0, 0], [.16, .02]], y = [[0, 0], [.16, 0]], dl = [[0, 0], [.16, 0]], arah = [[0, 1]], tampak = [], tebas = [], kena = [], efek = [{ j: 'alur', t: .10, lama: 1.15 }]; let L0 = [0, 0, 0];
  M.forEach(([a, b, k], i) => { const [X, Y, Z, ar] = T[i], [p, q, u = {}] = R.P[i], ud = i === 2 ? { ...UDARA, ...u } : u, m = (a + b) / 2, akhir = i === 3;
    tampak.push([a, 1], [a + .008, 0, 'lurus'], [b - .008, 0], [b, 1, 'lurus']); pose.push([m, p, 'cepat', ud], [b + .015, p, 'lurus', ud], [k, q, 'cepat', { ...ud, ...(j ? lepas[q] : {}) }], [akhir ? 1.52 : M[i + 1][0] + .005, q, 'lurus', { ...ud, ...(j ? lepas[q] : {}) }]);
    x.push([m, X - .06 * ar, 'lurus'], [k, X + .10 * ar, 'cepat'], [akhir ? 1.52 : M[i + 1][0], X + .14 * ar]); y.push([m, Y, 'lurus'], [akhir ? 1.52 : M[i + 1][0], Y * .92]); dl.push([m, Z, 'lurus'], [k, Z * (akhir ? 0 : .55), 'cepat']); arah.push([m, ar]);
    if (!j) tebas.push([b, k + .04, akhir ? 1.4 : .9]); efek.push({ j: 'kelebat', t: a - .01, x: L0[0], y: L0[1], dl: L0[2], nb: lv }, { j: 'kelebat', t: b - .02, x: X, y: Y, dl: Z, muncul: 1, nb: lv }); if (j) efek.push({ j: 'panah', t: k - .02, x0: X + .4 * ar, y0: Y + 1.2, x1: D, y1: 1.05, lama: .06, sebar: 1 });
    kena.push([k + (j ? .04 : 0), j ? 'tusuk' : 'tebas', akhir ? 1.4 : .4, akhir ? .5 : .04]); L0 = [X, Y, Z]; });
  pose.push([1.95, R.usai, 'lembut']); return { lama: 1.95, pose, x, y, dl, arah, tampak, tebas, efek, kena, ...(R.sarung ? { sarung: 1 } : {}) }; };
export const KELEBAT = Object.fromEntries(Object.keys(RUPA).map((id) => [id, buat(id)])); void min;
