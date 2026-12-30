# Laga bebas: berpindah tempat, dari wujud normal sampai evolusi 3

Petarung tidak lagi berdiri di satu garis. Arena punya kedalaman, tiap wilayah punya tiga titik laga, dan setiap petarung punya tiga jurus berpindah tempat yang mengikuti senjata serta unsurnya.

## Titik laga
| Latar | Tempat |
|---|---|
| `dunia:<wilayah>` | jalan utama |
| `dunia:<wilayah>@b` | bagian lain kota |
| `dunia:<wilayah>@c` | pelataran tinggi di atas kota |

Titik diatur di `engine/dunia/titik.js`. Tanah yang berbukit diratakan dengan `rata` (jari-jari meter), kalau tidak petarung tertutup gundukan. Tiap titik dipanggang sekali, sekitar satu menit. Bila benda depan menutupi petarung, geser `x` kedua petarung.

## Jurus
Berlaku untuk 16 petarung (`engine/lincah.js`):

| Jurus | Isi |
|---|---|
| `terobos` | datang dari jauh sambil memutar lewat kedalaman |
| `alir` | rangkaian dua sampai lima serangan yang menyambung |
| `udara` | serangan dari atas |
| `kelebat` | lenyap lalu muncul di empat titik: samping, belakang, atas, depan (hanya guntur, mira, malam, bayu, surya, gema) |

`kelebat` ada di `engine/kelebat.js`. Pergantian pose terjadi selagi badan tak terlihat, dan efek `kelebat` memberi letupan unsur di tiap titik supaya mata penonton tahu ke mana harus melihat.

Contoh sifatnya: guntur berpindah sekejap, bara menyeret golok, bayu melayang, tirta berselancar, wira dan kawah melompat lalu menghantam, salju meluncur melengkung, surya menembak sambil bergerak, malam lewat bayangan, rimba bertumpu tongkat, mira pindah lewat pantulan, upas dan dalang berayun, baja menyusup zig-zag, liuk berputar kapoera, gema memakai gerak lawannya.

Jurus menerima `lv` (0 sampai 3). Tulis kedalaman sebagai `dl: [[t, meter, gerak]]`: minus menjauh dari penonton, plus mendekat. Kembalikan ke 0 sebelum `kena`, supaya senjata benar-benar bertemu badan.

## Bertahan dan pindah tempat
`balas` atau `reaksi`: `elakGuling`, `elakKayang`, `elakLompat`, `elakSamping`, `tangkisPutar`, `terlempar`. Untuk pindah titik, akhiri adegan dengan `loncatKeluar` (`arah: 1`), lalu mulai adegan berikutnya dengan `loncatMasuk` dan lakon `{ "x": -3.6, "y": 3.2, "pose": "layang" }`. Bersama `lebur` dan bidikan `cambuk`, perpindahannya terasa satu gerakan.

`{ "t": .5, "siapa": "kiri", "bangkit": 1 }` meledakkan unsur di sekeliling petarung saat ia tiba dengan wujud baru.

## Efek menurut wujud
Efek `alur` (`engine/efek3d_alur.js`, three.js) memberi jejak unsur di jalur badan dan serbuk dari ujung senjata. Tebal dan jumlahnya naik dari wujud normal ke evolusi 3. Efek `dampak` pada wujud normal dikecilkan dan dipendekkan. `"dampak": false` pada satu serangan mematikan efek besarnya, supaya puncak adegan tetap satu.

Contoh lengkap: `contoh/laga_bebas.json` (8 duel, 32 adegan). `contoh/roh_bertarung.json` (8 duel, evolusi 2 lalu evolusi 3) memperlihatkan arwah dan jurus kelebat.

## Pustaka bunyi AI
`"sfxAI": 1` pada episode, lalu jalankan `scripts/laga.mjs` seperti biasa. Benturan tetap memakai rekaman di `aset/sfx`; unsur, roh, kelebat, gelombang kejut, dan suasana kota memakai `aset/sfx_ai`. Pilihan bunyi tiap petarung ada di `CIRI` dan `ROH` (`scripts/laga.mjs`). Puncak bunyi (`puncak` di `aset/sfx_ai/katalog.json`) dijatuhkan tepat pada saat kena, jadi bunyi yang membesar pelan pun tidak terlambat.

Di adegan mana pun bunyi ini bisa dipanggil langsung: `{ "t": 1.2, "n": "ai_pintu_buka", "g": 0.7 }`. Semua kode, arti, dan prompt-nya ada di `katalog.json`. Berkas baru cukup ditaruh sebagai WAV 16 bit 44,1 kHz lalu didaftarkan di katalog.

`"gelegar": 1` (0 sampai 1) memberi pukulan jalur suara sendiri: dentuman diberi harmonik supaya terdengar di speaker HP, bagian renyah diangkat, dan bunyi lain menyingkir sesaat sebelum hantaman. Bersama `sfxAI`, tiap hantaman berlapis: tajam (`pukul_tajam`/`sayat`), `renyah`, lalu `boom`/`dahsyat` dan `puing` untuk yang keras. Tanpa kunci ini pukulan ikut jalur efek biasa.

Efek dicampur kering. `"ruang": 0.13` pada episode menambahkan gema ruang bila memang diinginkan. Langkah lari dipasang satu per satu (`ai_tapak_lari_1` sampai `_4`) tepat saat telapak menyentuh tanah.
