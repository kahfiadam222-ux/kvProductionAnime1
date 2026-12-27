# Transformasi dan season

Tiap petarung punya empat bentuk. Datanya di `engine/bentuk.js` (`WUJUD`), bagian tubuhnya di `engine/wujud.js`.

| `bentuk` | Kapan | Yang berubah |
|---|---|---|
| 0 normal | keseharian, awal cerita | tidak ada |
| 1 pertama | mulai serius | cincin iris menyala, jahitan baju berpijar, urat di senjata. Tanpa sayap. Sengaja ditahan supaya masih ada ruang naik |
| 2 kedua | terdesak | kostum dan senjata baru (`rupa`), pupil khas unsur, tanduk atau mahkota kecil |
| 3 ketiga | puncak satu alur cerita | busana agung dengan konsep sendiri, roh hewan atau raga yang melebur dengan unsur, aura unsur yang penuh, senjata akhir |

| Tokoh | Pertama | Kedua | Ketiga |
|---|---|---|---|
| bara | Bara Terjaga | Lidah Api | Raga Api |
| tirta | Arus Pasang | Palung | Naga Palung |
| guntur | Kilat Pertama | Badai Terikat | Harimau Halilintar |
| bayu | Angin Naik | Pusaran | Serigala Topan |
| wira | Batu Bangun | Zirah Basal | Tangan Gunung |
| salju | Es Tipis | Kristal Enam | Raga Es |
| surya | Cahaya Siang | Zenit | Lingkar Matahari |
| malam | Bayang Panjang | Gerhana | Jubah Seribu Tangan |
| rimba | Ranting | Tajuk | Rimba Tua |
| kawah | Celah Panas | Iblis Obsidian | Ratu Gunung Api |
| mira | Retak Halus | Seribu Faset | Kucing Seribu Kaca |
| upas | Bisa | Sisik Racun | Ular Semesta |
| baja | Urat Baja | Tekanan | Empat Lengan |
| liuk | Pita | Lilitan | Sayap Pita |
| dalang | Lima Benang | Panggung | Gunungan |
| gema | Dua Suara | Banyak Wajah | Seribu Senjata |

Busana, roh, dan aura tiap tokoh dijelaskan di `references/evolusi.md`. Hanya sebagian yang bersayap; yang lain memanggil roh atau berbaur dengan unsurnya, supaya tidak ada dua evolusi yang terasa sama.

## Memakai

- Tetap satu bentuk: `"tokoh":[{"id":"malam","bentuk":3}]`. Di duel berjurus: `"lakon":{"kiri":{"id":"bara","bentuk":1}}`.
- Berubah di tengah adegan: `"ubah":[[0.55,1],[1.15,2],[1.75,3]]` (detik adegan, bentuk tujuan).
- Nama bentuk di layar: `"label":[[0,"Bara","normal"],[0.55,"Bara Terjaga","transformasi pertama"]]`.
- Supaya perubahan terasa: `ancang` lalu pose terbuka tepat di detik perubahan, klip unsur mulai 0,3 detik sebelumnya, `kilasan` + `guncang` + `sfx` di detik yang sama, kamera mundur cepat sesudahnya. Contoh lengkap 16 tokoh: `contoh/transformasi.json`.
- PNG transparan: `node scripts/render.mjs --bentuk folder [--id bara,tirta] [--pose siaga,rapal] [--skala 4]`.

Jangan memberi semua orang bentuk 3 sekaligus. Kekuatan terasa karena jaraknya: di awal serial kebanyakan tokoh ada di 0-1, dan satu dua lawan sudah di 2-3 sehingga tokoh utama harus menang dengan akal dan medan.

## Season berikutnya

Season baru = entri baru, bukan menimpa yang lama. Salin satu entri `WUJUD`, beri kunci misalnya `bara_s2`, lalu ubah:
- `W` [gelap, utama, terang, nyala], `k2`/`k3` (kostum: `badan jubah ekor syal rambut bulu topi besar kulit retak`),
- `belakang(S,W,n)` sayap dan benda di punggung: `sayap(S,{r,W,L,w,n,lapis})` dengan helai `bulu api kristal serpih kilat`, `satuTanduk`, `dahan`, `tanganBesar`, `LINGKAR` (`matahari sabit angin es bingkai gunungan roda`),
- `kepala(S,W,n)` tanduk atau mahkota, `pupil(q)` bentuk pupil dalam kotak ±4,
- senjata di `EVO` (tambahan di ruang senjata, sumbu +x ke ujung).

Untuk memakainya, tulis tokohnya di `tokoh` episode dengan id yang sama dengan kunci itu. Pemeriksaan: siluet bentuk 3 harus bisa dikenali tanpa warna, wajah tetap terlihat, dan garisnya tetap gambar tangan yang tipis. Jangan meniru rupa khas tokoh anime yang sudah ada.
