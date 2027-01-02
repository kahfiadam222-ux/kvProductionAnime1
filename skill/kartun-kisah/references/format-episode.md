# Format episode.json

Untuk gaya kartun kisah. Gaya pertarungan (`"gaya":"sinema"`) memakai bagian 1, 2, dan 6 di sini, sisanya di `sinema.md`.

Isi: 1 Tingkat atas, 2 Waktu, 3 Kamera, 4 Tokoh, 5 Benda, 6 Bunyi, 7 Tokoh baru, 8 Resep

## 1. Tingkat atas
```json
{"nama":"ep01","watermark":"@kv1media","vo":{"suara":"klon","tempo":1.0,"langkah":16},
 "naskah":[{"id":"a","suara":"klon","teks":"Kalimat dengan *aksen* kuning.","jeda":0.3,"ucapan":"ejaan fonetis (opsional)"}],
 "durasi":"@f.akhir+1.5","adegan":[...]}
```
`vo.suara` bawaan adalah `"klon"` (klon suara narator asli video `@kv1media` lewat `scripts/klon_suara.py` + `aset/suara_narator/`; tersedia juga `"klon_narator"`, `"klon_kai"`, `"klon_kenshin"`, `"klon_kyui"`, `"klon_ayah"`, `"klon_mika"`, `"klon_kroll"`, `"klon_tegang"`, `"klon_emosi"`, `"klon_dalam"`, atau Supertonic `"M1"`..`"M5"` / `"F1"`..`"F5"`).
Opsional: `fps` (30; sinema 24), `lebar`/`tinggi` (1080x1920), `gayaSubtitle` {ukuran,y,warna,aksen,garis}, `tanpaSubtitle`, `motionBlur` / `kaburGerak` (0-1), `musik` {bpm,seed}, `musikDb` (-19), `sfxDb` (-9), `jedaAwal`, `watermarkY` (0.145), `tajam` (0.35, ketajaman garis), `jenuh` (1, kepekatan warna), `jumlahCek` (12, jumlah frame di lembar cek).
`id` baris: huruf, angka, garis bawah.

## 2. Waktu
Di dalam adegan, angka = detik sejak adegan itu mulai. String = jangkar ke suara:
`"@b"` awal baris b, `"@b.akhir"`, `"@b:kata"` saat kata itu diucapkan (kemunculan pertama), semuanya boleh ditambah `+0.3` atau `-0.1`.
Pakai jangkar untuk semua yang harus kena kata; angka hanya untuk gerak bebas. `mulai` adegan biasanya `"@id-0.12"` supaya gambar mendahului suara sedikit. Kunci harus urut waktu, jadi hati-hati mencampur angka dan jangkar.

## 3. Adegan dan kamera
```json
{"set":"pasar","mulai":"@c-0.12","kedip":0.2,"guncang":[{"t":"@f","kuat":1}],
 "kamera":[{"t":0,"dari":[0,2.2,7.6],"ke":[0,1.5,0],"fov":42},
           {"t":"@c.akhir","dari":[0.1,1.6,4.6],"ke":[0,1.35,0],"fov":42,"gerak":"keluar"}]}
```
Set: `pasar`, `pendopo`, `arsip`, `arena`, `polos`. Satuan meter; x kanan, y atas, z ke arah kamera.
`gerak` ada di kunci tujuan: `halus`, `keluar`, `cambuk` (whip pan), `linear`, `pantul`. `kabur` 0-1 = kedalaman fokus; `fokus` = jarak fokus (bawaan: titik `ke`); `miring` radian; `genggam` 0 mematikan goyangan kamera.

| Ukuran gambar | z kamera | y kamera / y ke |
|---|---|---|
| Lebar, seluruh set | 6.5-7.6 | 2.0 / 1.5 |
| Dua tokoh penuh | 4.6-5.2 | 1.6 / 1.35 |
| Satu tokoh, pinggang ke atas | 2.7-3.3 | 1.45 / 1.2-1.3 |
| Wajah atau papan | 1.8-2.3 | 1.35 / 1.2 |

Dua tokoh berdampingan: x -0.6 dan 0.6. Dinding set arsip ada di x ±3.4; jaga kamera di dalamnya.

## 4. Tokoh
```json
{"id":"jaka","bicara":["b"],"kunci":[
  {"t":0,"x":2.3,"z":0,"pose":"diam","eks":"datar"},
  {"t":1.7,"x":0.6,"pose":"dagu","eks":"bingung"},
  {"t":"@b:juga","pose":"angkat","eks":"kaget","lompat":0.16}]}
```
Nilai yang tidak ditulis diwarisi dari kunci sebelumnya. Kalau kunci berikutnya punya `x`/`z` berbeda, tokoh berjalan ke sana sepanjang jeda itu; tahan posisinya dengan menulis kunci ber-`x` sama tepat sebelum bergerak.
- id: `jaka`, `sari`, `karto` (blangkon), `tini` (sanggul), `willem` (helm tropis), `bimo` (anak, peci)
- pose: `diam pinggang tunjuk dagu angkat buka sembah lambai pegang sodor tepuk`
- eks: `datar senang tertawa marah kaget sedih bingung licik`
- lain: `hadap` -1..1 (geser wajah), `lirik` -1..1, `balik` true (cermin; jangan dipakai saat memegang tulisan), `tampil` false, `lompat` meter, `bicara` [id baris atau [mulai,akhir]] untuk gerak mulut

Ekspresi `datar` adalah lelucon utama gaya ini: pakai sebagai keadaan awal, lalu pecahkan dengan satu ekspresi besar pas di kata kunci.

## 5. Benda (di `benda` pada kunci; `null` untuk melepas)
`{"jenis":"papan","teks":["BARIS 1","BARIS 2"],"coret":[0],"tulisDari":"@e.akhir","tulisLama":0.8}` (pose `pegang`), `surat` (sama), `gulungan`, `cangkir`, `hp`, `pensil`. `tulisDari` membuat tulisan muncul huruf demi huruf. `w`, `h`, `ukuran` opsional.

## 6. Bunyi
`"sfx":[{"t":"@f","n":"tada","g":0.8}]`. Nama: `wus` (pindah kamera), `pop` (muncul), `ting` (ide), `duk` (hentakan), `langkah`, `tulis`, `boing`, `gong`, `jengjeng`, `krik` (canggung), `tada`. Dua atau tiga per adegan sudah cukup.

## 7. Tokoh baru
```json
"tokoh":{"petani":{"skala":1,"rambut":{"gaya":"caping","warna":"#d9b36a"},"muka":{"kumis":"#3a2c30"},
  "baju":{"jenis":"celemek","warna":"#7a8f4a","warna2":"#3f5f8a"},"kaki":"#5b3a28"}}
```
gaya rambut: `ombak hijab blangkon sanggul helm peci caping pendek`. jenis baju: `lurik tunik beskap kebaya jas kemeja celemek` (beskap, kebaya, dan kemeja perlu `kain`). muka: `kumis jenggot kacamata` (warna), `kerut` true. `bulu` true = bulu mata, `alis` = warna.

## 8. Resep
- **Cambuk antaradegan**: kunci kamera pertama mulai miring ke samping, 0,5 detik kemudian `gerak:"cambuk"` ke posisi utama, ditambah sfx `wus`.
- **Pengungkapan**: tahan close-up wajah `datar`, jeda baris 0,5-0,7 detik, tulisan muncul, lalu kamera mundur cepat bersama `tada`.
- **Bukan ini, bukan itu**: satu cambuk kiri-kanan per "bukan".
