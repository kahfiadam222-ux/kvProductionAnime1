# Gerak fisik (wajib di semua video)

Lapisan di `engine/jelajah/fisika.js`, dipakai renderer dunia 3D (`scripts/drone.mjs`). Aktif otomatis di setiap bidikan.
Matikan hanya bila ada alasan: `fisika: 0` pada bidikan atau pada satu aktor.

## Otomatis, tidak perlu ditulis di naskah

| Teknik | Yang dilakukan |
|---|---|
| Foot planting / foot locking | Telapak yang menapak diam di tanah, badan yang maju. Tidak ada kaki meluncur. |
| Counter rotation | Bahu berputar berlawanan dengan pinggul saat melangkah. |
| Overlapping action | Tangan menyusul badan (ditambah rantai pinggul-dada-kepala dan kain yang sudah ada). |
| Additive lean | Condong saat mulai bergerak, menahan saat berhenti, miring saat menikung. |
| Hang time | Lompatan (`lompat`) melambat di puncak. Atur dengan `gantung: 0..0.8` per aktor. |
| Landing recovery | Sesudah melayang, lutut menyerap lalu bangkit. |
| Inertialization | Pose yang melompat antar gerak diredam, bukan muncul seketika. |
| Surface normal | Telapak mengikuti tanah yang miring. |
| Keseimbangan | Titik berat badan tetap di atas tumpuan kaki; pinggul yang bergeser, telapak tidak. `seimbang: 0` untuk pose yang sengaja jatuh. |
| Collision | Badan tokoh tidak saling tembus. Yang bergerak yang menghindar. |
| Hit stop | Gambar beku 3-4 bingkai dari `henti`, `guncang` kuat, atau `benturan` (perlu `gerakAnime: 1`). |

## Ditulis di naskah bidikan

```jsonc
// satu pukulan: motion warping + impact reaction + active ragdoll + hit stop + guncang
"benturan": [[1.0, "kai", "pengawal1", 1.5]]   // [detik kena, penyerang, korban, kuat, jarak m (0.72)]

// hanya salah satu bagiannya, pada aktor
"sasaran": [[1.0, "pengawal1", 0.72]]          // motion warping (geser maksimum 0.8 m)
"kena": [[1.0, 1.5, "kai"]]                    // impact reaction; kuat >= 1.3 ikut melangkah menahan jatuh

// surface normal untuk momen khusus (lari di dinding, bertarung di atap curam)
"permukaan": [[0.5, 1.4, [1, 0.3, 0]]]         // [mulai, selesai, arah normal permukaan]

// benda diam yang tidak boleh ditembus
"halangan": [[3.0, 12.0, 0.6]]                 // pada bidikan: [x, z, radius]
// per aktor: "tabrak": 0 (boleh menempel, misalnya berpelukan), "radius": 0.46
```

## Batasnya

- Belum berlaku di adegan studio `sinema` (`engine/koreo.js`, `laga.js`) maupun gambar 2D. Di sana yang ada baru `lakon.henti`, `lambat`, dan gerak luwes bawaan.
- Collision hanya antartokoh dan `halangan`. Dinding, gerobak, dan perabot belum dihitung otomatis.
- Active ragdoll berupa badan dan lengan berpegas yang kembali ke pose. Bukan simulasi tubuh jatuh bebas.
- Video yang sudah jadi tidak berubah. Perlu dirender ulang.

## Periksa

```bash
node --test skill/kartun-kisah/tests/fisika.test.mjs
```
Lalu lihat cuplikan bidikan yang ada jalan, lompat, dan pukulan (`drone.mjs <json> --lihat <folder>`).

## Efek laga (`vfx` pada bidikan, `engine/jelajah/vfx_laga.js`)

`"vfx": [{"jenis": "kena", "t": 1.08, "di": [x, z], "y": 1.2, "r": 0.9, "warna": "#6f8cff"}]`

| Jenis | Kegunaan |
| --- | --- |
| `kena` | bintang cahaya di titik benturan. Jari-jari 0,7 sampai 1,2 m, lebih besar menutupi wajah |
| `listrik` | cabang petir yang merambat dari titik kena |
| `gelombang` | cincin kejut yang rebah mengikuti lekuk tanah. Jangan beri `y` |
| `garis` | garis kecepatan di tepi gambar, hanya untuk satu pukulan puncak |

Semua memudar halus, tidak berkedip. Ragamkan: tangkisan cukup `kena` berwarna bunga api, balasan `kena` + `listrik`, tebasan puncak keempatnya.
Suara satu pukulan puncak ditumpuk: ayunan (0,05 detik sebelum kena), benturan, lalu dentum rendah. Latar suara tiap lokasi ditulis di `latar8.json` (contoh: `video/serial/eps8/skrip/susun8.py`).
