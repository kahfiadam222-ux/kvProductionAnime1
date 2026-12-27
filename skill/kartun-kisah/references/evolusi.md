# Evolusi 3: busana, roh, dan aura

Bentuk 3 setiap tokoh punya konsep busana sendiri, bukan versi bentuk 2 yang ditambah sisik atau sayap. Baca ini sebelum mengubah rupa bentuk 3 atau membuat season baru.

## Tempat mengubah

| Mau mengubah | Berkas |
|---|---|
| Data bentuk: warna, senjata, roh, aura | `engine/bentuk.js` (`WUJUD[id].k3`) |
| Konsep busana tiap tokoh | `engine/konsep.js` |
| Lapisan bahan (es, batu, magma, sisik, bulu, kaca) | `engine/puncak.js`; mendaftarkan `puncak_<id>` |
| Kepingan 3D yang ikut gerak kain | `engine/keping.js` |
| Haori rune dan palu Max | `engine/haori.js`, `engine/palurune.js` |
| Senjata bentuk 2 dan 3 | `engine/senjataEvo.js` (`rupa`) |
| Roh | `engine/roh2.js`, `engine/agung.js`, `engine/rohair.js`; alat pahatnya di `engine/roh.js` |
| Perlengkapan punggung (gudang senjata, lengan akar) | `engine/agung.js` |
| Aura | `engine/auraUnsur.js` (`UNSUR`: ramuan tiap kekuatan) |

## Roh dan peleburan

`hewan` di `WUJUD` memanggil roh. Siluet tiap roh sengaja dibuat berjauhan; dua roh yang hanya beda warna atau jenis kucingnya terbaca sebagai roh yang sama.

| Tokoh | `hewan` | Kelas | Wujud |
|---|---|---|---|
| guntur (Kenshin) | `naga` | `RohNaga` (`roh2.js`) | satu naga petir panjang, melingkar dari tanah sampai di atas kepala |
| bayu (Naira) | `angin` | `RohAngin` (`roh2.js`) | satu roh angin kecil di bahu, ekornya pusaran angin |
| mira (Emma) | `kaca` | `KawananKaca` (`roh2.js`) | lima kucing kristal bersegi yang berlari mengitarinya |
| upas (Felix) | `ular` | `SarangUlar` (`agung.js`) | 16 ular kecil: enam berdiri di tanah, lima mengitari badan, lima dari balik bahu |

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
