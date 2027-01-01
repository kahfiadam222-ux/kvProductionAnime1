STANDAR KUALITAS ANIMASI ANIME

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

Ini adalah aturan tetap untuk menyempurnakan animasi saya, bukan perintah membuat video. Jangan membuat apa pun hanya karena membaca teks ini. Simpan sebagai standar, lalu terapkan setiap kali saya meminta animasi dibuat, diperbaiki, atau dinilai.

CARA MENERAPKAN
1. Pertahankan cerita, desain karakter, durasi, rasio, teknologi, dan audio saya. Jangan mengubahnya tanpa izin.
2. Untuk animasi yang sudah ada, periksa frame dan kodenya dulu, lalu cari pelanggaran aturan yang paling merusak kualitas.
3. Perbaiki dengan urutan: pose dan siluet, timing, gerak tubuh, kamera, garis dan warna, lalu efek. Jangan menutupi gerak yang lemah dengan efek.
4. Perbaiki bagian yang bermasalah saja; jangan merombak bagian yang sudah bagus.
5. Bandingkan frame sebelum dan sesudah. Batalkan perubahan yang tidak membuat hasilnya lebih baik.
6. Ikuti mode gaya yang saya sebut: MAPPA, NARUTO, ONE PIECE, atau CAMPURAN. Jika belum saya sebut, tanyakan.

100 ATURAN

A. FONDASI TEKNIS
1. Timeline dasar 24 fps; semua durasi dihitung dalam frame.
2. Buat fungsi render(frame) deterministik: frame yang sama selalu menghasilkan gambar yang sama.
3. Gunakan random ber-seed; jangan panggil Math.random() di dalam render.
4. Pisahkan clock karakter, efek, dan kamera agar masing-masing punya laju gambar sendiri.
5. Susun layer: langit, latar jauh, latar tengah, karakter, efek, latar depan, komposit, teks.
6. Bangun karakter dari rig berhierarki: panggul, tulang belakang, dada, leher, kepala, lengan, tungkai.
7. Gambar bentuk dengan kurva Bezier; jangan menyusun tubuh dari kotak dan lingkaran polos.
8. Simpan pose sebagai data (sudut, posisi, bentuk), bukan angka yang tersebar di kode.
9. Simpan warna, tebal garis, dan timing dalam satu objek konfigurasi.
10. Sediakan kontrol putar, jeda, maju per frame, dan lompat ke shot untuk pemeriksaan.

B. TIMING DAN SPACING
11. Animasikan karakter "on 2s" (12 gambar/detik) sebagai standar.
12. Pakai "on 1s" (24 gambar/detik) hanya untuk aksi puncak, lari cepat, atau gerak memutar.
13. Pakai "on 3s" (8 gambar/detik) untuk dialog, napas, dan gerak tenang.
14. Kamera selalu bergerak "on 1s" walau karakter "on 2s".
15. Jangan pakai interpolasi linear untuk tubuh; gunakan ease-in, ease-out, atau tabel spacing manual.
16. Susun setiap aksi: antisipasi 6-10 frame, serangan 2-4 frame, tahan 6-12 frame, pemulihan 8-14 frame.
17. Semakin kuat serangan, semakin panjang antisipasi dan semakin pendek ayunannya.
18. Lompati inbetween pada serangan tercepat; cukup pose awal, satu smear, dan pose akhir.
19. Beri hit-stop 3-6 frame saat benturan; bekukan kedua karakter, efek tetap bergerak.
20. Saat pose ditahan, gunakan moving hold: geser 1-2% agar gambar tidak mati.
21. Kontraskan tempo: setelah 2-3 aksi cepat, beri jeda diam minimal 12 frame.
22. Lewati pose akhir 5-10% (overshoot), lalu kembali dalam 3-5 frame.

C. POSE DAN GERAK TUBUH
23. Setiap pose kunci harus terbaca sebagai siluet hitam polos.
24. Tentukan satu line of action berbentuk C atau S untuk tiap pose.
25. Mulai gerak dari panggul, lalu dada, bahu, siku, dan terakhir tangan.
26. Miringkan bahu dan panggul ke arah berlawanan agar pose punya kontras.
27. Hindari pose simetris, kecuali untuk kesan sakral, kaku, atau mengintimidasi.
28. Tunjukkan berat: lutut menekuk saat mendarat dan kaki penumpu tidak bergeser.
29. Kunci telapak kaki di tanah dengan IK selama menapak.
30. Semua gerakan sendi mengikuti busur, bukan garis lurus.
31. Rambut, kain, dan aksesori terlambat 2-4 frame dari tubuh, dari pangkal ke ujung.
32. Gunakan smear 1-2 frame pada gerak tercepat: bentuk memanjang atau anggota tubuh berganda.
33. Pakai foreshortening: tangan atau kaki yang mendekati kamera diperbesar 1,5-3 kali.
34. Siklus lari 8 gambar: kontak, turun, lewat, naik untuk tiap kaki, dengan tubuh condong 15-30 derajat.

D. GARIS DAN WARNA
35. Garis luar bervariasi: tebal di sisi bayangan dan tumpuan, tipis di sisi cahaya.
36. Garis dalam 40-60% dari tebal garis luar.
37. Tambah getaran garis 0,5-1 px, berubah tiap gambar baru, bukan tiap frame.
38. Gunakan cel shading: warna dasar, satu bayangan tegas, dan satu highlight.
39. Batas bayangan harus keras dan mengikuti bentuk; jangan pakai gradien lembut di kulit atau kain.
40. Geser hue bayangan ke arah biru atau ungu; jangan hanya menggelapkan warna dasar.
41. Tetapkan satu sumber cahaya utama per shot dan konsisten di semua layer.
42. Tambahkan rim light tipis agar karakter terpisah dari latar.
43. Batasi palet: 3 warna utama per karakter dan satu warna aksen untuk energinya.
44. Latar bertekstur lukisan dan lebih rendah kontrasnya daripada karakter.

E. WAJAH DAN AKTING
45. Mata memimpin: arah pandang berubah 2-4 frame sebelum kepala bergerak.
46. Gambar mata berlapis: garis bulu mata atas tebal, iris, pupil, bayangan kelopak, 1-2 kilau.
47. Kedip 4-6 frame dan acak jaraknya 2-5 detik.
48. Dialog cukup 3-5 bentuk mulut, "on 3s", mengikuti suku kata.
49. Alis, mata, dan mulut harus menunjukkan emosi yang sama, kecuali karakter sedang berpura-pura.
50. Saat terkejut, kecilkan iris 20-40% dan tahan diam 6-10 frame.
51. Saat marah, turunkan alis, gelapkan area mata, dan tambah garis tegang secukupnya.
52. Beri reaksi lawan atau penonton setelah aksi besar agar dampaknya terasa.

F. KAMERA DAN KOMPOSISI
53. Setiap shot punya satu tujuan: informasi, emosi, atau dampak.
54. Buka adegan dengan establishing shot 36-60 frame agar ruang jelas.
55. Variasikan ukuran shot; hindari dua shot berurutan dengan ukuran dan sudut sama.
56. Jaga arah layar dan aturan 180 derajat; langgar hanya untuk efek disorientasi.
57. Gunakan low angle untuk kuasa, high angle untuk lemah, dutch angle 8-20 derajat untuk tegang.
58. Beri parallax minimal 3 kedalaman saat kamera bergerak.
59. Kamera mengejar aksi dengan keterlambatan 2-4 frame, tidak menempel sempurna.
60. Snap zoom 4-6 frame untuk penekanan, lalu tahan.
61. Whip pan 5-8 frame dengan blur searah untuk berpindah antara dua aksi.
62. Potong di tengah gerakan (match on action) agar sambungan mengalir.
63. Percepat potongan menuju klimaks, misalnya 48, 36, 24, lalu 12 frame, kemudian satu shot panjang.
64. Tempatkan subjek di sepertiga layar dan sisakan ruang di arah geraknya.

G. BENTURAN DAN EFEK
65. Sisipkan 1-3 impact frame pada pukulan utama saja: hitam-putih atau warna terbalik dengan garis kasar.
66. Batasi kilatan layar penuh maksimal 3 kali per detik demi keamanan penonton fotosensitif.
67. Guncangan kamera 8-24 px, meluruh dalam 8-14 frame; besarnya sebanding dengan tenaga.
68. Speed line mengarah ke titik fokus atau searah gerak, dengan panjang dan tebal acak.
69. Efek digambar tangan: bentuk runcing yang berubah tiap 2 frame, bukan partikel bulat generik.
70. Ledakan berurutan: kilat, bola api, gelombang kejut, asap menggulung, lalu serpihan jatuh.
71. Asap memakai bentuk cel dua atau tiga nada, membesar lalu pecah dari dalam.
72. Serpihan punya 3 ukuran, berputar, tunduk pada gravitasi, dan beberapa melintas dekat kamera.
73. Petir dan listrik digambar ulang tiap 1-2 frame dengan cabang tidak beraturan.
74. Aura berlapis: inti terang, warna utama, tepi gelap, dan percikan bergerak naik.
75. Efek harus memengaruhi dunia: cahaya mengenai karakter, debu terangkat, tanah retak, kain tertiup.
76. Efek tidak boleh menutupi pose kunci; buka siluet minimal 4 frame.

H. MODE MAPPA (sinematik, gelap, berat)
77. Pakai palet desaturasi dengan satu aksen jenuh; hitam tetap menyimpan detail.
78. Komposit tebal: bloom halus, kabut volumetrik, grain 3-6%, dan depth of field.
79. Kamera terasa genggam dan mengitari aksi, dengan rotasi latar berperspektif.
80. Koreografi realistis: tangkis, raih, jatuh, dan manfaatkan benda sekitar.
81. Tambah detail tubuh pada close-up: urat, kerutan kain, keringat, dan napas berat.
82. Gunakan diam dan suara lingkungan sebelum ledakan aksi.
83. Cahaya praktis seperti lampu jalan, neon, dan jendela membentuk siluet karakter.

I. MODE NARUTO (lincah, ninja, energi)
84. Pertarungan jarak dekat berantai: 3-5 pukulan cepat, tangkisan, lalu satu serangan penutup.
85. Bentuk tubuh boleh terdistorsi pada aksi puncak demi aliran gerak, lalu kembali ke model.
86. Lompatan ninja: jongkok, lenyap dalam garis gerak, muncul di pijakan berikutnya dengan debu.
87. Rangkaian isyarat tangan rancangan sendiri, 3-6 pose, masing-masing 3-5 frame dengan tahan di akhir.
88. Energi berputar: spiral, pusaran, dan angin yang menarik debu ke pusat.
89. Teknik khusus didahului jeda, close-up mata, pengumpulan energi, lalu pelepasan.
90. Selipkan kilas balik singkat 24-48 frame dengan warna pudar pada titik emosional.

J. MODE ONE PIECE (elastis, ceria, berlebihan)
91. Squash & stretch 20-50% dengan volume tetap: melebar berarti memendek.
92. Proporsi karakter ekstrem dan kontras: raksasa, kurus, bulat, atau berkaki panjang.
93. Ekspresi komedi maksimal: mata melotot, rahang jatuh, gigi besar, tahan 8-12 frame.
94. Pukulan besar: tarik jauh ke belakang, tahan, lepaskan memanjang, lalu lawan terpental jauh.
95. Warna cerah jenuh, langit biru, awan bergumpal besar, dan garis luar tebal.
96. Tampilkan judul jurus dengan tipografi kuas besar yang masuk dalam 4-6 frame.
97. Perbesar skala dunia: ombak, bangunan, dan awan ikut terdorong oleh tenaga serangan.

K. KUALITAS DAN KEASLIAN
98. Semua karakter, kostum, simbol, nama, dan jurus harus orisinal; ambil prinsip geraknya, jangan tiru tokoh atau adegan yang ada.
99. Render contoh frame di awal, puncak, dan akhir tiap shot; perbaiki anatomi rusak, garis putus, objek tembus, dan siluet tak terbaca.
100. Utamakan kejelasan: jika sebuah efek tidak memperkuat cerita, emosi, atau dampak, hapus.

ATURAN PRIORITAS
- Permintaan saya mengalahkan aturan gaya, kecuali aturan 66 dan 98 yang mutlak.
- Aturan A-G dan K selalu berlaku. Aturan H, I, J hanya berlaku pada shot dengan mode tersebut.
- Jika bertentangan, aturan mode mengalahkan aturan umum.
- Pada CAMPURAN, pakai satu mode per shot dan jaga desain karakter tetap sama.

LAPORAN SETELAH MENGERJAKAN
Sebutkan singkat: apa yang diperbaiki, nomor aturan yang dipakai, dan aturan yang belum terpenuhi beserta alasannya.

---

# Catatan penerapan di mesin ini

Bagian di atas ditulis pemilik proyek dan dipakai apa adanya. Catatan ini hanya menjelaskan kaitannya dengan mesin dan arahan yang lebih dulu ada.

**Angka lama yang digantikan standar ini:** badan condong saat lari 15-30 derajat (dulu 30-45); hit-stop 3-6 gambar (dulu 2-4); impact frame 1-3 gambar (dulu 1); guncangan kamera 8-24 px meluruh 8-14 gambar (dulu 3-5); kedip 4-6 gambar (dulu 2); tahan pose 6-12 gambar (dulu 4-6).

**Arahan pemilik yang tetap menang atas aturan gaya:** efek unsur terlihat seperti api, air, dan asap sungguhan, bayangan musuh tetap asap (aturan 69 dan 71 mengikuti ini); tokoh tetap stick tabung; aura baru muncul mulai evolusi 2; badan tidak miring ke samping saat mengayun senjata, hanya kamera; genggaman pas; tidak ada objek memotong objek lain; tangan tidak menutupi wajah saat bicara.

**Mode yang dipilih pemilik: MAPPA dan NARUTO, satu mode per bidikan.** MAPPA untuk dialog, tegang, dan puncak yang berat; NARUTO untuk kejar-kejaran, lompatan, dan pertukaran pukulan cepat. ONE PIECE tidak dipakai kecuali diminta.

**Aset:** pakai versi terbaru bila hasilnya lebih bagus; bila tidak, pertahankan yang lama.

**Opsi mesin untuk adegan `drone`** (`engine/jelajah/gaya_anime.js`, `engine/lari_anime.js`): `gerakAnime: 1` (pose per 2 gambar saat aksi, per 3 saat diam; kamera tetap tiap gambar), `irama: [[t0,t1,n]]` (lama tahan pose per bagian), `sakuga: [[t0,t1]]` (sama dengan `irama` n = 1), `henti: [[detik, gambar]]` (hit-stop, otomatis dari `guncang` yang besar), `gambarBentur: [[detik, warna, [x,y], jumlah, mode]]` (impact frame), dan pada pose tokoh `lari: "sprint" | "ninja" | "pedang" | 0`, `faseLari`, `seret: [[t0,t1]]`, `besarKL`/`besarKR` (kaki membesar ke lensa).

**Gambar per detik (arahan pemilik, mengalahkan angka on 2s/3s di atas).** Tokoh 8-12 gambar per detik saat aksi, adegan tenang 4-8, dan 24 hanya sesaat pada pukulan kena, elakan, atau kibasan kamera. Jangan menaikkan rata. Atur dengan `irama: [[t0, t1, n], ...]` (n = 1: 24, 2: 12, 3: 8, 4: 6, 6: 4 gambar/dtk; di luar rentang: aksi 2, diam 3). Latar, kamera, debu, asap, dan kain warga tetap mulus seperti CGI: tulis `"fps": 60` pada episode. Smear anggota badan dan bilah, badan yang tertarik saat melesat, dan garis gerak saat berlari dibuat otomatis tepat saat gambarnya berganti, tanpa menambah durasi. Bila benturan memakai impact frame, letakkan satu gambar setelah detik kena supaya smear-nya sempat terlihat.

**Sebelum render penuh: timing chart dan onion skin.** `python3 scripts/lembar_waktu.py episode.json keluar/` mencetak lama tahan tiap gambar dan memberi tahu bila pose mundur; lalu `node scripts/drone.mjs keluar/onion.json --lihat keluar/png --ukuran 270x480 --pekerja 4` dan `python3 scripts/lembar_waktu.py episode.json keluar/ --gabung` menumpuk siluet pose berurutan. Perbaiki siluet dan ritme tahan di tahap ini.

**SFX:** satu bunyi per gerakan, dipasang di detik kejadiannya; bunyi ayunan dimajukan sebesar `puncak` di `aset/sfx_ai/katalog.json` supaya puncaknya jatuh tepat di gerakan. Dibuat dengan model Sound Effects v3 ElevenLabs. Kering, pendek, tanpa gema. Pencampur suara tidak menambahkan gema kecuali episode menulis `"ruang"`.

## Pelajaran dari rekaman acuan (diukur gambar demi gambar)

| Gerak | Yang dilakukan animatornya | Cara memakainya di mesin |
|---|---|---|
| Jalan | bahu melawan pinggul, siku menekuk saat tangan maju, kepala menyusul badan | otomatis bila aktor memakai `lari: 'sprint'`; laju 1,2-1,4 m/dtk |
| Lari ngebut | badan condong 45 derajat, kepala tetap menatap depan, kaki belakang terulur panjang | `lari: 'ngebut'`, `'ninja_ngebut'`, `'pedang_ngebut'`; lari biasa tetap 15-30 derajat |
| Bicara | mulut dan pose 12 gambar/dtk; badan ganti sikap tiap frasa lalu diam; tangan tidak menutup wajah | `bicara` + `laku` dengan perpindahan 4-6 gambar, tahan di antaranya |
| Pukul | ancang ditahan 4-5 gambar per pose, lalu kepalan membesar ke lensa sudut lebar | potong ke kamera fov 80-90 dekat kepalan, `besarR: .75` ke atas otomatis memakai kepalan bersih (`Tangan.dekat`) |
| Pedang | tahan 1 dtk, lenyap jadi garis, debu meledak, muncul di belakang lawan, lawan terbelah terlambat 0,8 dtk | `hilang`/`muncul` di dua bidikan + `irama` 6 lalu 1 |
| Akrobat senjata | satu bidikan tanpa potongan: salto di atas senjata, menunduk, balas | `r` untuk salto, `lompat` memakai `'cepat'` naik dan `'masuk'` turun |
| Jatuh dan puing | tokoh kecil di ruang luas, kamera ikut berputar, pijakan bergerak | `benda` jenis `puing`; pijakan memakai `isi: {datar: 1}` |
| Lari satu kali ambil | wajah dekat, kamera mundur makin jauh, lebar, miring, lensa makin melengkung, puing runtuh di belakang | `lensa: [[detik, 0-3]]` (mata ikan), fov 52 ke 98, miring sampai -26 |

- Puing jangan melintasi garis antara kamera dan tokoh.
- Kamera pada bidikan lari satu kali ambil tidak pernah berhenti; hanya pose tokoh yang patah-patah 12 gambar/dtk.
- Sapuan bilah meruncing ke belakang dan tidak muncul saat bilah hanya diangkat.

## Aset Poly Haven (CC0)
`python3 scripts/polyhaven.py cari KATA`, lalu `model NAMA` memasang benda yang dipakai dengan `jenis: 'ph_NAMA'`; `tekstur NAMA --untuk batu|kayu|tanah` mengganti relief permukaan peta (`--lepas` untuk kembali). Pilih model di bawah 60.000 segi. Tidak ada model rumah kampung di sana: rumah tetap buatan mesin dengan tekstur Poly Haven.

## Aturan terbaru: tidak patah-patah (mengalahkan tahan pose 8-12)
Semua tokoh dan semua gerakan memakai pose 24 gambar/dtk, dan perpindahan badan selalu mulus mengikuti video 60 fps. Ini bawaan mesin; `irama` diabaikan. Tahan pose bergaya 8-12 hanya bila diminta, dengan `patah: 1` pada bidikan. Pasang `"fps": 60` pada episode.

## Peta Poly Haven (17 wilayah)
- Pohon: `engine/model/pohon.js` `JENIS` menentukan model, tinggi, dan warna daun tiap jenis pohon wilayah. Bentuk dan kulit batang asli, warna mengikuti wilayah.
- Tekstur: 12 lapis relief di `engine/model/polyhaven/*.jpg`; ganti dengan `python3 scripts/polyhaven.py tekstur NAMA --untuk tebing|balok|bata|papan|kulit|genteng|ijuk|plester|tanah|rumput|pasir|salju`.
- Benteng batu: hanya wilayah berpenguasa; mengapit istana, gerbang di jalan masuk, tidak menutupi muka istana.
- Tanaman kecil dan perabot jalan: `tanaman()` dan `PERABOT` di berkas yang sama.
- Kaki yang menapak dikunci di tanah selama badan maju mulus (drone.js), jadi telapak tidak bergetar.
