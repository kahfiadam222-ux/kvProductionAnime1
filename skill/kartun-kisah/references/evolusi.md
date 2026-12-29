# Evolusi 2 dan 3: busana, roh, dan aura

Bentuk 3 setiap tokoh punya konsep busana sendiri, bukan versi bentuk 2 yang ditambah sisik atau sayap. Baca ini sebelum mengubah rupa bentuk 3 atau membuat season baru.

## Tempat mengubah

| Mau mengubah | Berkas |
|---|---|
| Data bentuk: warna, senjata, roh, aura | `engine/bentuk.js` (`WUJUD[id].k3`) |
| Palet, rambut, dan jubah khusus bentuk 2 | `engine/evo2.js` (`K2B`) |
| Bangunan 3D bentuk 2 | `engine/naik.js`; mendaftarkan `naik_<id>` |
| Konsep busana bentuk 3 | `engine/konsep.js` |
| Lapisan bahan (es, batu, magma, sisik, bulu, kaca) | `engine/puncak.js`; mendaftarkan `puncak_<id>` |
| Kepingan 3D yang ikut gerak kain | `engine/keping.js` |
| Haori rune dan palu Max | `engine/haori.js`, `engine/palurune.js` |
| Senjata bentuk 2 dan 3 | `engine/senjataEvo.js` (`rupa`) |
| Roh | `engine/roh2.js`, `engine/agung.js`, `engine/rohair.js`; alat pahatnya di `engine/roh.js` |
| Perlengkapan punggung (gudang senjata, lengan akar) | `engine/agung.js` |
| Aura | `engine/auraUnsur.js` (`UNSUR`: ramuan tiap kekuatan) |

## Konsep bentuk 2

Bentuk 2 memakai baju dasar yang sama, lalu mendapat satu bangunan 3D besar yang mengubah siluetnya. `K2B` hanya berlaku di bentuk 2, jadi mengubahnya tidak menyentuh bentuk 3.

| Tokoh | Konsep | Benda utama |
|---|---|---|
| Kenshin (guntur) | penabuh badai | tujuh genderang petir melengkung di punggung, pelindung bahu susun |
| Akira (bara) | petarung tungku | sarung tangan besi panggangan, rantai dada, kain sabuk terbakar |
| Naira (bayu) | penunggang badai | kerah bulu, tali kulit silang, dua gelang angin di pinggang |
| Max (wira) | pandai besi gunung | landasan di bahu, rantai jangkar, kerah bulu coklat |
| Levin (tirta) | penjaga palung | bahu cangkang, karang bercabang, mutiara berlapis |
| Carmen (kawah) | kaca gunung | bongkah obsidian di bahu, rok bilah kaca hitam |
| Arno (rimba) | penjaga tajuk | mantel satu bahu dari daun raksasa, lentera biji |
| Felix (upas) | ahli racun | selempang botol ramuan menyala, taring di kerah |
| Emma (mira) | tirai cermin | jubah pendek dari bilah cermin bergantung |
| Nora (malam) | gerhana | cincin gerhana berkorona, fase bulan tergantung |
| Annika (liuk) | simpul raksasa | pita obi sebesar badan berekor lonceng |
| Gunther (baja) | juara besi | sabuk juara bermedali, satu bahu berpaku |
| Setsuna (salju) | roda salju | bunga salju raksasa di punggung, kerah bulu kutub |
| Elena (surya) | ksatria pemanah | pelat dada matahari, tabung panah cahaya, daun emas |
| Klara (dalang) | ratu teater | tirai beludru berumbai, kayu pengendali melayang |
| Rin (gema) | banyak wajah | tujuh topeng lawan melayang mengitarinya |

Benda yang rebah mendatar terlihat tipis dari kamera. Kerah bulu, daun, dan kepingan harus menjuntai (`rotation.x` sekitar 2.3 sampai 2.5), dan benda punggung harus lebih lebar dari kepala serta topi supaya terbaca.

## Roh dan peleburan

`hewan` di `WUJUD` memanggil roh. Siluet tiap roh sengaja dibuat berjauhan; dua roh yang hanya beda warna atau jenis kucingnya terbaca sebagai roh yang sama.

| Tokoh | `hewan` | Kelas | Wujud |
|---|---|---|---|
| guntur (Kenshin) | `naga` | `RohNaga` (`roh2.js`) | satu naga petir panjang, melingkar dari tanah sampai di atas kepala |
| bayu (Naira) | `angin` | `RohAngin` (`roh2.js`) | satu roh angin kecil di bahu, ekornya pusaran angin |
| mira (Emma) | `kaca` | `KawananKaca` (`roh2.js`) | lima kucing kristal bersegi yang berlari mengitarinya |
| upas (Felix) | `ular` | `SarangUlar` (`agung.js`) | 16 ular kecil: enam berdiri di tanah, lima mengitari badan, lima dari balik bahu |

### Arwah yang ikut bertarung
Pada bentuk 3, roh lepas dari badan setelah serangan terakhir, lenyap dan muncul di beberapa titik, menghantam lawan dari sisi seberang, lalu pulang. Selama ia pergi, roh di badan memudar (`rohTinggal` di `engine/dampak.js`). Gambarnya di `engine/efek3d_arwah.js`, pemetaannya `ROH_PETARUNG`.

| Tokoh | `roh` | Cara menyerang |
|---|---|---|
| guntur | `naga` | satu naga petir 7 m, berkelip dua kali, melingkar lewat atas |
| tirta | `air` | naga air membias dan berbuih, mengalir tanpa berkelip |
| bayu | `angin` | tiga roh angin berpusar, berkelip sekali |
| mira | `kucing` | empat kucing kaca melompat dari kiri dan kanan, berkelip tiga kali |
| upas | `ular` | enam ular bersisik menjalar dari segala sisi |

`"arwah": false` pada `lakon` atau pada satu serangan mematikannya; `arwahTunda` menggeser saat hantamnya (bawaan .34 detik sesudah pukulan pemiliknya).

`baur` membuat badan melebur dengan unsurnya: `api` (bara), `es` (salju), `bayang` (malam). Tirta memakai roh naga air (`rohair.js`) dan sayap naga air.

`punggung3` memasang perlengkapan 3D besar dari `agung.js`:

- `gudang` (gema, Rin): sembilan senjata tokoh lain melayang membentuk kipas di belakangnya, masing-masing memancarkan unsur pemilik aslinya. Daftarnya `KOLEKSI`; menambah satu senjata cukup satu baris. `nyala` membuat senjatanya maju dan pancarannya menguat.
- `akar` (rimba, Arno): enam lengan kayu beruas berujung bilah daun, dipadu zirah gelap berurat cahaya.

`melayang: 26` di `WUJUD.gema` mengangkat Rin 26 cm di bentuk 3; bayangan dan lingkar bunyi tetap di tanah. Di pose, `melayang` (0-1) mengatur naiknya.

Di pose, `hewan` dan `baur` (0-1) mengatur kemunculannya, `nyala` (0-1) kekuatan auranya, `aura: 0` mematikannya.

## Aura

Aura adalah unsur kekuatannya sendiri, bukan asap berwarna. Dua tokoh tidak boleh berbagi wujud aura; kalau hanya warnanya yang beda, auranya belum selesai.

| Kekuatan | Wujud aura |
|---|---|
| petir | sambaran bercabang dari badan ke tanah, retak listrik di tanah |
| api | lidah api dari sisi dan balik badan, bara terbang |
| magma | batu retak berisi lahar melayang, api rendah di kaki, tanah merekah |
| es | kristal mengorbit, duri es tumbuh dari tanah, serpih salju |
| air | lilitan air berpilin, butir air, riak di tanah |
| angin | pita angin berputar cepat, daun terseret |
| tanah / `tanahNyala` | batu mengorbit; evolusi Max: batu menyala dan lingkar rune |
| alam | sulur berdaun tumbuh melilit, daun gugur, kunang-kunang |
| gelap | sulur bayangan hitam bertepi ungu dari genangan gelap |
| racun | cairan kental berpilin, gelembung, genangan |
| cermin | pecahan kaca mengorbit, pantulan sinar |
| cahaya / `emas` | sinar dari balik badan, bulu cahaya, lingkar di tanah |
| manipulasi | benang (`auraBenang.js`) dan pita merah bertepi emas |
| lentur / `mekar` | pita sutra dan kelopak |
| meniru / `gaung` | gelombang bunyi melingkar dan melebar |
| kuat | semburan tenaga merah, kerikil terangkat, gelombang tekanan |

Bahannya ada empat, dan ramuan baru cukup menyusunnya di `UNSUR`:

- `Pita`: lembar tipis yang selalu menghadap kamera, rupanya menurut `RAGAM` (angin, air, racun, bayang, sutra, tenaga, sinar, petir, gaung).
- `Tapak`: jejak kekuatan di tanah.
- `Melayang`: benda padat berinstans (batu, kristal, kaca, gelembung, bulu).
- `Kepul(n, 'api')` dan `Daun` dari `asap.js`: api dan daun.

Aturan yang membuatnya tetap terbaca:

- Bagian yang lewat di depan badan menipis (`tipis`), dan benda di depan badan mengecil. Busana dan wajah harus tetap terlihat.
- `nyala` mengatur jumlah dan kekuatan; bentuk 2 dan 3 menambah ukurannya (`kb`). Aura hanya ada di evolusi 2 dan 3; wujud awal dan evolusi 1 cukup unsur sesaat waktu menyerang (`tampilan-laga.md`).
- Aura memudar sebelum batas atas gambar tokoh (`at`). Kalau membuat aura lebih tinggi, jaga batas itu supaya tidak terpotong lurus.
- Semua letak adalah fungsi waktu, jadi frame boleh dirender acak dan paralel.
- Nomor ragam yang dikirim ke shader harus dibulatkan di dalam shader (`floor(q.y + .5)`).

## Memeriksa

0. Tanpa melihat warna, unsur auranya masih bisa ditebak.
1. Busana, wajah, dan senjata terbaca dari jarak badan penuh saat `nyala` 1.
2. Siluetnya beda dari bentuk 2 dan dari tokoh lain.
3. Lihat dari depan, serong, dan belakang: `node scripts/render.mjs --putar folder --id bara --hadap 90,45,-90 --wujud 2,3`.
