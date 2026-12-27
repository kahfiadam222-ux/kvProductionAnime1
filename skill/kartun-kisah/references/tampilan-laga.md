# Kekuatan, partikel gesekan, kamera, dan warna

## Kapan kekuatan keluar
- Wujud awal dan evolusi 1: tanpa aura. Unsur hanya muncul saat menyerang.
- Evolusi 2: aura tetap menyala.
- Evolusi 3: aura lebih pekat, serpihan lebih besar dan lebih banyak (`KUAT` dan `BESAR` di `engine/gesek.js`).
- `tenaga(f, t)` di `engine/jurus.js` memberi nilai 0 sampai 1 di sekitar tebasan dan titik kena. Nilai itu menaikkan `st.nyala`. Jurus jarak jauh (panah, benang, rantai, cambuk) tidak punya `tebas`, jadi tenaganya dibaca dari `kena`. Jurus baru wajib punya salah satunya, kalau tidak kekuatannya tidak akan terlihat.
- `momen(st)` di `hiasan.js` mengubah nyala menjadi pudar halus. `st.momen` menimpanya untuk adegan khusus.

## Partikel gesekan (`engine/gesek.js`)
Tiap petarung punya serpih, bekas tebasan, dan debu telapak sendiri di tabel `GESEK`. Banyaknya mengikuti laju senjata dan kaki, bukan jadwal, sehingga selalu cocok dengan gerak.
- `n` kerapatan, `z` ukuran, `sebar` arah acak, `g` gaya tarik, `lama` umur, `naik` dorongan ke atas.
- `peka: 1` untuk senjata yang ujungnya bergerak pelan (rantai, busur, benang, kipas, cambuk).
- `letus()` membuat letusan di titik benturan; mesin sinema memanggilnya sendiri untuk setiap `kena`.
- Matikan dengan `st.gesek = 0`, atau bekas tebasannya saja dengan `K.jejak = 0`.

## Kamera laga
Adegan yang punya `bidik` otomatis mundur sedikit 0,16 detik sebelum kena lalu mendorong masuk saat kena, dengan goyang kamera genggam.
- Duel dua tokoh: pakai `ikut: "dua"` dengan lebar minimal 3,4 pada saat kena. Bidikan `kiri` atau `kanan` yang rapat memotong lawannya.
- Wajah dekat (`mata`, lebar 0,7 sampai 1) hanya untuk ancang-ancang, bukan saat kena, karena kilat menutup wajah.
- Contoh lengkap: `contoh/laga_evolusi.json` (tiga duel: evolusi 1, 2, dan 3).

### Kamera mengejar (`"kejar": 0..1` pada adegan)
Untuk laga cepat tanpa putus. Kamera mengitari petarung bolak-balik dan berganti sisi di tiap benturan, latar 3D ikut bergeser, layar tersentak searah tebasan, zoom merapat saat kena dan mengendur di antaranya, dan ujung bilah berkilau 0,15 detik sebelum menebas.
- Pakai bidikan `dua` yang mengalir (`alir`), hindari `potong`. Aksi tetap di tengah layar.
- Rapatkan serangan: 5 sampai 8 benturan dalam 7 detik, lalu satu wajah dekat sebagai napas sebelum penutup.
- Irama tiap serangan: persiapan lama, tebasan satu sampai dua frame, lalu jeda.
- Frame benturan hanya satu frame gelap dan hanya untuk benturan berat.
- Rujukan teknik: jbsiraudin.github.io/blog/demon-slayer-visual-grammar (analisis penggemar, bukan pernyataan studio).

## Badan tegak saat mengayun
`tegakkan` di `engine/petarung.js` membatasi condong dada sekitar 9 derajat pada semua serangan; tenaga datang dari bahu, lengan, lutut, dan langkah. Dikecualikan: salto, kuda-kuda rebah, kayang untuk mengelak, dan pose kena pukul. Ubah batasnya lewat `TEGAK`.

## Warna (`engine/grading.js`)
Aturannya seperti film: bayangan bergeser ke rona dingin atau rona wilayah, sorotan hangat, jenuh ditahan di nada tengah, warna kulit dilindungi, neon dibatasi.
- `NASKAH`: netral, pagi, siang, senja, malam, dan 16 unsur. `NEGERI` memasangkan wilayah dengan naskahnya.
- Paksa lewat `"grade": "senja"` pada adegan atau episode.
- Pelat 3D sudah diwarnai saat dipanggang, jadi `nilaiFrame` di `panggung.js` memakai kekuatan 0,55. Menaikkannya ke 1 membuat warna terhitung dua kali.

## Panggung 3D untuk klip tokoh (`engine/panggung.js`)
`engine/latar3d/<wilayah>.jpg` berukuran 2400x1920 diambil dari penjelajah dunia. `siapPanggung(ids)` memuatnya, `gambarPelat` menggambarnya dengan paralaks tanah, `ASAL` memasangkan tokoh dengan wilayah dan waktunya.
Pelat baru: `node scripts/jelajah.mjs`, lalu simpan sebagai jpg. Pastikan tidak ada tiang atau patung di tengah gambar.
