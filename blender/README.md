# Aset Blender

Tokoh dari mesin kartun yang sudah dipindahkan ke Blender, lengkap dengan geraknya. Butuh **Blender 5.3 atau lebih baru** (gratis, blender.org). Mesin render: EEVEE.

| Berkas | Isi |
|---|---|
| `kai_uji.blend` | klip uji 3,6 detik, 1080x1920, siap render |
| `kai.blend` | Kai saja, untuk dipakai di adegan lain |
| `tekstur/`, `gerak/` | gambar dan data gerak; harus tetap satu folder dengan berkas `.blend` |
| `alat/` | skrip pemindah dari mesin kartun |

## Render klip uji
1. Unduh repo ini (Code, Download ZIP), lalu ekstrak.
2. Buka `blender/kai_uji.blend`.
3. Tekan **Ctrl + F12**. Render pertama lebih lama karena menyiapkan bahan.
4. Hasilnya `hasil_render.mp4` di folder yang sama.

## Memakai tokoh di adegan lain
File, Append, pilih `kai.blend`, buka `Collection`, lalu `Kai`. Pilih **Link** kalau ingin perubahan di berkas induk ikut ke semua adegan.

Gaya anime (bayangan bertingkat, kilap, cahaya tepi) ada di satu grup simpul bernama `TOON_KV`, tebal garis ada di modifier `Garis tepi`.

## Memindahkan gerak atau tokoh lain
```
node alat/ekspor.mjs episode_siap.json --tokoh w0 --dari 0 --sampai 3.6 --out ekspor/kai
python alat/impor.py ekspor/kai kai.blend --nama Kai
```
Variabel `KARTUN` menunjuk folder skill `kartun-kisah`. `impor.py` memakai modul Python `bpy`.

Belum dipindahkan: efek unsur, aura, dan latar wilayah.
