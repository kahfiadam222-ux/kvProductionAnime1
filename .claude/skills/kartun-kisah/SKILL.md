---
name: kartun-kisah
description: >
  Mesin dan skill utama produksi video animasi 3D & sinema pertarungan unsur
  (9:16 Reels/TikTok/Shorts, 16:9 YouTube, 4:3, 1:1) berbahasa Indonesia lengkap
  dengan suara narasi, subtitle, musik, 4-layer SFX, 16 petarung 3D bersenjata,
  simulasi unsur fluida, dunia 3D 17 wilayah, dan serial Kai dari Dlaga.
  Gunakan bersama skill cinematic-3d-combat-director setiap kali membuat episode
  baru, adegan tarung, duel elemen, jelajah dunia, atau ekspor aset.
---

# Kartun Kisah (Auto-Discovery Bridge)

Seluruh kode mesin, skrip render, contoh episode, dan referensi lengkap berada di folder [`skill/kartun-kisah/`](../../../skill/kartun-kisah/):

1. **Baca instruksi utama**: [`skill/kartun-kisah/SKILL.md`](../../../skill/kartun-kisah/SKILL.md)
2. **Wajib patuhi panduan sinematografi laga & anti-drone**: [`skill/kartun-kisah/references/sinematografi-laga-anti-drone.md`](../../../skill/kartun-kisah/references/sinematografi-laga-anti-drone.md) beserta skill pendamping [`cinematic-3d-combat-director`](../cinematic-3d-combat-director/SKILL.md).
3. **Alur wajib sebelum render video penuh**:
   - Pasang foley laga otomatis (jika memakai `lakon`):
     ```bash
     node skill/kartun-kisah/scripts/laga.mjs episode.json episode.json
     ```
   - Audit kuota anti-drone, variasi sudut kamera, transisi, `kaburGerak: 1`, ekspresi, & *speed-ramp*:
     ```bash
     node skill/kartun-kisah/scripts/periksa_sinema.mjs episode.json --ketat
     ```
   - Cek cepat lembar bingkai & sinkronisasi suara:
     ```bash
     python3 skill/kartun-kisah/scripts/buat.py episode.json --out hasil --cek
     ```
