# Gaya sinema: pertarungan unsur

Isi: 1 Arah gaya, 2 Episode paling pendek, 3 Duel, 4 Adegan bebas, 5 Kamera, 6 Daftar nama, 7 Tokoh baru, 8 Unsur atau benturan baru, 9 Pemeriksaan

Petarungnya kartun stick tabung yang digambar per frame. Unsurnya simulasi fluida sungguhan (api, air, asap, lava) yang diwarnai dengan palet anime. Cahaya unsur mengenai tokoh, lantai basah, dan latar, sehingga keduanya terasa satu dunia.

## 1. Arah gaya

Ini hasil beberapa putaran koreksi pengguna. Pegang semuanya, karena tiap butir pernah dikeluhkan ketika dilanggar.

- Tokoh stick tabung, bukan chibi. Wajah tegas dan bergaris agak tipis, tidak imut.
- Unsur bergerak seperti aslinya dan warnanya mencolok tapi matang: gelap di dasar, satu warna utama, hampir putih hanya di inti. Bukan pelangi.
- Setiap benturan punya akibat yang terlihat: air menjadi uap di atas api, akar terbakar kena lava, cermin pecah dan ikut terbawa racun.
- Tanpa spanduk nama jurus, lingkaran sihir warna-warni, atau teks raksasa. Subtitle kecil saja.
- Senjata dan tokoh orisinal. Jangan meniru tokoh, pedang, seragam, atau lambang dari anime yang ada, walaupun pengguna menyebut judulnya sebagai acuan. Ambil semangatnya: pose, ritme, ukuran senjata.

## 2. Episode paling pendek

```json
{"gaya":"sinema","nama":"api_lawan_air","watermark":"NAMA KANAL","vo":{"suara":"M5","tempo":1.0},
 "naskah":[{"id":"a","teks":"Api membakar. Air memadamkannya."}],
 "durasi":"@a.akhir+3.2",
 "adegan":[{"duel":"api_air","baris":"a"}]}
```

Jalankan `python3 scripts/buat.py episode.json --out hasil --cek`, buka `lembar_cek.png`, lalu render tanpa `--cek`. Contoh lengkap 46 detik dengan semua unsur: `contoh/enam_belas_pendekar.json`.

Bawaan gaya ini: 24 fps, 1080x1920, `musik` {"gaya":"sinema","bpm":88,"fase":[[detik,kuat 0-1],...]}, `musikDb` -17, `sfxDb` -8. Aturan naskah, suara, jangkar waktu `"@id"`, dan subtitle sama dengan `format-episode.md`.

## 3. Duel

`{"duel":"<nama>","baris":"<id naskah>"}` menjadi tiga adegan: serangan kiri pada kalimat pertama, serangan kanan pada kalimat kedua, lalu benturan sesudah kalimat itu. Jadi tulis barisnya **dua kalimat pendek**, dipisah titik: "Petir menyambar. Angin sudah berpindah." Hening antarbaris diatur otomatis supaya benturan tampil utuh.

| duel | kiri lawan kanan | akibat benturan |
|---|---|---|
| `api_air` | Bara, golok / Tirta, trisula | air pecah menjadi butiran, api padam, uap mengepul |
| `petir_angin` | Guntur, katana / Bayu, kipas | petir terseret ke dalam pusaran |
| `tanah_es` | Wira, palu / Salju, tombak | batu dan kristal beradu lalu hancur |
| `cahaya_gelap` | Surya, busur / Malam, sabit | panah cahaya tertelan, lalu meledak dari dalam |
| `alam_magma` | Rimba, tongkat / Kawah, kapak | akar terbakar dan hanyut di lava |
| `cermin_racun` | Mira, rapier / Upas, keris | cermin retak, pecah, serpihannya ikut arus |
| `kuat_lentur` | Baja, tinju / Liuk, cambuk | pukulan dibelokkan pita |

Pilihan: `kiri`, `kanan` (ganti petarung), `latar`, `udara`, `pembuka` 0 (langsung benturan), `lama` (detik benturan), `impak` 0-1 (satu frame tinta hitam putih saat puncak; paling banyak satu atau dua kali per video), `kamera`.

Hanya tujuh pasangan ini yang benturannya disimulasikan. Pasangan lain, misalnya api lawan es, butuh resep baru (bagian 8). Katakan itu terus terang; jangan menumpuk dua klip lalu menyebutnya benturan.

## 4. Adegan bebas

Dipakai untuk pembuka, close-up, montase, dan penutup. Angka waktu = detik sejak adegan mulai.

```json
{"mulai":"@i-0.1","latar":"hampa","udara":"debu",
 "tokoh":[{"id":"dalang","x":0,"kunci":[[0,"tenang"],[0.6,"rapal","cepat",{"th":1.3}]],"nyala":[[0,0.3],[0.8,1]]}],
 "klip":{"nama":"pusaran","t":0.4,"y":0.1,"skala":1.05,"depan":0.4},
 "kamera":[{"t":0,"x":0,"y":1.5,"lebar":2.0},{"t":0.5,"x":0,"y":1.55,"lebar":3.6,"gerak":"cepat"}],
 "sfx":[{"t":0.4,"n":"wus","g":0.7}],"hentak":[0.4]}
```

**tokoh**: `id`, `x`, `y`, `skala`, `arah` (1 menghadap kanan, -1 kiri), `hadap` dan `toleh` (derajat atau [[detik, derajat]], lihat `tokoh3d.md`), `kunci` [[detik, pose, gerak, ubahan]], `nyala` [[detik, 0-1]] untuk mata dan senjata, `angin`, `siluet` 1 (gelap sampai `sibak`), `tiru` ["#warna","#warna"] untuk Gema, `boneka` (digantung benang Dalang). Pindah tempat: `dari` [mulai, selesai], `xKe`, `yKe`, `gerakX`. Atau `koreo` "kiri"/"kanan" bersama `"koreo":"<duel>"` di adegan untuk memakai gerakan duel.
Lari, tarung, pedang, panjat, dan tangan dari dekat: `rangkai`, `jx`, `jejak`, 80 pose, lihat `gerak.md`.
Ubahan pose: gerak `lembut` atau `cepat`; `hx hy` pinggul, `cd` condong, `kl kr` kaki, `tl tr` tangan [cm dari titik pijak], `th` sudut senjata, `sl sr` arah tekuk siku, `kp` tunduk, `alis`, `mata`, `mulut`.

**klip**: `nama`, `t`, `x`, `y`, `skala`, `balik`, `laju`, `mulai` (frame awal), `warna`/`warna2` (pinjam palet unsur lain), `depan` 0-1 (seberapa banyak menutupi tokoh), `cahaya`, `terang`. Satu klip per adegan. Serangan unsur kiri (api, petir, tanah, cahaya, alam, cermin, kuat) bergerak ke kanan, unsur kanan (air, angin, es, gelap, magma, racun, lentur) ke kiri; `balik` 1 membaliknya. Tangan penyerang ada 1,28 m dari pusat klip, setinggi 1,12 m.

**lain**: `benda`, `sfx`, `hentak` (ketukan musik), `guncang` [[detik, kuat]], `kilasan` [[detik, kuat, lama]] kilat langit, `sibak` detik siluet terbuka, `cahaya` [{t,lama,unsur,x,y,kuat}], `cahayaTetap` {unsur,x,y,kuat}, `puncak` detik gelombang kejut, `kilas`, `impak`, `masuk`/`keluar` detik memudar dari/ke hitam, `redup`, `bunyi` (paket bunyi klip lain), `tanpaBunyi`.

## 5. Kamera

`x`, `y` titik tengah layar, `lebar` lebar layar dalam meter (tinggi layar = 1,78 kali), `miring`, `kabur`, `gerak`: `halus`, `cepat`, `lurus`, `masuk`.

| Gambar | lebar | y |
|---|---|---|
| Benturan dua petarung | 4.0-4.7 | 1.4-1.6 |
| Satu petarung dan serangannya | 2.2-2.6 | 1.1-1.4 |
| Dada ke atas | 1.1-1.4 | 1.45-1.55 |
| Mata | 0.55-0.8 | 1.55-1.6 |

Subtitle ada di 77,5% tinggi layar, jadi kaki boleh di belakangnya tetapi wajah jangan.

## 6. Daftar nama

- **tokoh**: `bara tirta guntur bayu wira salju surya malam rimba kawah mira upas baja liuk dalang gema`. Dalang (kawi berbenang) mengendalikan, Gema (pedang cermin, dua warna mata) meniru.
- **pose**: `tenang diam siaga ancang tebas angkat hantam tinggi tusuk tarik rapal pukul ancangPukul tahan terhuyung berlutut tunduk`
- **latar**: `gerbang badai puncak gerhana rimba balairung gelanggang hampa`, 17 wilayah dunia (`dunia:suluh` dan seterusnya) dan film peta: lihat `dunia.md`
- **udara**: `bersih debu bara hujan salju daun abu spora`
- **klip**: tujuh nama duel, tiap unsurnya sendiri (`api air petir angin tanah es cahaya gelap alam magma racun kuat lentur`), dan `pusaran` (untuk Dalang dan Gema; `"warna":"meniru"` membuatnya perak)
- **benda**: `batu kristal akar cermin panel pita pukulan sinar kilat` (pasangan klipnya, waktunya mengikuti klip), `percik` {t,x,y,warna,n,laju,sudut}, `benang` {t,dari}, `tiruan` {daftar,x,y,t,jeda,jari,lama} kipas senjata bayangan, `tangga` {n,h,lebar,y} undakan untuk foto bersama
- **sfx**: `wus bilah tarik dentam ledak api air desis guntur setrum angin batu beku kaca suci hampa akar lava gelembung tonjok lentur` ditambah semua di format-episode.md. Bunyi klip sudah otomatis.
- **Rekaman bunyi pengguna**: `aset/sfx/<nama>_1.wav`, `_2.wav`, ... (WAV 16 bit 44,1 kHz) otomatis menggantikan bunyi buatan bernama sama dan dipakai bergiliran. Utamakan nama yang ada di folder itu: `hantam_berat hantam hantam_ringan dentam ledak tonjok kilatan bilah sabet denting desing desing_berat wus angin hisap kibas tapak langkah mendarat duk gesekan batu gemuruh guntur api hampa`. Untuk menambah atau mengganti bunyi, cukup taruh berkasnya; awal hantaman harus tepat di awal berkas supaya jatuh pas di benturan. Satu hantaman yang mantap terdiri dari empat lapis: retakan tajam (di atas 900 Hz, sekitar 20 ms), badan (130-2600 Hz), bass (di bawah 170 Hz), dan ekor. Jangan mengandalkan bass saja karena speaker HP hampir tidak membunyikannya.
- **`mantap: 1`** pada episode (0,8 untuk cerita ber-VO): musik menyingkir sesaat di tiap hantaman, gema lebih kering, dan volume akhir memakai penguatan tetap + pembatas puncak sehingga pukulan tidak ikut ditekan. Pasangkan dengan `sfxDb` -1 untuk laga dan -5 untuk cerita ber-VO. Pakai untuk semua video baru.

## 7. Tokoh baru

Tulis di `tokoh` tingkat atas episode, atau tambahkan ke `TOKOH` di `engine/petarung.js` kalau dipakai terus:

```json
"tokoh":{"arang":{"nama":"Arang","unsur":"api","senjata":"kapak","mata":"#ff8a3a",
  "rambut":{"gaya":"cepak","w":"#1c1a20","t":"#4a4450"},
  "badan":{"jenis":"zirah","w":"#2b2730","w2":"#b0542a","w3":"#17141b"},
  "jubah":{"w":"#2b2730","d":"#7a2a18","n":5,"p":92,"robek":1}}}
```

- rambut `jabrik acak cepak belakang kuncir samping poni panjang bob sanggul gundul`; badan `mantel silang rompi zirah jubah batik perban`; topi `caping tudung`
- senjata `golok trisula katana kipas palu tombak busur sabit tongkat kapak rapier keris tinju cambuk benang cermin`
- tambahan: `ekor`, `jubah`, `syal` (kain bergerak: `w` luar, `d` dalam, `n` ruas, `p` panjang cm), `bulu`, `jenggot`, `luka`, `topeng`, `ikat`, `cewek`, `besar`

## 8. Unsur atau benturan baru

Klip dibuat dengan `scripts/unsur.sh <folder> <resep>` (butuh g++, sekitar 1-2 menit per klip di 4 inti). Pratinjau cepat: `DX=.0062 PX=640 SUB=6 bash scripts/unsur.sh /tmp/uji <resep>`.

1. **Resep** di `scripts/unsur/resep.hpp`: satu fungsi plus baris `Daftar`. Salin resep yang paling mirip. Saluran klip: T panas atau cahaya, A dan B dua macam asap, cairan opsional. `gasBilah` dan `cairBilah` menumpahkan unsur mengikuti tebasan yang sama dengan tangan tokoh; `embus` untuk asap, kabut, atau bayangan yang terus keluar; `ledak`, `pusaran`, `halang`, `padamkan` untuk akibatnya.
2. **Palet** di `engine/unsur.js`: `WARNA` (gelap ke terang; angka sesudah warna = kekuatan pancar) dan `KLIP` (saluran mana memakai palet apa, `timbul` di bawah 1 untuk unsur tembus pandang).
3. **Gerak dan kamera** di `engine/koreo.js`, `puncak` = detik benturan.
4. **Bunyi dan makro** di `scripts/sinema.py`: `BUNYI`, `DUEL`, `LAMA`.

Yang membuat hasilnya terlihat asli: gerak ditentukan hukum fisika, bukan digambar, dan tepinya tidak seragam (`liar`, `kacau`). Cacat yang sering muncul dan obatnya:
- Pola bergerigi seperti bulu atau sisir: langkah simulasi terlalu kasar untuk gerak secepat itu. Isi `rapatSampai` dengan detik berakhirnya gerak cepat.
- Cincin-cincin halus di dalam ledakan debu: debunya ditumpahkan ulang tiap langkah. Pakai `sekali = 1`.
- Pita datar berujung tumpul: sumbernya diam di satu titik. Ganti dengan `embus`, yang berpindah tempat dan menipis di kedua ujungnya.

Periksa frame tunggal pada ukuran penuh, bukan hanya lembar kecil; ketiga cacat ini baru kelihatan dari dekat.

## 9. Pemeriksaan

Pada lembar cek, lalu pada MP4 jadi:
- Kedua petarung utuh di layar saat benturan; wajah tidak tertutup senjata atau unsur.
- Benturan terlihat sampai akibatnya, tidak terpotong adegan berikutnya. Kalau terpotong, naikkan `lama`.
- Kilat terang layar penuh tidak lebih dari tiga kali per detik, demi penonton yang peka cahaya.
- Suara narasi AI: tulis keterangannya di caption (lihat Lisensi di SKILL.md).
