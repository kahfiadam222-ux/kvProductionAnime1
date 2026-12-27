# Bidikan drone: tokoh 3D di dunia jelajah

Adegan yang punya kunci `drone` digambar di dunia 3D yang sama dengan `engine/jelajah.html`, lalu dipakai sebagai latar film. Subtitle, label, suara, dan pudar silang tetap diurus `sinema.js`.

```json
{"mulai": "@f-0.10", "label": [["@f:bikin", "Kincir air", ""]], "sfx": [{"t": "3.05", "n": "air", "g": 0.7}],
 "drone": {"nama": "irigasi", "jam": "siang", "aktor": [], "benda": [], "kamera": {"kunci": []}}}
```

- `python3 scripts/buat.py episode.json --out hasil --rekaman suara.mp3 [--cek]` menggambar semua bidikan lalu merakit videonya. Bingkai tersimpan di `~/.cache/kartun-kisah/dunia/film/dr_<sidik>`. Proses yang terputus dilanjutkan, bukan diulang.
- `node scripts/drone.mjs berkas.json --lihat folder [--ukuran 432x768] [--detik 1,2.5] [--pilih nama]` menulis PNG cepat untuk memeriksa. Berkasnya `{"tokoh": {}, "bidikan": [{..., "dur": 3, "lihat": [0.5, 2]}]}`.
- Mesin 4 inti tanpa GPU butuh sekitar 3 sampai 5 detik per bingkai 1080x1920 dengan 3 pekerja.

## Kunci bidikan
`wilayah` (bawaan dlaga), `jam` (pagi, siang, senja, malam, merah) atau `ubahJam: {dari, ke, kunci}`, `awan`, `terang`, `aktor`, `benda`, `api`, `semburan`, `pasukan`, `kilat`, `kilatan: [[t, lama, kuat]]`, `guncang: [[t, lama, meter]]`, `lampu` (paling banyak 6), `irigasi`, `tanpaRumput: [[x, z, r]]`, `kupu: 0`, `burung: 0`, `kabur` (kuat kabur gerak), `kamera`.

## Aktor
`tokoh` atau `benih` (warga), `nama`, `kerja`, `laku: [[t, pose, 'cepat'|'lembut'|'lurus', {ubahan}]]`, `di: [x, z]`, `arah` (0 menghadap +z, 90 menghadap +x), `jalur` + `tempuh`, `pindah`, `hadap`, `lompat`, `naik`, `alat`, `pegang`, `siluet`.

### Tangan (`engine/jelajah/genggam.js`)
- Jari dihitung dari tebal gagang, jadi alat `w_*` langsung tergenggam pas. Alat baru: tambahkan tebalnya di `TEBAL`.
- `pegang: {jenis: 'bunga'|'gulungan'|'karung'|'obor', s, tangan, dari, sampai, layu}`. Benda baru: tulis titik, arah gagang, dan tebalnya di `PEGANGAN`.
- Tangan kosong otomatis lemas, bernapas, dan tertinggal sedikit di belakang gerak lengan. Pose jari khusus tetap bisa lewat `jl` dan `jr` di `laku`.
- Petarung resmi tidak memakai modul ini, supaya gambarnya tetap sama persis.

### Siluet (`engine/jelajah/sosok.js`)
`siluet: 'jubah'|'raksasa'|'bungkuk'|'jangkung'|'sayap'|'duri'|'ekor'`, atau `{rupa, buka: [detik, lama], tinggi, lebar, kabur, tebal, aura}`. Jangan isi `tokoh` kecuali orangnya memang dibuka. Sosoknya harus buram, tebal, dan tidak mirip tokoh aslinya (lihat `serial.md`).

## Irigasi (`engine/jelajah/irigasi.js`)
`irigasi: {x, z, buka, laju, tepi, mata}` membangun selokan, pintu air, kincir bambu, talang, pancuran teras, petak sawah, dan padi. `buka` adalah detik pintu air diangkat. Tempat yang sudah dicoba: `x: -208.2, z: -4` di Dlaga. Petak yang ada pohonnya dilewati sendiri.

## Kamera
`kunci: [{t, p: [x, _, z], atas, ke: [x, y, z] | 'nama', naik, fov, gerak}]` atau `kutub: 1` dengan `putar: [sudut, jarak, tinggi]`. `atas` adalah tinggi di atas tanah. Periksa selalu dahan pohon di dekat jalur kamera dengan `--lihat` di beberapa detik.
