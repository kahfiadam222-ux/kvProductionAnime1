# CLAUDE.md — Aturan Otomatis Produksi Video & Sinematografi Laga (`kvProductionAnime1`)

Setiap kali membuat, merevisi, atau merender episode/video di repository ini, patuhi tiga skill yang sudah terpasang otomatis di `.claude/skills/`:
1. **`kartun-kisah`** (`skill/kartun-kisah/SKILL.md` + `skill/kartun-kisah/references/sinematografi-laga-anti-drone.md`)
2. **`cinematic-3d-combat-director`** (`.claude/skills/cinematic-3d-combat-director/SKILL.md`)
3. **`kv-voiceover-klon`** (`.claude/skills/kv-voiceover-klon/SKILL.md` + `skill/kartun-kisah/scripts/klon_suara.py`)

## ATURAN MUTLAK: tangan dan lengan (berlaku untuk semua aset, mengalahkan aturan lain)

- Lengan selalu satu rangkaian utuh: bahu → siku → pergelangan → telapak. Dilarang lengan bawah tampak seperti batang putih yang lepas, menembus dada, atau mencuat menyamping dari badan.
- Saat menarik atau mendorong gerobak (dan memegang gagang apa pun): tangan turun alami dari bahu ke gagang di samping badan, setinggi pinggang, siku sedikit tekuk; lengan baju mengikuti arah lengan, tidak terlipat di depan dada.
- Kalau gagang tidak terjangkau dengan posisi alami, pindahkan gagang atau posisi tokohnya, bukan memaksa lengannya.
- Wajib diperiksa dari bingkai diam (depan dan tiga perempat) sebelum render penuh. Contoh yang dilarang: penarik gerobak Eps 6 di menit 2:37.

## ATURAN MUTLAK: berdiri tegak saat diam, bicara, dan berpikir (berlaku untuk semua aset)

- Saat tokoh diam, bicara, mendengar, atau berpikir: badan tegak, tidak membungkuk, lutut lurus, lengan jatuh alami di samping badan. Jangan bergaya tangan di depan seolah sedang mengobrol.
- Di rig ini pinggul untuk berdiri lurus sekitar `hy: 91`, kaki `kl: [-9, 0]`, `kr: [9, 0]`. Nilai 80–84 membuat lutut tertekuk.
- Lutut menekuk hanya bila gerakannya memang perlu (lari, kuda-kuda, lompat, jatuh).
- Wajib diperiksa dari bingkai diam sebelum render penuh, termasuk telapak yang menapak (tidak tenggelam di lantai atau atap).

## ATURAN MUTLAK: benda yang dipegang, keutuhan aset, kedip, dan elemen (berlaku untuk semua aset)

- Pedang, gerobak, makanan, atau benda apa pun yang dipegang harus benar-benar tergenggam tepat pada objeknya, termasuk saat berjalan dan bertarung.
- Kalau tangan melepas benda, benda itu tidak boleh ikut berjalan atau melayang mengikuti tokoh.
- Aset dan tokoh tidak boleh terpotong (bingkai atau tembus benda) atau tenggelam ke tanah, lantai, atau atap.
- Tidak boleh ada yang berkedip: efek, lampu, atau aset yang nyala-mati atau berkelip.
- Efek elemen (api, air, petir, dan lainnya) tidak boleh terlihat seperti busa atau butiran gumpal. Buat seperti efek elemen di episode-episode awal.
- Wajib diperiksa dari cuplikan tiap bidikan (beberapa waktu, dari dekat) sebelum render penuh dan lagi pada hasil akhirnya.

## ATURAN MUTLAK: gerak fisik (berlaku untuk semua video)

Baca `skill/kartun-kisah/references/gerak-fisik.md`. Berlaku untuk setiap episode baru dan setiap render ulang:
foot planting, foot locking, counter rotation, overlapping action, additive lean, hang time, landing recovery,
motion warping, surface normal (momen tertentu, misalnya bertarung di gedung), inertialization, active ragdoll,
hit stop, impact reaction, dan collision.

- Gerak tokoh harus halus: jangan pakai `patah: 1` (pose ditahan 2-3 bingkai) kecuali diminta.
- **Bangunan adalah benda padat dan tidak boleh ditembus** tokoh maupun gerobak. `drone.mjs` memeriksanya sebelum render dan membatalkan render bila ada pelanggaran (`--tembus` untuk memeriksa saja). Jangan memakai `--abaikan-tembus` untuk video yang dikirim.
- Jangan mematikan `fisika` tanpa alasan.
- Pukulan dan tangkisan penting memakai `vfx` (`kena`, `listrik`, `gelombang`, `garis`) dengan suara berlapis dan latar suara per lokasi. Kalau suaranya belum ada di `aset/sfx_ai/`, buat yang baru.
- Setiap pukulan atau tebasan yang mengenai tokoh ditulis lewat `benturan`, supaya jaraknya pas, korbannya bereaksi, dan gambarnya berhenti sesaat.
- Sebelum render penuh: `node --test skill/kartun-kisah/tests/fisika.test.mjs`, lalu periksa cuplikan bidikan jalan, lompat, dan pukulan.

## 7 Hukum Wajib Setiap Episode Baru

1. **Anti-Full-Drone & Anti-Ubun-Ubun**:
   - Bidikan udara tinggi (`drone` dengan `atas > 4.0` m) dibatasi **maksimal 1–2 adegan per episode (`<= 8%–10%` durasi)**, hanya untuk membuka skala wilayah.
   - **Dilarang keras** memakai `drone` untuk 100% adegan episode dan **dilarang** melakukan *crane-up* menjauh ke atas kepala tokoh di akhir momen emosional/tegang.
   - Campurkan dunia 3D bersudut rendah/mata (`atas: 0.20..1.55`, `rendah: 0.08`) dengan adegan studio `sinema` (`lakon` + `bidik`, `tokoh` + `rangkai`, `klip`, `duel`).
2. **Rotasi Kamera & Dukungan Multi-Rasio (`9:16`, `16:9`, `4:3`, `1:1`)**:
   - Variasikan skala & sudut kamera setiap `1.2–3.5` detik saat aksi: *Ground-Level Low-Angle*, *Tight CU Kepalan*, *ECU Kilat Mata*, *Low-Angle Over-the-Shoulder (OTS)*, *Medium Two-Shot Clash*, *Dutch Angle (`miring`) + Guncang*, dan *Mid-Air Debris*.
   - Sesuaikan `lebar` & `tinggi` episode (`1080x1920` 9:16, `1920x1080` 16:9, `1440x1080` 4:3, `1080x1080` 1:1) dan jaga wajah di atas zona aman subtitle.
3. **Koreografi 4 Disiplin Pertarungan (3-Fase Fisik)**:
   - Gabungkan bela diri tangan kosong (`GAYA.kai`, `GERAK50`, `GERAK80`), pukulan/tendangan berelemen, senjata tajam/tongkat (`jejak: 1`), dan sihir/unsur fluida (`klip` / `duel`) dengan 3 fase utuh: *Ancang-ancang -> Hentakan/Kontak -> Susulan & Reaksi Terpental*.
4. **Transisi Sinematik Mulus ("Jangan Potong Kaku / Jangan Lebur Rata")**:
   - Gunakan `bidik` `pakai: "cambuk"` (*whip-pan motion blur*), `"potong": 1` tepat di frame hantaman (*cut-on-action*), `"kilasan"` elemen api/petir di batas perpindahan suasana, `"cetak"` sapuan strategi, *foreground wipe*, serta J-Cut/L-Cut audio.
5. **Ekspresi Wajah 3D, VFX Bercahaya, & 4-Layer SFX**:
   - Hidupkan `jenisMata`, `alis`, `mata`, `mulut`, `toleh` (mata mendahului badan), dan jari `jl`/`jr`.
   - Aktifkan `"mantap": 1` (laga) atau `"mantap": 0.8` (cerita VO), pasang foley otomatis lewat `node skill/kartun-kisah/scripts/laga.mjs`, dan beri jeda hening mikro `0.2–0.35` dtk sebelum hantaman puncak.
6. **Kecepatan Non-Linear, Speed-Ramp, Hit-Stop, & 24 FPS Rana 180°**:
   - Gunakan gerak `"cepat"`, `"masuk"`, `"pantul"` (hindari `"lurus"` pada pukulan), pasang `lakon.lambat` & `lakon.henti` (`2–4` frame *hit-stop* terpisah dari `guncang` kamera), dan **wajib aktifkan `"kaburGerak": 1`** pada render akhir `24 fps` / `30 fps`.
7. **Voice-Over Klon Otomatis Persis Suara Narator & Tokoh Asli (Tanpa Rekam Baru)**:
   - Gunakan `"vo": {"suara": "klon", "tempo": 1.0}` sebagai standar otomatis (mendukung `"klon"`, `"klon_narator"`, `"klon_kai"`, `"klon_kenshin"`, `"klon_kyui"`, `"klon_ayah"`, `"klon_mika"`, `"klon_kroll"` dari bank suara `skill/kartun-kisah/aset/suara_narator/`). Jangan meminta rekaman VO baru kecuali diminta eksplisit, dan sertakan keterangan *"Suara narasi dibuat dengan AI"* pada caption unggahan (lisensi model F5-TTS Indo: CC-BY-NC-4.0).

## Aturan Grafik (Semua Episode)

1. **Bangunan tidak boleh polos**: tekstur permukaan (serat kayu, bata, genteng, batu, plester retak, lumut), ornamen (kusen, daun jendela, tiang, kanopi, atap berlapis), benda penghuni (pot, jemuran, papan nama, lentera, tumpukan barang), dan bekas pemakaian (noda, tambalan, rumput di sela). Sudah terpasang lewat `hias()` di `engine/dunia/kota.js`.
2. **Gaya**: desa yang agak modern, tidak terlalu kekinian, motif tidak ramai.
3. **Alam rinci**: daun, kayu, air, rumput, tanah, dan batu tidak boleh berupa bidang rata. Sebar kerikil, batu berlumut, rumpun rumput, bunga liar, semak, dan daun gugur (`engine/jelajah/alam.js`, otomatis di setiap bidikan dunia).
4. **Partikel**: tiap adegan dunia punya partikel udara sesuai waktu (daun dan serbuk, kunang-kunang, bara), ditambah percikan pada aksi.
5. **Render**: texture dan normal mapping, shadow mapping, depth of field pada momen penting, parallax, camera projection, sprite animation, color grading dan shading yang pas. Kain bertekstur, tidak licin.
6. **Tokoh bicara**: mulut gaya anime mengikuti suara (`aktor.bicara`), diam saat narator, disertai alis, kedipan, anggukan, dan gerak tangan tanpa siku tertekuk aneh.
7. **Lokasi**: satu episode memakai beberapa lokasi syuting, bukan satu tempat saja.
8. **Periksa sebelum dikirim**: gerakan ngawur, anggota badan tertekuk, benda tidak terpegang, warna dan bayangan. Durasi akhir di bawah 179 detik termasuk penutup.

## Gerbang Pemeriksaan Wajib Sebelum Render Penuh
Selalu jalankan perintah ini dan pastikan lulus sebelum merender MP4 penuh:
```bash
node skill/kartun-kisah/scripts/periksa_sinema.mjs <berkas_episode.json> --ketat
```
