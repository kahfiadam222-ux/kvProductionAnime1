# Tokoh 3D

Semua petarung, Kai, keluarganya, dan warga adalah model 3D: badan dan anggota tubuh tabung, kepala bola berwajah, rambut, kain, dan senjata bervolume. Gayanya tetap stick tabung bergaris tipis. Posenya tetap ditulis seperti biasa (`kunci`, `lakon`); mesin memberi kedalaman sendiri.

## Arah hadap

`hadap` ditulis di `tokoh`, `lakon.kiri/kanan`, atau `warga`:

| Derajat | Terlihat |
|---|---|
| 0 | samping |
| 45 | serong depan (paling enak untuk dialog dan perkenalan) |
| 90 | tepat dari depan, menatap penonton |
| 180 | samping, menghadap sisi sebaliknya |
| -90 atau 270 | punggung |

- Tetap: `"hadap":60`. Berputar: `"hadap":[[0,-90],[1.2,45]]`. Putar penuh: `[[0,90],[2,450]]`.
- Tanpa `hadap`, tokoh berayun pelan antara 30 dan 64 derajat; dalam duel 24 derajat supaya jejak senjata tetap menempel di bilahnya. Jangan lewat 35 saat menyerang.
- `toleh`: kepala saja yang berpaling, derajat positif ke arah kamera.
- `arah` -1 mencerminkan tokoh ke kiri; `hadap` tetap dihitung dari samping ke arah kamera.

## Supaya tidak kembali seperti wayang

- Ganti arah hadap antar adegan dan putar badan pada kata penting. Deretan adegan yang semuanya menyamping terasa gepeng walau modelnya 3D.
- Punggung untuk menatap pemandangan atau pergi, depan untuk pengakuan dan akhir cerita, serong untuk selebihnya.
- Senjata panjang bisa menutup wajah bila `hadap` 70 sampai 110 dengan pose siaga. Pakai pose `tenang`, atau hentikan putaran di 50.
- Siluet (`"siluet":1`) tetap gelap tetapi berbentuk: cahaya tepi memperlihatkan volume, wajah dan warna tetap rahasia.

## Rambut

`engine/rambut3d.js`. Satu gaya terdiri dari dua sampai empat `Lapis`: lembar yang mengalir dari ubun-ubun, menyatu di pangkal, dan baru membelah lembut di ujung. `DASAR()` adalah tirai utuh di bawahnya supaya kulit kepala tidak pernah terlihat di sela gumpal. Guratan helai dan pita kilau dilukis di teksturnya. Gaya: `acak, poni, jabrik, samping, cepak, belakang, bob, panjang, kuncir, sanggul, gundul`.

- Gaya baru: tambah di `GAYA`. `ujung(sudut)` adalah ketinggian ujung (0 = depan, 180 = tengkuk), `juntai` panjang yang jatuh lurus (cm), `lancip` dan `mulai` mengatur seberapa runcing dan di mana mulai membelah. Jaga `lancip` di bawah .75 dan jumlah gumpal 5 sampai 13; lebih banyak dan lebih runcing akan terlihat seperti duri.
- Jarak sudut antara `asal` dan `ujung` harus di bawah 180 derajat, kalau tidak lembarnya melewati wajah.

## Pakaian

`engine/busana3d.js`. Semua tokoh otomatis memakai baju berlapis: baju dalam, luaran terbuka bertepi bordir, lengan longgar, celana berlilit, rok dalam dan rok luar, obi atau sabuk berkantong, pita berumbai, tali selempang, jubah. Polanya mengikuti `badan.jenis` (`mantel, silang, rompi, zirah, jubah, batik, perban`; lihat `POTONG`), ragam hiasnya mengikuti `unsur` (`MOTIF`), warnanya dari `badan.w, w2, w3`.

- `ekor: { w, d, n, p }` rok luar, `p` panjang (cm); di bawah 40 menjadi tunik lurus. `jubah`, `syal`, dan `bulu` menambah lapisan.
- Kain mengikuti rantai verlet, jadi tertinggal saat bergerak dan jatuh saat berhenti. Paha mendorong rok, sehingga kaki tidak menembusnya.
- Warga (id `w` + angka) memakai versi ringan tanpa rok luar.

## Cahaya dan kilau

`polesan()` di `tubuh3d.js` menambah sentuhan akhir ke semua bahan: cahaya tepi (`TEPI`), bayangan kulit yang hangat, kilau satin pada kain, dan benang bordir yang berkilat saat tokoh berputar. Warna kain dipekatkan (`kaya`), dan `badan.w2` menjadi benang emas untuk warna hangat atau perak untuk warna dingin (`logam`). Pilih `w` yang gelap atau jenuh dan `w2` yang kontras supaya bordirnya terbaca; dua warna yang berdekatan membuat motifnya hilang.

## Modul tokoh

| Berkas | Isi |
|---|---|
| `gaya.js` | potongan baju tiap negeri (`GAYA_BAJU`), dipakai lewat `gaya` di tokoh; `GAYA_WILAYAH` untuk warga |
| `hiasan.js` | lipatan celana, perlengkapan yang menggantung dan berayun, partikel momen |
| `proporsi.js` | tinggi, bahu, pinggang, otot, dan ukuran kepala tiap tokoh (`PROPORSI`) |
| `watak.js` | bentuk mata dan kebiasaan ekspresi tiap tokoh (`MATA`, `WATAK`) |
| `nama.js` | nama tampil; `namaLengkap(id)` untuk perkenalan |
| `asap.js` | asap, api, dan daun dari simulasi fluida |
| `auraUnsur.js` | aura tiap kekuatan sebagai unsurnya sendiri |
| `roh2.js` | naga petir, roh angin kecil, kawanan kucing kristal |
| `agung.js` | sarang ular, gudang senjata melayang, lengan akar |

Aturan rupa yang sudah disepakati: potongan baju mengikuti pakaian laga anime, bukan rok lebar bermotif atau selempang kain; proporsi berbeda-beda tetapi tidak ada yang gemuk; tangan ramping; partikel hanya pada momen tertentu, selebihnya aura.

## Mesin

`engine/tubuh3d.js` (three.js di `engine/lib`): `Tubuh3D` mewarisi `Petarung`, jadi rangka, kain verlet, dan jurus sama. Senjata, sayap, dan tanduk dilukis 2D lalu ditebalkan menjadi relief dua sisi (`Relief`; ukuran per senjata di `UKUR`). Senjata baru cukup ditambahkan ke `senjata2d.js`, lalu beri kotak dan ketebalannya di `UKUR`. Benda kerja warga (gerobak, gitar, tungku) masih gambar datar; beri `pegang:1` pada pekerjaan yang bendanya harus ikut tangan saat badan berputar.

Tokoh yang hanya ada di berkas episode ikut dicetak dengan `--tokoh berkas.json`. Periksa tokoh baru dari empat arah: `node scripts/render.mjs --putar folder --id bara --hadap 90,45,0,-90 --wujud 0,3`. Contoh episode putar 360 derajat: `contoh/putar_tokoh.json`.
