// Sawah Dlaga saat matahari terbenam.
import sawah from './dlaga_sawah.js';
export default { ...sawah, nama: 'Sawah Dlaga (senja)',
  langit: { atas: '#3a3a78', tengah: '#d8788a', bawah: '#ffb860', tanah: '#6a4a40', silau: '#ffb050', kuat: .86, peralihan: .40, sebar: 10 }, matahari: { az: 168, alt: 9, warna: '#ff9a50', kuat: 5.2, besar: 1.8 },
  kabut: { warna: '#f0a878', kuat: .82, rapat: .0050, tinggi: .02, maks: .92, silau: 1.0 }, awan: { dasar: 420, tebal: 200, tutup: .46, rapat: .9, skala: .0013, terang: '#ffb07a', kuat: 1.5, gelap: '#8a5a90' }, warnaAO: '#5a3a68', udara: 'kunang', gradasi: { pajanan: .96, jenuh: 1.08, bayang: '#3a2060', terang: '#ffe8c8' } };
