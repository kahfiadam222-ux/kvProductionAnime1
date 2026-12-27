// Jalan utama Dlaga pada malam pasukan datang: langit merah gelap.
import dlaga from './dlaga.js';
export default { ...dlaga, nama: 'Dlaga (malam merah)',
  langit: { atas: '#12060c', tengah: '#5a1418', bawah: '#e8502a', tanah: '#2a1010', silau: '#ff5a28', kuat: 1.15, peralihan: .46, sebar: 7 }, matahari: { az: 172, alt: 14, warna: '#ff7a48', kuat: 5.5, besar: .1 },
  kabut: { warna: '#a83420', kuat: .55, rapat: .0046, tinggi: .02, maks: .92, silau: .9 }, awan: { dasar: 300, tebal: 240, tutup: .58, rapat: 1.1, skala: .0016, terang: '#ff6a38', kuat: 1.0, gelap: '#2a0e14' },
  tutup: ['#4a2a20', .14], ambien: 1.5, warnaAO: '#3a1a28', udara: 'bara', tokohTerang: 1.0, gradasi: { pajanan: 1.22, jenuh: 1.06, bayang: '#200a18', terang: '#ffdcc0' } };
