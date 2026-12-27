# kvProductionAnime1

Serial kartun 3D bergaya stick tabung, tokoh utama Kai dari Dlaga.

| Folder | Isi |
|---|---|
| `skill/kartun-kisah` | Skill lengkap: mesin tokoh, jurus, dunia, suara, naskah. Mulai dari `SKILL.md`. |
| `skill/kartun-kisah/engine/jelajah.html` | Penjelajah dunia 3D 17 wilayah (drone dan jalan kaki). |
| `aset/` | Tokoh, senjata, unsur, dan latar dalam bentuk gambar dan video. |
| `video/` | Episode, laga, evolusi tokoh, dan lembar karakter, termasuk versi lama. |
| `alat/` | Skrip uji dan render selama pengerjaan. Banyak yang memakai path mesin lama. |

Menjalankan penjelajah dunia:

```
cd skill/kartun-kisah/engine
python3 -m http.server 8000
```

Lalu buka `http://localhost:8000/jelajah.html`.
