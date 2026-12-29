# Aset lingkungan 3D (tanpa tokoh)

Semi-realistis, satuan meter, sumbu Y ke atas. Semua model dan tekstur dibuat dari kode di `_alat/`, tanpa gambar pihak lain.

| Folder | Isi | Animasi |
|---|---|---|
| `rumput_tanah/` | tile 4 x 4 m: tanah bergelombang, kerikil, rumput | `angin`, 4 detik, loop |
| `batu/` | 4 batu: bongkah, tebing, lempeng, runcing | diam |
| `pegunungan/` | 3 lapis gunung dengan hutan dan kabut | diam |
| `langit/` | kubah gradasi dan kubah awan | `awan_bergeser`, 480 detik, loop |

![gabungan](pratinjau_gabungan.png)

## Membuat ulang
    cd _alat && for f in rumput batu gunung langit; do python3 $f.py; done
    node pratinjau.mjs <folder node_modules/three>

Butuh Python (numpy, scipy, Pillow), Node, Playwright, dan paket npm `three`.
