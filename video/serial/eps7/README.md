# Eps 7 "Malam Tempa Padam": berkas kerja

- `skrip/`: naskah, penyusun adegan (`susun7.py`), suara (`vo.py`, `suara7.py`), perakit (`rakit7.py`), cek tembus (`cek7.py`).
- `suara/`: VO, garis waktu, efek dan musik yang dipakai.
- `bahan_eps6/`: tokoh dan data dari Eps 6 yang dipakai ulang.

Urutan: `vo.py` → `susun7.py` → `cek7.py` → `scripts/drone.mjs eps7.json --ukuran 720x1280` → `suara7.py` → `rakit7.py`.

Skrip masih menunjuk ke folder kerja sementara (variabel `S` di awal berkas). Ubah `S` sebelum dijalankan di sesi lain.
