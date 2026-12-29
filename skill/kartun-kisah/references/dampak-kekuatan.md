# Dampak kekuatan ke lawan

Tambahkan `"dampak": 1` pada `lakon`. Serangan terakhir tiap jurus lalu memberi efek ke lawan (`engine/dampak.js`): gerak korban dan gambarnya. Matikan untuk satu jurus dengan `"dampak": false` pada urutan.

| Petarung | Efek |
|---|---|
| guntur | menyetrum |
| bara | membakar |
| bayu | menghempas, lawan berputar |
| tirta | menggulung dan menenggelamkan |
| rimba | akar mengikat dan mengangkat |
| upas | meracuni |
| wira | tanah menjepit |
| salju | membekukan |
| surya | menyilaukan |
| malam | tangan bayangan mencengkeram |
| kawah | magma meletus |
| dalang | benang mengendalikan |
| baja | gelombang kejut |
| mira | pasif: memantulkan serangan ke penyerang |
| liuk | pasif: serangan meleset, penyerang kebingungan |
| gema | meniru efek milik lawan |

## Digambar dengan three.js
Semua efek di atas, juga efek jurusnya (jejak api, barisan es, akar, retakan, sabit angin, panah cahaya, dan lainnya), dirender three.js di dalam kamera adegan yang sama. Berlaku pada latar `dunia:<wilayah>`, karena efek membaca kedalaman pelatnya: api tertutup bangunan di depannya, lantai benar-benar retak, beku, hangus, atau tergenang. Pada latar tanpa kedalaman, efek jurus memakai gambar datar yang lama dan efek dampak tidak muncul.

| Berkas | Isi |
|---|---|
| `engine/efek3d.js` | kamera, cahaya, volume (api, asap, kabut), lantai, penggabungan ke gambar |
| `engine/efek3d_unsur.js` | resep 13 unsur ditambah pantulan dan luput |
| `engine/efek3d_jurus.js` | efek milik jurus |
| `engine/busur3d.js` | busur: gagang di telapak kiri, tali ditarik jari kanan, lengan melentur, tali lurus saat lepas |

Yang masih gambar datar: kilau bilah, bunyi "klik" sarung, bayangan kembar, tali dalang, dan lilitan rantai, karena menempel pada rangka tokoh.

## Gelombang kejut
Evolusi 2 dan 3 menambah efek `gelombang`: dinding debu dan unsur berlari di tanah, udara ikut melengkung. Jari-jarinya 4,2 m pada evolusi 2 dan 7,5 m pada evolusi 3. Cahaya unsur di tanah dibatasi di `engine/efek3d.js` supaya latar terang tidak silau.

## Luas menurut evolusi
`bentuk` penyerang (atau pemakai pasif) menentukan jangkauan. Evolusi 1 hanya di sekitar lawan, evolusi 2 sebagian arena, evolusi 3 mengubah seluruh lingkungan sampai langit:

| Unsur | Evolusi 3 pada lingkungan |
|---|---|
| petir | awan badai menutup langit, sambaran beruntun ke seluruh wilayah |
| api | api menjalar ke bangunan, asap hitam, lantai membara |
| angin | puting beliung raksasa mengangkat batu dan papan |
| air | tsunami di belakang arena, tanah terendam |
| tanah | tebing batu mencuat sampai kejauhan, lantai pecah |
| es | gletser tumbuh, bangunan membeku, badai salju |
| cahaya | langit terbuka, berkas cahaya turun di banyak tempat |
| gelap | gerhana, tentakel raksasa, lantai menghitam |
| alam | pohon raksasa tumbuh, lumut menutup bangunan |
| magma | bumi terbelah, semburan lava, hujan batu api |
| racun | lautan kabut dan genangan racun |
| benang | ratusan benang dari langit mengangkat puing |
| kuat | kawah, batu beterbangan, dinding debu |
| cermin | dunia pecah menjadi kepingan cermin |
| lentur | badai kelopak dan pita sutra |

Menambah resep: `daftarUnsur({ nama: { bangun, gerak, vol, kotak, lantai, ... } })`. Sesudah mengubah shader, render beberapa gambar diam (`--still`) dan baca galat di konsol; shader yang gagal hanya membuat efeknya hilang, bukan menghentikan render.

## Catatan
- Saat menyerang sendiri, mira dan liuk tidak memberi efek tambahan; keduanya hanya bekerja saat diserang.
- Contoh lengkap: `contoh/dampak_kekuatan.json` (16 petarung, evolusi 1 dan 3).
