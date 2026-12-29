# Rumput dan tanah

![pratinjau](pratinjau.png)

`rumput_tanah.glb`: simpul `tanah`, `kerikil`, `rumput`. Ukuran tile 4 x 4 m, berpusat di titik nol.
**Menyambung tile:** salin dan geser kelipatan 4 m pada X atau Z, jangan diputar. Tinggi, normal, tekstur, dan fase angin di tepinya sudah cocok.

Tekstur: `tanah_albedo.jpg`, `tanah_normal.png`, `tanah_tinggi.png` (displacement, opsional), `rumput_bilah.png`.

**Animasi di .glb** (jalan di Blender, Godot, Unity, three.js): morph target, klip `angin` 4 detik.

    const g = await loader.loadAsync('rumput_tanah.glb');
    const mixer = new THREE.AnimationMixer(g.scene); mixer.clipAction(g.animations[0]).play();

**Shader three.js** (lebih halus dan murah untuk banyak tile): `rumput_angin.js`. Pakai salah satu, jangan keduanya.

    import { pasangAngin } from './rumput_angin.js';
    const rumput = g.scene.getObjectByName('rumput'); const angin = pasangAngin(rumput.material);
    // tiap bingkai: angin.atur(detik)
