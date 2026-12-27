// Nama tampil tiap tokoh. Kunci = id di naskah (tidak berubah). Sehari-hari pakai nama[0]; nama lengkap muncul saat perkenalan.
export const NAMA = {
  guntur: ['Kenshin', 'Kurogane'], bara: ['Akira', 'Hayami'], salju: ['Setsuna', 'Shirayuki'], gema: ['Rin', 'Mizuno'],
  upas: ['Felix', 'Moreau'], wira: ['Max', 'Halvard'], surya: ['Elena', 'Solene'], malam: ['Nora', 'Noir'], mira: ['Emma', 'Laurent'], kawah: ['Carmen', 'Draven'],
  tirta: ['Levin', 'Wassler'], rimba: ['Arno', 'Waldheim'], dalang: ['Klara', 'Falkner'], baja: ['Gunther', 'Eisenhart'], bayu: ['Naira', 'Prahara'], liuk: ['Annika', 'Lindner'],
};
export const namaLengkap = (id) => (NAMA[id] || [id]).join(' ');
