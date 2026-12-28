# Sinematografi Laga, Multi-Rasio, Transisi Mulus, & Protokol Anti-Drone

Baca panduan ini **setiap kali** menyusun `episode.json` baru (baik cerita `serial_*` maupun pertarungan `laga_*` / `duel`), agar video **tidak terjebak bidikan drone/atas-kepala terus-menerus**, transisinya menyatu mulus, ekspresinya hidup, dan pukulan/tebasannya berbobot seperti anime aksi kelas atas (*Black Clover: Magna vs Dante*).

---

## 1. Aturan Keras Anti-Full-Drone ("Jangan Ubun-Ubun Terus!")

Mesin dunia 3D (`drone` di `scripts/drone.mjs` & `engine/jelajah/drone.js`) mampu meletakkan kamera serendah mata kaki (`atas: 0.25`) hingga setinggi langit (`atas: 150`), **tetapi** menaruh seluruh episode di kamera terbang tinggi membuat wajah karakter tertutup rambut, pukulan terasa kecil, dan emosi hilang.

1. **Kuota Bidikan Udara Tinggi (`atas > 4.0` meter)**:
   - Maksimal **1–2 bidikan saja per episode** (`<= 8%–10%` dari total durasi), **hanya** untuk membuka skala wilayah atau kepungan pasukan di awal babak.
2. **Larangan Crane-Up di Akhir Emosi**:
   - **DILARANG** mengakhiri adegan sedih/tegang (seperti penolakan cinta atau ancaman malam) dengan menaikkan `atas` kamera menjauh ke atas kepala (`[1.4 -> 8.0]`). Sebaliknya, dorong kamera **mendekat setinggi mata** (`atas: 1.45 -> 1.38`, `fov: 40 -> 30`) atau pindah ke adegan studio `sinema` jarak dekat (`lebar: 1.15`, `y: 1.48`).
3. **Wajib Campur Mode Panggung (`Hybrid World + Studio Sinema`)**:
   - Gunakan `"drone"` (dengan kamera **rendah/dekat** `atas: 0.25..1.8`, `rendah: 0.08`, `fov: 30..58`) untuk ruang 3D desa, langkah kaki di jembatan, atau obor mengepung.
   - Begitu masuk **adegan pertarungan, adu pedang, adu elemen, atau ekspresi mata ekstrem**, **pindah ke adegan studio `sinema`** (`lakon` + `bidik`, `tokoh` + `rangkai`, `klip` fluida, atau `duel`) supaya jejak bilah (`jejak`), garis kecepatan (`garisP`), frame kilat (`kilat` / `impak`), latar puncak (`sorot`), dan kamera `cambuk` bekerja penuh!

---

## 2. Dukungan Semua Rasio Layar (`9:16`, `16:9`, `4:3`, `1:1`)

`engine/sinema.js` membaca `lebar` dan `tinggi` di tingkat atas `episode.json`, sedangkan `scripts/drone.mjs` menerima `--ukuran <LxT>`:

| Rasio | Pengaturan `episode.json` & `--ukuran` | Zona Aman Subtitle (`gayaSubtitle.y`) | Penyesuaian Kamera (`lebar` di `sinema` / `fov` di `drone`) |
| :--- | :--- | :--- | :--- |
| **9:16 Vertikal** *(Bawaan Reels/TikTok/Shorts)* | `"lebar": 1080, "tinggi": 1920` | `y: 0.775 – 0.845` (jaga wajah di `38%–74%` layar) | Tumpuk tokoh depan-belakang (OTS) & sudut rendah; `lebar` duel `3.6–4.7`, CU `1.05–1.35`, mata `0.55–0.75` |
| **16:9 Horizontal** *(YouTube / Sinema Lebar)* | `"lebar": 1920, "tinggi": 1080` | `y: 0.86 – 0.90` | Manfaatkan diagonal kiri-kanan; perbesar `lebar` sekitar `1.45x` (`duel: 5.4–6.6`, `CU: 1.6–2.0`, `mata: 0.85–1.1`), `fov` drone `34–46` |
| **4:3 Anime Klasik / AMV** | `"lebar": 1440, "tinggi": 1080` | `y: 0.85 – 0.88` | Bingkai padat di tengah untuk *whip-pan* cepat; `lebar` duel `4.4–5.4`, `CU: 1.35–1.65` |
| **1:1 Persegi** | `"lebar": 1080, "tinggi": 1080` | `y: 0.83 – 0.86` | Fokus komposisi terpusat & OTS rapat; `lebar` duel `3.8–4.6`, `CU: 1.2–1.45` |

---

## 3. Katalog 8 Sudut Kamera Wajib (Konversi `sinema` & `drone`)

Jangan pernah mengulang ukuran bidikan dan ketinggian kamera yang sama 2–3 kali berturut-turut:

1. **Ground-Level Low-Angle Dash (`Tanah Mendongak`)**
   - *Sinema (`bidik`)*: `{"t": 0, "ikut": "kiri", "ke": "kaki", "dy": 0.22, "lebar": [2.2, 1.85], "miring": 0.08}`
   - *Dunia 3D (`drone`)*: `"kamera": {"rendah": 0.08, "kunci": [{"t": 0, "atas": 0.24, "ke": "kai", "naik": 1.15, "fov": 58}]}`
2. **Tight Close-Up Wind-Up (`Wajah + Kepalan Menyala`)**
   - *Sinema*: `{"ikut": "kiri", "ke": "kepala", "lebar": [1.18, 0.96], "miring": [0.09, 0.03], "pandang": 0.22}` dengan `hadap: 48` dan `zr: 22` supaya kepalan tidak menutupi mata.
3. **Extreme Close-Up Kilat Mata (`ECU Mata`)**
   - *Sinema*: `{"ikut": "kiri", "ke": "mata", "lebar": [0.70, 0.56], "ayun": 0.25}` dipadukan `nyala: [[0, 0.3], [0.25, 1.0]]`.
4. **Over-the-Shoulder Low-Angle Impact (`Bahu Belakang Menghantam Lawan`)**
   - *Sinema*: `{"ikut": "kiri", "ke": "dada", "dx": [0.28, 0.38], "lebar": [1.95, 1.60], "miring": [0.16, 0.04], "pandang": 0.32}`.
5. **Medium Two-Shot Adu Rapat / Punggung-ke-Punggung**
   - *Sinema*: `{"ikut": "dua", "ke": "badan", "lebar": [2.5, 2.2]}` saat `rentet`, `tepisBalas`, atau `gelincir`.
6. **Dutch Angle Krisis & Tangkisan Berat (`X-Guard`)**
   - *Sinema*: `"miring": -0.26` (`~15°`) + `guncang: [[t_kena, 1.4, 0.45]]` saat tokoh memakai pose `tahan`.
7. **Mid-Air Debris Hero Shot (`Melayang di Antara Bongkahan Batu`)**
   - *Sinema*: Satu bidikan utuh `lebar: [2.8, 2.3]` saat `dolkeChagi` / `terbangTumit` diperlambat `lambat: [[t0, t1, 0.35]]` bersama efek `gelegar` / `batu`.
8. **Eye-Level Intimate Push-In (`Pengganti Crane-Up Emosional`)**
   - *Sinema / Drone*: Dorong halus `lebar: 1.45 -> 1.08` (`gerak: "halus"`, `y: 1.48`, `kabur: 1.2` bokeh latar).

---

## 4. Empat Disiplin Koreografi Pertarungan

Skill ini mendukung gabungan penuh keempat gaya tarung:
- **A. Bela Diri Jarak Dekat (Tangan Kosong & Taekwondo)**: Jurus `GAYA.kai` (`rentet` 4 pukulan rapat, `gelincir` kolong + tendangan balik, `tepisBalas` siku-lutut, `dollyoChagi` -> `dolkeChagi` tornado 360°, `pijakDada`, `putarTumit`, `terbangTumit`, `usai` betulkan kacamata) serta 15 jurus tarung `GERAK50` (`~...`) dan pose `C-*` di `GERAK80`.
- **B. Pukulan & Tendangan Berelemen**: Pasang `cahaya: [{"t": ..., "lama": 0.45, "unsur": "api"|"petir", "kuat": 1.1}]`, `percik`, dan `sorot` tepat pada detik `kena` pukulan/tendangan, atau gabungkan `klip` unsur dengan `depan: 0.45`.
- **C. Senjata Tajam, Tongkat, & Cambuk**: Aktifkan `"jejak": 1` pada tokoh bersenjata (`katana`, `golok`, `keris`, `rapier`, `sabit`, `tombak`, `tongkat`, `palu`, `cambuk`), gunakan `lakon` 16 pendekar (`sekali`, `rantai`, `luncurTusuk`, `anggarCermin`, `lilitTarik`, dll.) atau `rangkai: "kata_pedang"` / pose `W-*`, dan jaga `hadap <= 35°` saat menebas agar pita jejak menempel presisi di bilah.
- **D. Sihir & Adu Unsur Jarak Menengah-Jauh**: Gunakan 7 simulasi fluida `duel` (`api_air`, `petir_angin`, `tanah_es`, `cahaya_gelap`, `alam_magma`, `cermin_racun`, `kuat_lentur`) atau 3-bidikan beruntun untuk proyektil tunggal: *(1) CU rapal/busur menyala -> (2) kamera melesat mengikuti klip `petir`/`api`/`cahaya` -> (3) OTS benturan + `kejut` + `impak`*.

---

## 5. Enam Resep Transisi Pas (Anti-Potong-Kaku & Anti-Lebur-Monoton)

Jangan membiarkan seluruh 40 adegan memakai `lebur: 0.25` yang seragam:
1. **Whip-Pan Cambuk (`pakai: "cambuk"`)**: Di dalam `bidik`, tambahkan `"pakai": "cambuk"` pada titik potong untuk menghasilkan sapuan kabur gerak horizontal tajam (`seret` shader). Gunakan 1–3 kali per pertarungan pada pergantian serangan cepat.
2. **Impact Cut / Cut-on-Action (`"potong": 1`)**: Pasang `"potong": 1` pada adegan tujuan tepat di frame hantaman atau kejut supaya tidak memudar lembek (`lebur` dilewati).
3. **Elemental Flash Wipe (`kilasan` + `potong: 1`)**: Untuk berpindah dari desa siang/senja ke kepungan malam/petir, akhiri Adegan A dengan `"kilasan": [[t_akhir - 0.12, 1.5, 0.15]]` dan buka Adegan B (`"potong": 1`) dengan `"kilasan": [[0, 1.4, 0.22]]` + SFX `guntur`/`api` masuk `0.25` detik lebih awal.
4. **Blueprint / Scan Wipe (`"cetak": [t0, t1]`)**: Sapuan garis cetak biru vertikal untuk transisi strategi/analisis pikiran Kai.
5. **Foreground Smoke / Silhouette Wipe**: Lewatkan tokoh siluet dekat kamera (`lebar: 0.9`, `x` melintas `-0.8 -> 0.8`) atau `klip` asap/pusaran (`depan: 0.95`) menutupi layar di titik sambung.
6. **J-Cut & L-Cut Suara**: Mulai adegan visual sedikit lebih cepat atau lambat terhadap jangkar suara (`"mulai": "@baris-0.24"` atau SFX pendahulu `wus`/`guntur` sebelum adegan berganti).

---

## 6. Ekspresi 3D, 4-Layer SFX, Speed-Ramp, & 24 FPS `kaburGerak`

- **Ekspresi Wajah & Jari**: Variasikan `jenisMata` (`tajam`, `berani`, `marah`, `buas`, `sendu`, `sinis`, `ceria`) serta ubahan kunci `alis` (`-0.8..1.0`), `mata` (`0.15..1.25`), `mulut` (`0..1` mengertak/teriak), `toleh` (mata mendahului putaran badan `0.1` dtk), dan jari `jl`/`jr` (`kepal`, `cakar`, `siap`, `tumpu`, `tunjuk`).
- **4-Layer SFX & Hening Mikro**: Selalu aktifkan `"mantap": 1` (laga murni) atau `"mantap": 0.8` (cerita ber-VO), jalankan `node scripts/laga.mjs` untuk foley langkah/ayunan otomatis, dan beri jeda hening `0.20–0.35` detik sebelum `hantam_berat` / `gelegar` puncak.
- **Kecepatan Non-Linear, Speed-Ramp, & Hit-Stop**: Gunakan gerak `"cepat"`, `"masuk"`, `"pantul"` (hindari `"lurus"` untuk pukulan!). Pasang `lakon.lambat: [[t0, t1, 0.30]]` pada elakan tipis/putaran udara dan `lakon.henti: [[t_kena, 0.07]]` (2–3 frame) pada hantaman pemungkas sementara `guncang` kamera tetap bergetar.
- **FPS & Rana 180°**: Wajib **`"fps": 24`** (atau `30`) dengan **`"kaburGerak": 1` AKTIF** pada render akhir (jangan biarkan `kaburGerak: 0` dan jangan menyalakan `duaan: 1` pada laga cepat).

---

## 7. Pemeriksaan Otomatis Sebelum Render

Jalankan pemeriksa sinematografi sebelum merender video penuh:

```bash
node skill/kartun-kisah/scripts/periksa_sinema.mjs episode.json
```

Perbaiki semua pelanggaran (kuota drone tinggi, crane-up akhir adegan, `kaburGerak: 0`, transisi monoton, atau kamera kembar berturut-turut) sebelum menjalankan `python3 scripts/buat.py`.
