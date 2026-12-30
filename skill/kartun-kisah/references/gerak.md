# Gerak dan tangan

Baca ini saat tokoh sinema harus berlari, melompat, bertarung, memakai pedang, memanjat, atau saat tangannya terlihat dekat. Contoh lengkap: `contoh/latihan_gerak.json`.

Isi: rangkaian siap pakai, pose, bentuk tangan, jalur gerak, membuat rangkaian baru, supaya tidak kaku, cara memeriksa.

## Rangkaian siap pakai

Tulis di tokoh dalam adegan. Badan, tangan, dan benda latihan sudah ikut.

```json
{"id": "kai", "x": 0, "arah": 1, "rangkai": "tarung", "hadap": [[0, 46], [3, 34], [5.4, 60]], "toleh": 0}
```

| `rangkai` | Isi | Panjang |
|---|---|---|
| `lari` | siklus berulang, dua langkah per 0,64 detik | bebas |
| `kata_pedang` | rangkaian tebas dua tangan, berputar, menutup | 9 dtk |
| `tarung` | jab, silang, kait, dua tendangan | 5,7 dtk |
| `lompati` | lari, naik kotak, melayang, mendarat | 3,5 dtk |
| `palang` | bergantung, mengayun, melepas | 3,8 dtk |
| `mengendap` | merunduk lalu melesat | 3,3 dtk |
| `jatuh` | terpental, berguling, bangkit | 6 dtk |
| `sihir` | kumpulkan, angkat, lepaskan tenaga | 3,6 dtk |
| `jari` | lentur jari satu per satu | 5,4 dtk |

Pilihan tokoh lain:

- `lajuRangkai` (1 = asli), `mulaiRangkai` (detik mulai).
- `jx`: `[[t, x], ...]` memindahkan tokoh (meter). Untuk `lari`, lajunya 2,987 m/dtk supaya telapak tidak meluncur. Tetap di x -3 sampai 4 karena pelat latar habis di sekitar 5 meter.
- `senjata`: ganti senjata untuk adegan ini, `null` untuk tangan kosong. `bokken` = pedang kayu.
- `jejak`: 1 menampilkan jejak ayunan bilah.
- `hadap` di adegan mengalahkan hadap bawaan pose. Putaran penuh ditulis menerus, misalnya 30 lalu 384.

## 80 pose

Nama pose dipakai di `pose` seperti pose lain: `R-01`..`R-10` lari, `J` lompat, `C` tarung, `W` pedang, `V` panjat, `H` mengendap, `M` tenaga, `F` jatuh. Pose `V` membawa bendanya sendiri (`bekal`: `kotak`, `dinding`, `tiang`, `palang`); pose `M` membawa bola tenaga (`sihir`: ukuran).

## Bentuk tangan

Lima jari beruas. `jl` tangan kiri, `jr` tangan kanan, di dalam pose:

`lemas siap kepal genggam jangkau panggil buka tadah cakar tawar mangkuk tumpu ulur tunjuk lambai kembang raih segel`

Senjata dua tangan (`DUA_TANGAN` di `engine/tangan3d.js`) otomatis menarik tangan kiri ke gagang jika pose memakai `dua: 1`.

## Jalur gerak

`[[waktu, pose, jenis], ...]`. Jenis menentukan cara tiba di pose itu:

- `lembut` (bawaan): mengalir melewati pose tanpa berhenti; hanya berhenti jika arahnya berbalik.
- `cepat`: menghentak lalu berhenti. Untuk tebasan dan pukulan.
- `pantul`: lewat sedikit lalu kembali. Untuk kuda-kuda.
- `naik` dan `turun`: melawan dan mengikuti gravitasi. Untuk lompatan.
- `lurus`: laju tetap.

## Membuat rangkaian baru

Tambahkan ke `RANGKAI` di `engine/gerak80.js`; `di('C-04', geserX, {perubahan})` mengambil pose lalu menggesernya. Kunci pose dalam cm: `hx hy` pinggul, `cd` condong, `pd` puntir dada, `mr` miring, `lk` lengkung punggung, `kp` tunduk kepala, `kl kr` kaki, `tl tr` tangan, `zl zr` tangan ke samping, `bkl bkr` lutut membuka, `zkl zkr` jarak telapak, `ay` tinggi dari tanah.

## Supaya tidak kaku

Mesin sudah membuat pinggul bergerak lebih dulu, kepala dan tangan bebas tertinggal, tangan melengkung mengitari bahu, dan telapak terangkat saat berpindah. Yang tetap harus dirancang:

1. **Ancang-ancang** 0,15 sampai 0,35 detik ke arah berlawanan sebelum hentakan. Tanpa ini tebasan tidak berbobot.
2. **Susulan** sesudah kena: satu pose lewat sasaran, baru kembali.
3. **Badan memutar.** Beri `pd` berlawanan antara ancang-ancang dan hentakan. Tangan saja yang bergerak terbaca seperti boneka.
4. **Telapak tetap di tempat** selama menapak; saat `hx` pindah, sesuaikan `kl`/`kr`.
5. **Irama tidak rata.** Campur jeda panjang dan gerak pendek.

## Memeriksa

```bash
node scripts/render.mjs --putar o --id kaip --pose C-04,W-07 --hadap ikut --tokoh contoh/latihan_gerak.json   # hadap bawaan pose
node scripts/render.mjs --putar o --id kai --pose tangan --hadap 0,-35 --skala 9 --tokoh contoh/latihan_gerak.json   # semua bentuk tangan
```

`--tokoh` menunjuk naskah yang memuat tokoh buatan sendiri (Kai ada di naskah, bukan di mesin); petarung bawaan tidak membutuhkannya.

Satu gambar tidak menunjukkan kaku atau tidaknya. Lihat 6 sampai 8 frame berjarak 0,05 sampai 0,1 detik di sekitar hentakan, dan cari telapak meluncur, siku terbalik, kain menembus wajah, serta kaki terpotong di tanah.

## Akting lincah (engine/akting.js)

Untuk tokoh dan warga di adegan cerita. Satu pose berulang sepanjang adegan terlihat lamban; tulis pose kunci yang mengikuti kata di naskah.

```json
{"kerja":"tegak","tokoh":"kai","x":0,"z":0.3,
 "laku":[[0,"karung"],[0.98,"karungAyun","cepat"],[1.26,"lempar","cepat"],[1.55,"lempar"],[1.85,"tunjuk","cepat"]],
 "pindah":[[0,-1.2],[0.8,0,"lurus"]],
 "barang":[{"jenis":"karung","sampai":1.24},{"jenis":"karung","dari":1.24,"terbang":[1.24,1.66,150,98]}]}
```

- `laku` [[detik, pose, gerak, ubahan]]. Pola yang hidup: pose, ancang-ancang singkat, `cepat` (0,14-0,25 dtk) ke pose berikutnya, tahan 0,3-0,6 dtk. Ulangi nama pose untuk menahan.
- `pindah` [[detik, meter dari x, gerak]]: langkah kaki dihitung dari jarak tempuh, jadi telapak tidak meluncur; di atas kira-kira 1,8 m/dtk otomatis berlari. `lompat` tinggi dalam meter, `putar` salto dalam radian, `hadap` jalur derajat (70 ke atas menghadap penonton).
- `barang`: `karung gulungan bunga`, selalu menempel di tangan; `terbang` [awal, akhir, dx, dy] cm untuk melempar. Penerima mulai memegang (`dari`) saat lemparan tiba.
- `alat`: misalnya `w_palu` dengan pose `paluAtas` dan `paluKena`.
- Kamera ikut mendorong dengan `"gerak":"cepat"` tepat saat pose menghentak.
- Pada episode, `lincah: 1` mempercepat gerak kerja warga. Sertakan `kaburGerak: 1` dan `lebur: 0.34` supaya gerak dan peralihannya halus (lihat gaya-bertarung.md).
- Pose: `tegak santai ancang sapa sapa2 tunjuk tunjukBalik pikir paham dengar lerai jabat karung karungAyun lempar siapTangkap tangkap jongkok duduk riang tepuk tepuk2 rem kaget tahanDiri lesu tengadah tegap sibak pinggang hormat anggun belai baca kacamata paluAtas paluKena cicip bungaUlur bungaDada tolakHalus geleng sinis gulung mendarat`.
- Saat menghadap penonton, tangan di dekat wajah harus digeser ke samping (`zr` 20 ke atas) supaya wajah tidak tertutup.
- **Melempar dan menangkap**: pelempar memakai `barang: {"jenis":"karung","lempar":[1.25,1.70],"ke":"penangkap","busur":26}`, penangkap memakai `nama:"penangkap"`, `arah:-1`, dan `barang: {"jenis":"karung","dari":1.70}`. Titik lepas dan titik tangkap dihitung dari tangan keduanya, jadi jangan menulis koordinat sendiri. Pose pelempar `karung`, `karungAyun`, `lempar`; penangkap `siapTangkap` sampai barang tiba, lalu `tangkap`, lalu `karung`. Pastikan keduanya berhadapan dan berada di dalam bingkai.
- **Lengan**: tangan bebas otomatis tidak menembus kepala dan badan. Untuk tokoh yang menghadap kamera, atur letak tangan ke samping lewat `zl`/`zr` (cm dari tengah badan) dan arah siku lewat `el`/`er` [x, y, keluar, kuat]; `tl`/`tr` hanya mengatur depan-belakang dan tinggi.

## 50 gerakan latihan (engine/gerak50.js)

Semua tokoh bisa memakainya lewat `rangkai`: berjalan (10), tangan dan telapak (15), kaki dan badan (10), tarung tangan kosong (15). Nama ada di `GERAK50`. Untuk jalan, pasangkan dengan `jx` memakai laju di `LAJU` (m/dtk) supaya telapak tidak meluncur.

Gerakan ini memakai `sikuHalus`, `bebasL`, dan `simpan` supaya siku tidak berbalik atau terlipat dan tangan tidak tersedot ke senjata. Sesudah menambah gerakan, jalankan `node scripts/periksa_gerak.mjs`, lalu lihat dengan `node scripts/lembar_gerak.mjs --out <folder>` atau `scripts/demo_gerak.mjs`.

## Presisi kaki, benda, dan lawan bicara (revisi Eps 6)

- **Kaki lurus ke depan:** `lurus` 0..1 di sendi. Lari memakai 1, jalan .8, duduk .6. Lutut dan telapak menghadap arah jalan, jadi kaki tidak melebar menyamping.
- **Menarik gerobak:** alat kerja `gerobak` mode tarik. Penarik berdiri di antara dua gagang, tangan di tengah gagang (skala gerobak .75, `maju` -1.08, `samping` .0375, `arah` 180).
- **Menempa:** landasan .60 m di depan badan, tangan kanan palu (`w_palu`), tangan kiri `tangApi` yang menjepit besi. Percikan dan bunyi dipasang di saat palu menyentuh besi.
- **Mencabut katana:** `simpan=1` berarti pedang masih di pinggang; `cabut` (cm) menggeser pedang dan tangan kanan searah sarung (`pegang: gagangSarung`). Setelah ±70 cm ganti ke `simpan=0`, pedang pindah ke genggaman.
- **Beli roti:** `lapakRoti` dengan tiang di belakang; roti dan `koin` berpindah tangan pada satu waktu yang sama.
- **Mengobrol:** badan dua tokoh diputar ±42 sampai ±66 derajat saling berhadapan, wajah tetap terlihat kamera.
- **Suasana menyambung:** bunyi `ai_suasana_*` diulang halus sampai suasana berikutnya, jadi cukup ditulis sekali per tempat.

## Bobot, bekas, dan putaran pedang

- **Bayangan kontak:** `engine/jelajah/pijakan.js` menaruh bayangan lembut di bawah tiap sepatu dan badan, juga di tempat teduh. Otomatis; matikan per bidikan dengan `kontak: 0`.
- **Bekas benturan:** `bekas: [{jenis: 'retak' | 'gores', di: [x, z], r, t}]` menetap di lantai; ulangi di bidikan berikutnya dengan `t: -1`. `irisan` adalah garis tebasan sesaat di badan lawan (`naik` = tinggi, `sampai`).
- **Memutar pedang:** `putar` (radian) di sendi memutar bilah di genggaman, dengan jejak lengkung tipis. Pakai kelipatan 2π, lalu pertahankan nilainya sampai pedang disarungkan. Tokoh harus menyamping ke kamera agar lingkarannya terlihat.
