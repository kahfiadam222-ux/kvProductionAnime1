# kvProductionAnime1

Serial animasi & sinema pertarungan 3D bergaya stick tabung, tokoh utama **Kai dari Dlaga** — lengkap dengan **Claude Skills** terintegrasi untuk sinematografi aksi anti-drone, koreografi 4 disiplin pertarungan, transisi mulus, VFX/4-layer SFX, ekspresi 3D, serta pengaturan *speed-ramping*, *hit-stop*, dan FPS.

| Folder / Berkas | Isi |
|---|---|
| `.claude/skills/cinematic-3d-combat-director/` | **Claude Skill Sinematografi Laga**: 6 modul referensi teknis (koreografi tangan kosong/elemen/senjata/sihir, 8 angle kamera anti-drone multi-rasio `9:16`/`16:9`/`4:3`/`1:1`, transisi *whip-pan* & *impact cut*, VFX + 4-layer SFX, ekspresi mikro 3D, *speed-ramp* & FPS) + preset kode TS/Python & contoh 12-shot. |
| `.claude/skills/kartun-kisah/` & `skill/kartun-kisah/` | **Skill & Mesin Utama**: mesin tokoh 3D, 16 pendekar, jurus Kai, dunia 3D 17 wilayah, simulasi fluida unsur, suara, subtitle, serta panduan `references/sinematografi-laga-anti-drone.md`. |
| `skill/kartun-kisah/scripts/periksa_sinema.mjs` | **Auditor Kualitas Episode**: memeriksa kuota anti-drone, larangan *crane-up* akhir adegan, variasi kamera, transisi, `kaburGerak` rana 180°, `mantap` SFX, dan *speed-ramp*. |
| `skill/kartun-kisah/contoh/laga_anti_drone_kai.json` | Contoh utuh episode hibrida dunia 3D rendah + laga jarak dekat `lakon`/`bidik` + `cambuk` + benturan unsur tanpa ketergantungan *drone shot*. |
| `CLAUDE.md` & `MASTER_PROMPT_VIDEO.md` | Aturan otomatis Claude Code di repo ini & Master Prompt siap *copy-paste* untuk membuat episode baru. |
| `install.sh` | Skrip instalasi 1 perintah untuk memasang seluruh skill ke `~/.claude/skills/` (global) atau ke folder proyek lain. |
| `skill/kartun-kisah/engine/jelajah.html` | Penjelajah dunia 3D 17 wilayah (drone dan jalan kaki). |
| `aset/` & `video/` | Tokoh, senjata, unsur, latar, serta hasil render episode, laga, dan lembar karakter. |
| `blender/` | Aset Blender: tokoh bertulang (`tokoh/`) dan 17 wilayah (`wilayah/`). |

## Instalasi Langsung Claude Skill

Di dalam repository ini, skill sudah otomatis aktif lewat `.claude/skills/` dan `CLAUDE.md`. Untuk memasangnya secara global ke akun Claude Code di komputermu (agar aktif di folder mana pun):

```bash
bash install.sh --global
```

Verifikasi kelengkapan skill & audit sinematografi episode:

```bash
bash install.sh --check
node skill/kartun-kisah/scripts/periksa_sinema.mjs skill/kartun-kisah/contoh/laga_anti_drone_kai.json --ketat
```

## Menjalankan Penjelajah Dunia 3D

```bash
cd skill/kartun-kisah/engine
python3 -m http.server 8000
```

Lalu buka `http://localhost:8000/jelajah.html`.
