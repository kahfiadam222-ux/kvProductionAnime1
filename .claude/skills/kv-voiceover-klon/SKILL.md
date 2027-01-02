---
name: kv-voiceover-klon
description: >
  Menghasilkan suara narasi / voice-over dan dialog tokoh Bahasa Indonesia secara
  otomatis yang persis dengan suara narator & pemeran asli di video kv1media
  (zero-shot neural voice cloning menggunakan F5TTS_v1_Base Indonesian + bank
  sampel vokal bersih di skill/kartun-kisah/aset/suara_narator/), lengkap dengan
  penyelarasan kata Whisper otomatis, jeda napas bercerita, dan mastering -14 LUFS.
  Gunakan otomatis setiap kali membuat episode atau video ber-VO baru supaya
  pengguna cukup mengirim prompt tanpa perlu merekam atau mengunggah file
  voice-over baru lagi.
---

# KV Voice-Over Klon Otomatis (Tanpa Rekam Ulang)

Skill ini menghapus kebutuhan merekam atau mengunggah file `--rekaman` baru setiap membuat episode. Begitu pengguna mengirim prompt cerita/episode, mesin langsung menyintesis seluruh baris `naskah` memakai **klon suara asli narator & pemeran `@kv1media`** secara otomatis.

---

## 1. Aturan Utama untuk Claude (Zero-Prompt VO)

1. **Jangan Pernah Meminta Rekaman Suara Baru** kecuali pengguna secara eksplisit meminta memakai file `--rekaman` baru.
2. Pada setiap `episode.json` baru, gunakan profil bawaan:
   ```json
   "vo": {
     "suara": "klon",
     "tempo": 1.0,
     "langkah": 16
   }
   ```
   *(Catatan: `scripts/suara.py` dan `scripts/buat.py` sudah menjadikan `"klon"` sebagai standar otomatis apabila `--rekaman` tidak diberikan).*
3. **Mendukung Multi-Pemeran per Baris Naskah!** Selain narator, setiap baris di `naskah` dapat memilih suara tokoh tertentu:
   ```json
   "naskah": [
     {"id": "a", "suara": "klon", "teks": "Malam itu, petir menyambar di langit Dlaga."},
     {"id": "b", "suara": "klon_kai", "teks": "Jangan gegabah, kita buat mereka datang sendiri."},
     {"id": "c", "suara": "klon_kenshin", "teks": "Santai, biar pedangku yang bicara."}
   ]
   ```
4. Pilihan lengkap 11 profil bank suara di `skill/kartun-kisah/aset/suara_narator/profil.json`:
   - **`"klon"` *(Default Utama — Persis Narator Video Episode 2–4)*:** Klon suara narator asli `eps2_drone_kv1media.mp4` (`F0 ~125 Hz`, otomatis memilih referensi `kv_tenang`, `kv_emosi`, atau `kv_tegang` sesuai isi kalimat).
   - **`"klon_narator"`:** Klon vokal narator rekaman studio murni tanpa musik latar (`eps8/suara/narator.mp3`).
   - **`"klon_tegang"` / `"klon_emosi"` / `"klon_dalam"`:** Variasi emosi narator tegang, reflektif, atau bariton dalam (`F0 ~88 Hz`).
   - **`"klon_kai"` / `"klon_kenshin"` / `"klon_kyui"` / `"klon_ayah"` / `"klon_mika"` / `"klon_kroll"`:** Klon suara dialog karakter murni dari stem rekaman studio `@kv1media`.
   - **`"M1"`..`"M5"`, `"F1"`..`"F5"`:** Suara sintetis cepat Supertonic (hanya bila diminta eksplisit untuk draft kilat).

---

## 2. Cara Kerja Mesin Klon (`skill/kartun-kisah/scripts/klon_suara.py`)

1. **Bank Referensi Terisolasi (`aset/suara_narator/`, 11 sampel WAV 24 kHz)**:
   - Vokal narator yang dipisahkan dari musik latar (koherensi Mid/Side + Wiener spectral subtraction) dan stem rekaman pemeran studio bebas musik (`kv_tenang`, `kv_emosi`, `kv_tegang`, `kv_dalam`, `kv_narator_bersih`, `kv_kai`, `kv_kenshin`, `kv_kyui`, `kv_ayah`, `kv_mika`, `kv_kroll`) lengkap dengan transkrip kata-per-kata akurat.
2. **Zero-Shot Flow-Matching Synthesis (`F5TTS_v1_Base` Indonesian V2 + Disk Cache)**:
   - Memakai checkpoint Bahasa Indonesia `wt5719001/masbro-f5-tts` (fallback `Eempostor/F5-TTS-INDO-FINETUNE-V2`, diunduh otomatis ke `~/.cache/huggingface/` saat pertama jalan) dengan pengelompokan kalimat pintar, normalisasi angka Bahasa Indonesia, pencocokan spektral FIR EQ, serta tembolok per kalimat di `~/.cache/kartun-kisah/vo_klon/`.
3. **Sinkronisasi Kata & Subtitle Otomatis**:
   - Output gelombang suara langsung masuk ke `suara.sejajarkan()` (`faster-whisper` word timestamps) -> `sinema.renggang()` -> `potong_subtitle()` -> `bunyi.campur(..., mantap=0.8)` -> mastering `-14 LUFS`, sehingga jangkar waktu `@id`, `@id.akhir`, dan `@id:kata` menempel presisi ke suara klon (contoh utuh: `skill/kartun-kisah/contoh/serial_eps4_klon_anti_drone.json` -> `video/serial/eps4_klon_anti_drone_kv1media.mp4`).

---

## 3. Perintah CLI Langsung

- **Render episode lengkap dari `episode.json` (VO klon dibuat otomatis tanpa `--rekaman`):**
  ```bash
  python3 skill/kartun-kisah/scripts/buat.py skill/kartun-kisah/contoh/serial_eps4_klon_anti_drone.json --out hasil
  ```
- **Uji / buat file WAV voice-over klon saja dari teks (narator maupun tokoh):**
  ```bash
  python3 skill/kartun-kisah/scripts/klon_suara.py --teks "Malam itu, petir menyambar di langit Dlaga." --suara klon --out uji_narator.wav
  python3 skill/kartun-kisah/scripts/klon_suara.py --teks "Kita bikin mereka datang sendiri." --suara klon_kai --out uji_kai.wav
  ```
- **Ekstrak / perbarui bank referensi suara dari video MP4/MP3 kapan saja:**
  ```bash
  python3 skill/kartun-kisah/scripts/klon_suara.py --ekstrak-referensi
  ```

---

## 4. Lisensi & Keterangan Suara AI

- Model F5-TTS finetune Bahasa Indonesia (`wt5719001/masbro-f5-tts` & `Eempostor/F5-TTS-INDO-FINETUNE-V2`) berlisensi **CC-BY-NC-4.0** (penggunaan non-komersial; untuk monetisasi komersial penuh gunakan rekaman asli `--rekaman` atau Supertonic `M1-M5` OpenRAIL-M).
- Hanya gunakan bank suara milik kreator sendiri (`@kv1media`), jangan meniru suara pihak lain tanpa izin, dan selalu cantumkan keterangan **"Suara narasi dibuat dengan AI"** pada caption unggahan serta aktifkan label konten AI di platform.
