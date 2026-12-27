// Jumlah penduduk tiap wilayah, diacak antara 300 ribu dan 3 juta jiwa. Luas kota di kota_besar.js dihitung dari angka ini.
export const PENDUDUK = { suluh: 436000, arus: 781000, halilintar: 570000, layang: 1608000, basal: 720000, beku: 495000, zenit: 2862000, gerhana: 883000, tajuk: 1218000, kawah: 2272000, kaca: 536000, upas: 802000, tempa: 2052000, pita: 1232000, panggung: 2205000, gema: 1261000, dlaga: 2710000 };
export const JIWA_PER_KM2 = 22000;
/** Jari-jari kota (meter) kalau bentuknya lingkaran. */
export const jariKota = (id) => Math.sqrt(PENDUDUK[id] / JIWA_PER_KM2 / Math.PI) * 1000;
export const sebut = (n) => (n >= 1e6 ? (n / 1e6).toFixed(1).replace('.', ',').replace(',0', '') + ' juta' : Math.round(n / 1000) + ' ribu') + ' jiwa';
