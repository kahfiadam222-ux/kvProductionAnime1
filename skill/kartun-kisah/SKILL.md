---
name: kartun-kisah
description: Membuat video pendek vertikal 9:16 (Reels, TikTok, Shorts) kartun berbahasa Indonesia dengan suara narasi, subtitle, musik, dan efek suara. Dua gaya - kartun kisah (tokoh 2D di set 3D hangat, untuk sejarah, kisah nyata, fakta unik) dan sinema pertarungan ala anime (16 petarung stick tabung 3D bersenjata; api, air, petir, angin, tanah, es, cahaya, kegelapan, alam, magma, cermin, racun, kekuatan, lentur, manipulasi, meniru; unsur simulasi fluida), lengkap dengan empat bentuk transformasi per tokoh, evolusi senjata, dan dunia 17 wilayah berpenduduk beserta serial Kai dari Dlaga. Gunakan setiap kali pengguna minta "video seperti ini" dengan link Instagram atau TikTok, "bikin episode baru", video storytelling kartun, video anime, duel, jurus, elemen, senjata, transformasi, season, peta dunia, jelajah dunia 3D, lanjutan serial Kai, atau aset karakter, latar, dan efek unsur dari gaya ini, walaupun nama skill tidak disebut. Bukan untuk memotong atau mengedit rekaman video yang sudah ada.
---

# Kartun Kisah

Satu berkas `episode.json` berisi naskah dan adegan; `scripts/buat.py` mengurus suara, subtitle, musik, gambar, sampai MP4. Waktu animasi menempel pada ucapan, jadi mengganti suara atau naskah tidak merusak sinkronisasi.

Balas dalam bahasa pengguna. Sebelum pertama kali dipakai di mesin baru: `bash scripts/siapkan.sh`. Butuh ffmpeg, Node 18+, Python 3, dan Chromium lewat Playwright. Model suara diunduh dari huggingface.co saat pertama jalan.

## Pilih gaya

| | **Kartun kisah** (bawaan) | **Sinema** (`"gaya":"sinema"`) |
|---|---|---|
| Untuk | kisah nyata, sejarah, fakta, komedi | pertarungan, unsur, senjata, suasana anime |
| Rupa | tokoh bergaris tebal di set 3D hangat | petarung stick tabung 3D, unsur simulasi fluida, cahaya dramatis |
| Panduan | `references/format-episode.md` | `references/sinema.md` |
| Arah tokoh | menghadap samping atau depan | `references/tokoh3d.md`: `hadap` 0-360 derajat |
| Contoh | `contoh/demo.json` | `contoh/enam_belas_pendekar.json` |

Untuk gaya sinema, baca juga sesuai kebutuhan:

- `references/standar-anime-100.md` **WAJIB BACA sebelum membuat, memperbaiki, atau menilai animasi**: 100 aturan tetap, mode MAPPA/NARUTO/ONE PIECE/CAMPURAN (pilihan pemilik sekarang: MAPPA dan NARUTO, satu mode per bidikan), dan bentuk laporan
- `references/dunia.md` 17 wilayah, warga yang bekerja, peta, suasana
- `references/gerak.md` lari, lompat, pukulan, kata pedang, panjat, jatuh, dan tangan lima jari: 80 pose dan rangkaian siap pakai, dan akting lincah tokoh cerita (`laku`, `pindah`, `barang`)
- `references/gerak-fisik.md` **WAJIB untuk semua video**: foot planting, counter rotation, additive lean, hang time, landing recovery, motion warping, inertialization, reaksi pukulan, hit stop, collision (`engine/jelajah/fisika.js`)
- `references/season.md` empat bentuk tiap petarung, evolusi senjata, cara membuat season baru
- `references/evolusi.md` busana evolusi 2 dan 3, roh, arwah yang ikut bertarung, dan aura: konsep tiap tokoh dan cara mengubahnya
- `references/tampilan-laga.md` kapan aura dan kekuatan keluar, partikel gesekan tiap petarung, kamera laga, color grading, panggung 3D
- `references/dampak-kekuatan.md`: efek kekuatan ke lawan (setrum, bakar, hempas, tenggelam, ikat, racun, pantul, dan lainnya) yang meluas menurut evolusi.
- `references/laga-bebas.md`: laga yang berpindah tempat dan kedalaman, tiga jurus per petarung, jurus `kelebat` yang lenyap dan muncul di empat titik, wujud normal sampai evolusi 3, titik `@b` dan `@c`.
- `references/jelajah.md` penjelajah dunia 3D 17 wilayah (drone, jalan kaki, empat waktu, interior) untuk mencari sudut kamera dan mengambil gambar latar HD
- `references/drone.md` adegan drone: tokoh 3D di dunia jelajah, kamera terbang, genggaman tangan, siluet, irigasi
- `references/gaya-bertarung.md` jurus per tokoh untuk duel berjurus (`lakon`), laga lincah Kai, kamera `bidik`, gerak halus 24 fps (`kaburGerak`, `lebur`), latar menyala saat puncak (`sorot`), dan bunyi laga otomatis
- `references/sinematografi-laga-anti-drone.md` **WAJIB BACA untuk semua episode baru**: aturan kuota Anti-Drone (`<= 10%` udara tinggi, dilarang crane-up ke ubun-ubun di akhir emosi), dukungan multi-rasio (`9:16`, `16:9`, `4:3`, `1:1`), 8 sudut kamera wajib, 4 disiplin koreografi (tangan kosong, pukulan elemen, senjata tajam, sihir fluida), 6 transisi mulus (`cambuk`, `potong: 1`, `kilasan`, `cetak`, J/L-cut), ekspresi 3D, 4-layer SFX, serta kurva *speed-ramp* & *hit-stop* (contoh utuh: `contoh/laga_anti_drone_kai.json`)
- `references/serial.md` cerita Kai: fakta yang sudah tetap, urutan pengenalan, contoh episode

## Pilih mode

| Permintaan | Mode |
|---|---|
| Topik, naskah, atau "episode baru" | **A. Episode baru** |
| Link atau berkas reel dengan "buat seperti ini" | **B. Tiru gaya**, lalu lanjut ke A |
| Hanya butuh PNG tokoh, latar, atau efek | Lihat "Ekspor aset" |

## Mode A: episode baru

1. **Tetapkan yang belum jelas** dengan pertanyaan pilihan ganda, sekali saja: topik, nama kanal untuk watermark (bawaan `@kv1media`). Sumber suara **tidak perlu ditanyakan** kecuali pengguna ingin rekaman baru, karena bawaan `"vo":{"suara":"klon"}` otomatis menyintesis klon suara asli narator/tokoh `@kv1media`.
2. **Riset dan naskah.** Baca `references/naskah.md`. Cerita fiksi seperti pertarungan tidak perlu riset. Untuk kisah nyata, setiap klaim harus punya sumber; adegan rekaan ditandai sebagai dramatisasi. Kirim naskah beserta sumber dan **tunggu persetujuan** sebelum menganimasikan, karena memperbaiki fakta setelah render berarti mengulang semuanya. Kalau naskah datang dari pengguna, pakai apa adanya; usulkan perubahan, jangan diam-diam mengubah.
3. **Suara (Klon Otomatis Tanpa Rekam Baru).** Standar bawaan `"vo":{"suara":"klon","tempo":1.0}` (`scripts/klon_suara.py` + 11 sampel bank vokal `aset/suara_narator/`) otomatis menghasilkan suara yang persis dengan narator & tokoh asli video `@kv1media` (`klon`, `klon_narator`, `klon_kai`, `klon_kenshin`, `klon_kyui`, `klon_ayah`, `klon_mika`, `klon_kroll`). Pengguna cukup mengirim prompt tanpa merekam VO baru. Opsi `--rekaman` tetap tersedia bila pengguna sengaja mengunggah rekaman baru, dan `M1-M5` / `F1-F5` (Supertonic) tersedia untuk draft cepat.
4. **Tulis `episode.json`.** Baca panduan gayanya (tabel di atas), patuhi `references/sinematografi-laga-anti-drone.md` agar video tidak penuh bidikan drone saja dan transisinya menyatu, lalu mulai dari contohnya (`contoh/serial_eps4_klon_anti_drone.json` atau `contoh/laga_anti_drone_kai.json`). Untuk gaya sinema, aturan naskah, suara, dan jangkar waktu tetap dari `references/format-episode.md` bagian 1-2.
5. **Audit sinematografi & cek dulu, render belakangan.** Jalankan `node scripts/periksa_sinema.mjs episode.json` (pastikan bebas pelanggaran kuota drone tinggi, crane-up akhir, transisi monoton, dan `kaburGerak`), lalu `python3 scripts/buat.py episode.json --out hasil --cek` untuk membuat suara dan `lembar_cek.png` dalam waktu singkat. Buka gambarnya dan periksa daftar di bawah. Ulangi sampai bersih.
6. **Render penuh** di latar belakang: `python3 scripts/buat.py episode.json --out hasil`. Tanpa kartu grafis, gaya sinema butuh sekitar 9 menit per 60 detik video di 4 inti; `--draft` (setengah ukuran) sekitar tiga kali lebih cepat untuk memeriksa gerak. Hasilnya MP4 dengan subtitle, MP4 tanpa subtitle, SRT, audio campuran, dan VO.
7. **Periksa MP4 jadi** (ambil beberapa frame, cek durasi dan ada audio), lalu kirim bersama caption dan sumber.

Periksa pada lembar cek:
- Wajah tokoh yang sedang dibicarakan terlihat utuh dan tidak tertutup subtitle (subtitle ada di 70% tinggi layar).
- Ada perubahan visual tiap 1,5-3 detik: kamera, ekspresi, benda, atau adegan.
- Tokoh tidak bertumpuk, terpotong, atau melayang.
- Peringatan "ucapan hanya X% cocok" ditangani: isi field `ucapan` dengan ejaan fonetis, sementara `teks` tetap ejaan benar untuk subtitle.

## Mode B: tiru gaya dari reel

1. `python3 scripts/bedah.py "<link>" --out bedah`, lalu buka `lembar.png` dan `kunci_*.png`.
2. Baca `references/bedah-gaya.md` dan tulis kartu gaya singkat: bentuk visual, kamera, ritme, struktur cerita, suara.
3. Tentukan jalur. Kalau dekat dengan gaya mesin ini, cukup atur tokoh, set, dan kamera. Kalau gayanya lain (live action, 3D penuh, motion graphic), katakan terus terang bagian mana yang bisa didekati dan mana yang tidak, sebelum mengerjakan.
4. Lanjut ke Mode A mulai langkah 2 dengan kartu gaya itu.

Yang ditiru adalah **gaya dan teknik**: jenis garis, cahaya, ritme, struktur. Yang tidak ikut disalin: karakter, logo, nama kanal, slogan penutup, kalimat naskah, musik, dan potongan video asli. Itu karya pembuatnya, dan menyalinnya membuat akun pengguna berisiko kena klaim.

## Ekspor aset

- PNG transparan tokoh kartun kisah (ekspresi dan pose): `node scripts/render.mjs --karakter folder`
- PNG transparan 16 petarung dan senjatanya: `node scripts/render.mjs --petarung folder`
- PNG empat bentuk transformasi: `node scripts/render.mjs --bentuk folder`
- Panorama wilayah dan peta: `node scripts/dunia.mjs --foto folder`
- Gambar latar HD dari penjelajah dunia, sudut dan waktu bebas: `node scripts/jelajah.mjs folder dlaga:senja:1`
- Efek unsur untuk CapCut dan editor lain, tanpa tokoh dan latar: `python3 scripts/efek.py folder api_air petir ...` (tanpa nama = semua). Bawaannya latar hitam untuk mode campur Layar/Screen; tambah `--hijau` untuk yang gelap atau padat (gelap, tanah, alam, cermin, racun), yang hilang kalau memakai Layar.
- Latar kosong: buat adegan tanpa `tokoh`, lalu `--still 0,5 --out folder` untuk gambar atau `--out klip.mp4` untuk klip bergerak.
- Efek suara dan musik: fungsi di `scripts/bunyi.py`.

## Menambah tokoh atau set

Untuk gaya sinema, lihat `references/sinema.md` bagian 7 dan 8. Untuk kartun kisah:

Tokoh baru cukup ditulis di field `tokoh` tingkat atas pada `episode.json` (contoh di format-episode.md). Set baru adalah satu fungsi di `engine/sets.js`; tiru `pendopo`: lantai, struktur dekat kamera, lapisan tengah, latar jauh, lalu nilai cahaya. Jaga area x -1,2..1,2 dan z -0,5..0,5 kosong untuk tokoh. Uji dengan `--still` sebelum dipakai.

Untuk tokoh nyata, buat karikatur netral lewat ciri umum (pakaian zaman itu, kumis, kacamata), jangan merendahkan, dan jangan menaruh ucapan rekaan di mulut mereka tanpa label dramatisasi.

## Lisensi

Gambar, set, simulasi unsur, musik, dan efek suara dihasilkan kode di skill ini. three.js: MIT. Font Montserrat dan Patrick Hand: SIL OFL. Model klon suara F5-TTS Bahasa Indonesia (`wt5719001/masbro-f5-tts` / `Eempostor/F5-TTS-INDO-FINETUNE-V2`): CC-BY-NC-4.0 (non-komersial; hanya untuk bank suara kreator sendiri `@kv1media`). Suara Supertonic 3: OpenRAIL-M, boleh komersial. Setiap episode bersuara AI (baik `"klon"` maupun `M1-M5`/`F1-F5`): wajib tulis **"Suara narasi dibuat dengan AI"** di caption dan ingatkan pengguna menyalakan label AI di platform. Rekaman suara pengguna sendiri (`--rekaman`) tidak terkena syarat ini.
