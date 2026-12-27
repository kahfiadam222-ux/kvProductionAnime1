# Gaya bertarung tiap petarung

Dipakai lewat `lakon` di adegan sinema. Tiap tokoh punya irama sendiri sesuai senjata dan unsurnya; jangan memakai jurus yang sama untuk dua orang.

```json
{"mulai":0,"latar":"dunia:halilintar",
 "lakon":{"kiri":{"id":"guntur","x":-1.1},"kanan":{"id":"bara","x":1.1,"bentuk":1},
  "urut":[{"t":0.2,"siapa":"kiri","jurus":"sekali","balas":"tangkis"},
          {"t":2.4,"siapa":"kanan","jurus":"rantai","balas":"elak"}]}}
```

| Tokoh | Gaya | Irama | Jurus |
|---|---|---|---|
| guntur | Iai kilat | diam, meledak, diam | `sekali rentet` |
| bayu | Kipas ringan | mengambang | `saltoKibas gandaKibas` |
| bara | Bacokan berantai | makin cepat | `rantai seretApi` |
| tirta | Arus balik | tak pernah putus | `arusBalik pasang` |
| wira | Hantam bumi | lambat, berat | `pilar sapuPalu` |
| salju | Satu titik | luncur, henti, tusuk | `luncurTusuk barisEs` |
| surya | Panah jarak jauh | hening, kilat | `saltoPanah satuPanah` |
| malam | Tenggelam | lenyap, sapu | `dariBayangan sabitGelap` |
| rimba | Tongkat akar | memantul | `tumpuLompat akarNaik` |
| kawah | Seret letus | berat, lalu meletus | `seretLetus belah` |
| mira | Tangkis balas | kecil, kecil, terjang | `anggarCermin balas` |
| upas | Empat tusuk | merayap, beruntun, hilang | `empatTusuk` |
| baja | Satu dua tiga empat | empat ketukan | `empat` |
| liuk | Lilit tarik | gelombang | `lilitTarik` |
| dalang | Isyarat | isyarat, lalu akibat | `tigaIsyarat` |
| gema | Ulang terbalik | mengikuti lawan | `tiru` dengan `"dari":"bara","asal":"rantai"` |

- **balas**: `kena terpental tangkis elak jerat tertarik saltoMundur`. Tanpa `balas`, mesin memilih yang cocok.
- **lakon** juga menerima `henti` [[detik, lama]] (jeda saat hantaman), `lambat` [[awal, akhir, laju]], `lebar` [min, maks] untuk kamera otomatis.
- Kai orang biasa: tanpa unsur dan tanpa senjata, tetapi lincah. Jurus tangan kosongnya ada di bawah.

## Laga lincah (engine/laga.js)

Contoh utuh: `contoh/laga_kai.json` (25 detik, Kai lawan empat siluet). Salin lalu ganti lawan, waktu, dan kamera.

**Jurus `kai`**: `rentet` (selip, jab, silang, kait, pukulan naik; 4 kena), `gelincir` (meluncur di bawah lawan, tendangan balik), `putarTumit`, `pijakDada` (dua kaki lalu salto), `kejar` (tendangan terbang jarak jauh), `terbangTumit` (penutup dari udara), `tepisBalas` (siku lalu lutut; 2 kena), `usai` (membetulkan kacamata).

**Balas baru**: elakan `elakLiuk elakLenting elakGuling saltoTinggi elakTangan`; kena `goyah terpentalJauh terbangPutar dihantam`. `jauh` pada baris `urut` mengalikan jarak pentalan. `diam: 1` membuat jurus dilakukan di tempat, berguna saat lawan akan dilewati.

**Kamera `bidik`** pada adegan: `[{t, ikut: kiri|kanan|dua, ke: mata|kepala|dada|badan|kaki, lebar: [awal, akhir], dx, dy, miring, pandang, pakai: "cambuk"}]`. Tiap baris adalah potongan baru dan `t` memakai waktu aksi. Pola yang bekerja: lebar sekali, mata, lebar; potong tepat sebelum kena; miring searah serangan; `cambuk` hanya sekali-dua per pertarungan. Mengaktifkan `bidik` juga menyalakan kabur gerak, garis kecepatan, dan frame kilat (tinta lalu warna terbalik) pada hantaman berkekuatan 1 ke atas.

**Gerak halus 24 fps (bawaan untuk semua video baru)**, dipasang di tingkat episode:
- `kaburGerak: 1`: frame yang memuat gerakan cepat dirata-rata dari 4-6 saat di dalam frame itu, seperti rana kamera 180 derajat. Render lebih lama, tetapi tidak patah-patah.
- `lebur: 0.34`: peralihan antaradegan; adegan lama tetap bergerak selagi memudar. Jangan membuat peralihan dari gambar beku di luar mesin, karena terlihat tersendat. Beri `potong: 1` pada adegan yang memang harus langsung berganti.
- Jangan memakai `duaan: 1` (pose ditahan 2 frame) kecuali diminta: penonton membacanya sebagai patah-patah.
- Hantaman ringan mengalir tanpa jeda; hantaman berat melambat sekejap, bukan membeku. Atur sendiri lewat `lakon.lambat`.

**Latar menyala** `sorot: [{"t0":5.18,"t1":5.44,"w":"#ff5a1e","k":0.88,"garis":0.7,"masuk":0.03}]` pada adegan: latar menjadi satu warna, tokoh tetap utuh. `t0`/`t1` memakai waktu aksi, mulai tepat di hantaman. Pakai untuk hantaman puncak saja, sekali per lawan.

**Bunyi otomatis**: `node scripts/laga.mjs episode.json hasil.json` membaca koreografi lalu memasang bunyi langkah, ayunan, elakan, dan hantaman tepat pada waktunya. Jalankan ulang setiap koreografi berubah; bunyi yang dipasang tangan tidak tersentuh. Nama bunyi: `hantam_ringan hantam hantam_berat desing desing_berat kibas gesekan mendarat tapak hisap kilatan denting gemuruh`.

**Hantaman ke tanah** memakai efek `gelegar` {t, x, R}: retakan lebar, bongkahan muncrat, gulungan debu, frame kilat, dan guncangan panjang. Bunyinya otomatis (`gelegar` lalu `tanah_retak`). Kamera harus diam dan memperlihatkan titik hantam sebelum dan sesudah kena; baru sekitar 0,2 detik kemudian boleh berpindah. Perlambat sekejap dengan `lakon.lambat` [[t, t + 0.085, 0.3]].

**Tendangan taekwondo Kai**: `dollyoChagi` (memutar sambil menapak, 0,62 detik, kena di 0,24, kuat 0,8) dan `dolkeChagi` (tendangan tornado, putar 360 derajat di udara, 1,45 detik, kena di 0,56, kuat 1,4). Paling enak dirangkai: `dollyoChagi` lalu 0,48 detik kemudian `dolkeChagi` dengan balasan `terbangPutar`. Perlambat putarannya (`lambat` dari 0,24 sampai 0,53 detik setelah mulai, laju 0,55) dan pakai satu bidikan utuh supaya putarannya terbaca.
