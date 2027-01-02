# Serial: Kai dan negeri yang pecah

- **Kai** orang biasa dari Dlaga, bukan penguasa dan tidak punya unsur. Ahli di kuliner, bisnis, politik, strategi, teknologi untuk memajukan peradaban, dan memecahkan masalah (menggantikan versi lama di Video 2 yang hanya "sedikit-sedikit bisa"), disayang satu kampung. Ayah hebat, ibu anggun dan bijaksana, kakak laki-laki bernama Kyui, cendekiawan yang sangat baik (revisi; Video 2 lama masih memakai "ibu kuat"). Ada yang iri dan memfitnah. Tiga kali jatuh cinta, tiga kali kandas; ia tidak tahu banyak yang menunggunya.
- **Aturan pengenalan**: wilayah dan tokoh tidak muncul tanpa asal-usul. Tokoh penting tampil sebagai siluet dulu (studio: `"siluet":1`, bidikan drone: `"siluet":"jubah"` dan rupa lain di `engine/jelajah/sosok.js`), lalu satu orang dibuka per beberapa video.
- **Siluet per episode**: petarung dari negeri lain (bara, guntur, tirta, wira, malam, salju, kawah, dan yang belum muncul) tetap siluet sepanjang Episode 2. Di Episode 3 hanya **satu** orang yang dibuka, sisanya tetap siluet. Kai, keluarganya, warga Dlaga, orang yang iri, dan tiga perempuan yang disukai Kai tampil biasa karena mereka orang Dlaga. Siluetnya buram, tebal, dan diselimuti aura hitam dengan sorot mata samar. Bentuknya **harus jauh berbeda** dari tokoh aslinya: tidak memakai rambut, baju, topi, atau senjatanya, dan warna matanya sama untuk semua orang. Rupa yang sudah dipakai: bara `jubah`, guntur `raksasa`, tirta `bungkuk`, wira `jangkung`, malam `sayap`, salju `duri`, kawah `ekor`. Pakai rupa yang sama sampai orangnya dibuka.
- **Episode 3 (sudah diputuskan)**: tentara dari semua arah menginginkan Kai karena **dia dianggap ancaman**. Dlaga maju tanpa penguasa, dan kalau negeri lain ikut meniru, para penguasa kehilangan alasan untuk dipatuhi. Malam itu Kai **mengadu domba pasukan**: ia sadar mereka datang dari kubu yang berbeda, lalu membuat mereka saling curiga. Naskahnya belum ditulis, dan petarung yang dibuka diusulkan bersama naskah itu.
- **Tambahan cerita**: Kai dan kakaknya, Kyui, diam-diam mempelajari sejarah kuno dan sama-sama mengkritik pemerintah. Kai ahli berbisnis dan berpolitik. Kyui dokter hewan panggilan di beberapa negara dari 17 wilayah.
- **Pendekar pedang Halilintar**: sepanjang Episode 3 tetap siluet, hanya pedangnya yang terlihat jelas. Wujudnya dibuka di awal Episode 4. Di Episode 3 tidak ada petarung yang dibuka.
- **Cara Kai bertahan**: akal dan medan dulu, bukan kekuatan mendadak.
- **Bentuk awal lawan** (`bentuk`): 0 bayu rimba tirta mira; 1 guntur bara salju liuk baja wira; 2 surya upas kawah gema; 3 malam dalang.
- **Konflik yang sudah ditanam**: Arus menutup sungai sehingga Suluh kekeringan; Tempa menebang hutan Tajuk; tabib Upas dituduh meracuni sumur; warga Panggung digerakkan benang.
- **Nama tokoh** (`engine/nama.js`; id di naskah tidak berubah): guntur Kenshin Kurogane, bara Akira Hayami, salju Setsuna Shirayuki, gema Rin Mizuno, upas Felix Moreau, wira Max Halvard, surya Elena Solene, malam Nora Noir, mira Emma Laurent, kawah Carmen Draven, tirta Levin Wassler, rimba Arno Waldheim, dalang Klara Falkner, baja Gunther Eisenhart, bayu Naira Prahara, liuk Annika Lindner. Sehari-hari cukup nama depan; nama lengkap muncul saat tokoh dibuka dari siluet. Nama wilayah, Kai, dan keluarganya tetap.

Contoh: `contoh/serial_1_asal_usul_dunia.json`, `contoh/serial_2_kai_dari_dlaga.json`, dan Episode 2 versi drone di `contoh/serial_eps2_drone.json` (cara membuatnya di `references/drone.md`). Definisi Kai dan keluarganya yang terbaru untuk disalin ke episode berikutnya ada di `contoh/keluarga_kai.json`.

## Episode 4 (sudah diputuskan)

- Dibuka dengan wujud pendekar Halilintar, **Kenshin Kurogane**. Hanya dia yang dibuka, petarung lain tetap siluet.
- Kenshin menjadi **sekutu yang masih ragu**.
- Fokus **campuran**: teka-teki pembocor dulu, ditutup aksi. Pembocornya **belum dibuka**, hanya diberi petunjuk.
- Ikuti aturan sinematografi di `CLAUDE.md` dan jalankan `scripts/periksa_sinema.mjs --ketat` sebelum render penuh.

## Warna per adegan dan penutup

- Warna per adegan ditulis bersarang: `"gr": {"gr": [terang, jenuh, 1, kuat], "grB": [r, g, b], "grT": [r, g, b]}`. Bila `gr`, `grB`, dan `grT` ditaruh langsung di adegan, nilainya diabaikan tanpa pesan kesalahan. Selalu uji dengan `render.mjs ..._siap.json --still 6,20,...` sebelum menyusun video penuh, sebab cuplikan `drone.mjs --lihat` belum berwarna.
- Penutup: `scripts/penutup.py masuk.mp4 keluar.mp4 --font huruf.ttf --part 7 --fps 60 --pesan "baris satu,|baris dua."`. `--fps` ikut fps videonya; `--pesan` menampilkan kalimat kecil sekitar 3 detik sebelum cerita habis (`--pesan-mulai` untuk mengatur detiknya).

## Episode 8 dan 9 (sudah diputuskan)

- Eps 8 "Satu Gerobak" dibuka dengan pertarungan Kenshin melawan dua pengawal, sekitar 10 detik, dengan teks "Ayahnya mengarang sejarah kota ini?".
- Eps 9: Kai memburu **pembeli halaman**.
- Plot twist (jangan dibuka terlalu cepat): **sejarah yang asli ada di sebuah ruang rahasia**. Sejarah yang dikarang Ayah Kai hanya **pengecoh untuk musuh**.
