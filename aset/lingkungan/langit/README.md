# Langit

![pratinjau](pratinjau.png)

`langit.glb`: kubah `langit` (radius 900) dan `awan` (radius 880), tanpa pencahayaan (`KHR_materials_unlit`). Geser posisinya mengikuti kamera.
Klip `awan_bergeser` memutar awan satu putaran penuh dalam 480 detik, jadi loop tanpa sambungan.

Tekstur: `langit_gradasi.png`, `awan_rgba.png` (awan beralfa), `langit_panorama.png` (gabungan, untuk skybox diam).

Di three.js lebih enak pakai `langit_awan.js`, satu kubah tanpa masalah urutan transparansi:

    import { buatLangit } from './langit_awan.js';
    const l = new THREE.TextureLoader();
    const langit = buatLangit(THREE, l.load('tekstur/langit_gradasi.png'), l.load('tekstur/awan_rgba.png'));
    scene.add(langit.mesh);   // tiap bingkai: langit.atur(detik)

Awan dilukis dengan raymarching sekali di awal. Bentuknya tampak bervolume, tapi kamera tidak bisa terbang menembusnya.
