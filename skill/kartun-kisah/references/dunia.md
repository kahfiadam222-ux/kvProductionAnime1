# Dunia: 17 wilayah, warga, dan peta

Dulu satu negeri, lalu pecah menjadi 16 wilayah berunsur dan Dlaga yang tidak kebagian kekuatan. Tiap wilayah punya arsitektur, pola jalan, penduduk, dan pekerjaan sendiri.

| Wilayah | Tokoh | Jiwa | | Wilayah | Tokoh | Jiwa |
|---|---|---|---|---|---|---|
| suluh | bara | 436 ribu | | kawah | kawah | 2,3 juta |
| arus | tirta | 781 ribu | | kaca | mira | 536 ribu |
| halilintar | guntur | 570 ribu | | upas* | upas | 802 ribu |
| layang* | bayu | 1,6 juta | | tempa | baja | 2,1 juta |
| basal | wira | 720 ribu | | pita* | liuk | 1,2 juta |
| beku | salju | 495 ribu | | panggung | dalang | 2,2 juta |
| zenit | surya | 2,9 juta | | gema* | gema | 1,3 juta |
| gerhana | malam | 883 ribu | | dlaga | kai | 2,7 juta |
| tajuk* | rimba | 1,2 juta | | | | |

\* hidup tanpa penguasa. Angka penduduk (300 ribu - 3 juta, diacak) ada di `engine/dunia/penduduk.js`; luas kota mengikuti angka itu.

## Latar adegan (gaya sinema)

- `"latar":"dunia:suluh"` jalan kota setinggi mata. Lokasi tambahan Dlaga: `dlaga_rumah dlaga_sawah dlaga_senja dlaga_merah`.
- `"latar":"dunia:suluh/tinggi"` kota sampai cakrawala. Kamera memakai `"ikutNaik":1`.
- `"latar":"film:buka/216"` negeri retak dan pecah; `film:lintas/48` melintasi kepulauan; `film:dlaga/96` turun ke Dlaga. `mulaiFilm` = mulai dari detik ke berapa.

Gambar dipanggang otomatis oleh `buat.py` saat pertama dipakai (1-2 menit per wilayah, film sekitar 5-10 menit) lalu tersimpan di `~/.cache/kartun-kisah/dunia`. Memanggang sendiri: `node scripts/dunia.mjs --pelat suluh,arus`. Jangan lebih dari dua proses sekaligus di RAM 16 GB. Gambar panorama jadi: `node scripts/dunia.mjs --foto folder [--wilayah a,b] [--ukuran 1920x1080]`.

Teknik yang dipakai: noise displacement, procedural modeling, instanced foliage, material PBR, bayangan lembut, flow map, awan volumetrik, cahaya langit, boids, dan color grading.

## Warga

`"warga":[{"kerja":"tempa","x":0.4,"z":-1.2,"arah":-1}]`; z negatif = lebih jauh. Tanpa `warga`, adegan diisi warga bawaan wilayahnya; `"wargaBawaan":0` mengosongkan.

- **kerja**: `aduk angkat asah bagi beli beliung bunga cangkul dagang dayung diam gagah gerabah gergaji gerobak gitar gosok jala jalan jemur lambai lari latih layangan lentera ngobrol pahat pancing panen panggul pikul pintuAir protes rangkul sabit sapu sedih senyum siasat sumur tari tarikBenang tebang tegak tempa tenun tiup tolak tonton tuduh wayang`
- **ubahan**: `hadap` (derajat atau [[detik, derajat]]), `tokoh` (id di `tokoh` episode atau petarung), `bawa` 1 = petarung membawa senjatanya, `siluet` 1, `laju`, `mulai`/`sampai` (detik), `kotak` [x,y,lebar] atau `sempit` 1 kalau kotaknya menutupi orang di sebelah.
- **suasana**: `senja` `malam` `merah` 0-1, `fokus` (jarak tajam), `burung`, `lokasi` ["Nama","keterangan"], `lokasiLanjut` (teks sudah tampil sejak adegan sebelumnya).

Orang bekerja lebih meyakinkan daripada orang berdiri. Isi tiap adegan dengan satu pekerjaan di depan yang mendukung kalimatnya dan dua tiga pekerjaan lain di belakang.
