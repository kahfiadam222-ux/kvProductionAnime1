# Master Prompt Pembuatan Video Sinematik & Pertarungan (Claude)

Salin dan pakai prompt di bawah ini kapan pun kamu ingin menyuruh Claude membuat **episode baru**, **adegan pertarungan**, atau **melanjutkan serial *Kai dari Dlaga*** di repository ini maupun di proyek baru:

---

```markdown
Gunakan skill `cinematic-3d-combat-director`, `kv-voiceover-klon`, dan `kartun-kisah` (baca `CLAUDE.md` serta `skill/kartun-kisah/references/sinematografi-laga-anti-drone.md`).

Buatkan episode/video baru dengan spesifikasi berikut:
- Judul / Topik Episode : [isi topik / lanjutan cerita, misal: Episode 5 - Benang dari Panggung & Rahasia Bukit Kristal]
- Rasio Layar           : [9:16 (1080x1920) / 16:9 (1920x1080) / 4:3 (1440x1080) / 1:1 (1080x1080)]
- Gaya Pertarungan      : [Bela diri jarak dekat + pukulan elemen + senjata tajam + sihir/elemen jarak menengah-jauh]
- Sumber Suara Narasi   : Klon otomatis suara asli @kv1media ("vo": {"suara": "klon", "tempo": 1.0}) — tanpa rekam VO baru

Patuhi seluruh standar kualitas berikut tanpa kompromi:
1. **Voice-Over Klon Persis Otomatis**: Sintesis seluruh `naskah` langsung memakai `vo.suara: "klon"` (`scripts/klon_suara.py` + bank suara `aset/suara_narator/`), selaraskan waktu kata otomatis dengan Whisper, dan siapkan caption bertanda *"Suara narasi dibuat dengan AI"*.
2. **Anti-Full-Drone**: Maksimal 1 adegan udara pembuka (`<= 8%` durasi, tukik turun ke tanah). Dilarang memakai kamera top-down/ubun-ubun selama pertarungan dan dilarang crane-up menjauh ke atas kepala di akhir adegan emosional.
3. **Rotasi Angle Kamera Agresif**: Campurkan panggung dunia 3D sudut rendah (`atas: 0.25..1.55`, `rendah: 0.08`) dengan panggung studio `sinema` (`lakon` + `bidik` + `klip`/`duel`). Rotasikan *Ground Low-Angle Dash*, *Tight CU Kepalan*, *ECU Kilat Mata*, *Low-Angle OTS Impact*, *Medium Two-Shot Clash*, dan *Dutch Angle + Guncang* di atas zona aman subtitle.
4. **Koreografi 3-Fase**: Rancang *Ancang-ancang -> Kontak/Hentakan -> Susulan & Terpental* yang jelas (lari merunduk berjejak api/debu, elak selip ke jangkauan dalam, kombinasi pukulan/siku/tendangan memutar, tangkisan X-guard, jejak ayunan senjata `jejak: 1`, dan benturan unsur fluida).
5. **Transisi Pas & Mengalir**: Jembatani setiap perpindahan adegan dengan *Whip-Pan Motion Blur* (`pakai: "cambuk"`), *Cut-on-Action* (`potong: 1` tepat di frame hantaman), *Elemental Flash Wipe* (`kilasan` api/petir), *Blueprint Scan* (`cetak`), *Foreground Smoke/Silhouette Wipe*, serta *J-Cut/L-Cut* suara.
6. **Ekspresi 3D, VFX Cahaya, & 4-Layer SFX**: Aktifkan variasi `jenisMata`, `alis`, `mata`, `mulut` mengertak/teriak, `toleh` mata mendahului badan, serta jari `jl`/`jr`. Pasang cahaya elemen dinamis ke tubuh/lantai, aktifkan `mantap: 0.8` (VO) atau `1` (laga), isi foley lewat `node skill/kartun-kisah/scripts/laga.mjs`, dan beri hening mikro `0.25` dtk sebelum hantaman puncak.
7. **Speed-Ramp, Hit-Stop, & 24 FPS Rana 180°**: Gunakan gerak non-linear (`cepat`, `masuk`, `pantul`), pasang `lakon.lambat` pada elakan tipis/putaran udara, `lakon.henti` (`2–4` frame *hit-stop*) pada pukulan pemungkas, dan wajib nyalakan `"kaburGerak": 1`.

Sebelum merender video penuh:
1. Tampilkan tabel Shot-by-Shot singkat untuk persetujuan bila ada naskah baru.
2. Jalankan `node skill/kartun-kisah/scripts/periksa_sinema.mjs <berkas.json> --ketat` sampai skor bersih tanpa pelanggaran.
3. Jalankan `python3 skill/kartun-kisah/scripts/buat.py <berkas.json> --out hasil --cek` dan periksa `lembar_cek.png`.
```
