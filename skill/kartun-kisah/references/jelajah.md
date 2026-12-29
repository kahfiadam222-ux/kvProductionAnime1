# Penjelajah dunia 3D

`engine/jelajah.html` membuka 17 wilayah sebagai dunia 3D yang bisa dikelilingi dengan drone atau jalan kaki, di HP maupun laptop. Gunanya mencari sudut kamera, meninjau lokasi, dan mengambil gambar latar.

```bash
cd engine && python3 -m http.server 8000   # lalu buka http://localhost:8000/jelajah.html
```

Alamat `#dlaga` langsung membuka satu wilayah. Untuk dibagikan sebagai halaman, sertakan `jelajah.html` (sebagai `index.html`), `jelajah/`, `dunia/`, dan `lib/` dengan susunan folder yang sama.

## Kendali

- Laptop: W A S D bergerak, E naik, Q turun, seret untuk menoleh, Shift lebih cepat, F ganti drone atau jalan kaki, H sembunyikan tombol.
- HP: geser sisi kiri untuk bergerak, sisi kanan untuk menoleh, tombol Naik dan Turun.
- Menu Tempat memindahkan kamera ke delapan titik (udara, alun-alun, istana atau balai, tempat latihan, rumah, sungai, air terjun, cakrawala). Tiga bangunan bisa dimasuki.
- Menu Kamera: laju, lensa, bingkai 9:16, mengitari sendiri, sembunyikan tombol, grafis hemat. Grafis hemat menyala sendiri kalau gambar tersendat.

## Mengambil gambar

```bash
node scripts/jelajah.mjs hasil dlaga:senja:1 kawah:malam:6
node scripts/jelajah.mjs hasil "dlaga:pagi:5_3.4_20.5_0_3_0" --ukuran 1080x1920 --lensa 50
```

Bentuk permintaan `wilayah:waktu:sudut`. Waktu `pagi siang senja malam`. Sudut: nomor tempat 0-7, `d0`-`d2` untuk interior, atau `x_y_z_tx_ty_tz` dalam meter (letak kamera lalu titik yang dilihat).

## Berkas

| Berkas | Isi |
|---|---|
| `jelajah/utama.js` | aplikasi, kamera, kendali, setelan cahaya per waktu (`PO`) |
| `jelajah/tata3.js` | rancangan kota, jalan, sungai, dan tebing tiap wilayah (`RANCANG`) |
| `jelajah/bangun3.js` | mendirikan wilayah: rumah, pohon, rumput, lampu, percik, burung |
| `jelajah/ciri.js` | pohon dan bangunan khas tiap wilayah (`CIRI`), isi ruangan (`ruang`) |
| `jelajah/bahan3.js` | bahan PBR, air, lahar, langit, cuaca per waktu |
| `jelajah/teknik.js` | flow map, awan volumetrik, boids, planar reflection, color grading |
| `jelajah/pasca.js` | render HDR, emissive bloom, volumetric light, tone mapping |

## Yang mudah salah

- Bahan yang membaca pantulan tidak boleh digambar ke tekstur pantulan itu sendiri. `cermin` menggantinya dengan tekstur kosong selama menggambar.
- Sampel pantulan yang rusak (NaN) menjadi bercak hitam setelah bloom, jadi cahaya keluar dijepit di `bahan3.js`.
- Volumetrik malam di atas .15 membuat gambar pucat.
- Adegan episode masih memakai latar `dunia:` dari `scripts/dunia.mjs`.

## Detail kota
`engine/jelajah/rincian3.js` mengisi alun-alun dan jalan: lapak, bangku, pot, gerobak, tong, peti, lentera, panji, serakan daun atau kerikil, dan 84 warga (34 di HP). Tengah alun-alun dan jalur utara sengaja kosong supaya tokoh bisa berdiri di sana.
Warna akhirnya memakai naskah yang sama dengan video, lihat `tampilan-laga.md`. `scripts/jelajah.mjs` mencetak `GALAT SHADER` bila ada shader yang gagal.
