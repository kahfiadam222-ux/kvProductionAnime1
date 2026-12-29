import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { pasangAngin } from '/rumput_tanah/rumput_angin.js';
import { buatLangit } from '/langit/langit_awan.js';
const muat = (u) => new GLTFLoader().loadAsync('/' + u), teks = (u) => new THREE.TextureLoader().loadAsync('/' + u);
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); ren.setSize(1600, 900); document.body.append(ren.domElement);
ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap; ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = 1.05;
const bayangan = (o) => o.traverse((m) => { if (m.isMesh) { m.castShadow = m.receiveShadow = true; if (m.material.map) m.material.map.anisotropy = 8; } });
const batuSemua = async () => { const G = new THREE.Group(); const N = ['bongkah', 'tebing', 'lempeng', 'runcing']; for (let i = 0; i < 4; i++) { const o = (await muat(`batu/batu_${N[i]}.glb`)).scene.children[0]; o.position.x = (i - 1.5) * 3.2; G.add(o); } return G; };
async function adegan(nama) {
  const S = new THREE.Scene(), cam = new THREE.PerspectiveCamera(42, 16 / 9, .05, 3000);
  S.add(new THREE.HemisphereLight('#cfe2ff', '#5a4a30', 1.25));
  const m = new THREE.DirectionalLight('#fff0d2', 2.6); m.position.set(7, 8, 5); m.castShadow = true; m.shadow.mapSize.set(4096, 4096); m.shadow.bias = -.0004; m.shadow.normalBias = .02;
  const k = m.shadow.camera; k.left = k.bottom = -9; k.right = k.top = 9; S.add(m);
  const langit = buatLangit(THREE, await teks('langit/tekstur/langit_gradasi.png'), await teks('langit/tekstur/awan_rgba.png'), { radius: 1500 }); langit.atur(nama === 'langit' ? 0 : 100); S.add(langit.mesh);
  const tile = async (nx, nz, z0 = 0) => { const g = await muat('rumput_tanah/rumput_tanah.glb'); bayangan(g.scene); for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) { const c = g.scene.clone(); c.position.set((i - (nx - 1) / 2) * 4, 0, z0 - j * 4); S.add(c); } return g; };
  if (nama === 'rumput' || nama === 'angin') {
    const g = await tile(5, 6, 4);
    if (nama === 'rumput') { const mix = new THREE.AnimationMixer(g.scene); S.traverse((o) => { if (o.isMesh && o.morphTargetInfluences) { const a = g.animations[0]; new THREE.AnimationMixer(o.parent).clipAction(a).play(); } }); S.traverse((o) => { if (o.morphTargetInfluences) o.morphTargetInfluences.splice(0, 4, 1, 0, 1, 0); }); cam.position.set(.6, 1.15, 3.1); cam.lookAt(0, .05, -.6); }
    else { let mesh; g.scene.traverse((o) => { if (o.morphTargetInfluences) mesh = o; }); const bahan = mesh.material.clone(); const a = pasangAngin(bahan, { kuat: .1 }); a.atur(1.1); S.traverse((o) => { if (o.morphTargetInfluences) o.material = bahan; }); cam.position.set(.6, .55, 2.4); cam.lookAt(0, .15, 0); }
  }
  if (nama === 'batu') { await tile(9, 8, 8); const g = await batuSemua(); bayangan(g); S.add(g); cam.position.set(1.5, 3.0, 9.8); cam.lookAt(0, .6, 0); }
  if (nama === 'gunung') { const g = await muat('pegunungan/pegunungan.glb'); S.add(g.scene); m.position.set(400, 300, 200); m.castShadow = false;
    const lantai = new THREE.Mesh(new THREE.PlaneGeometry(2400, 1400).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#4d6327', roughness: 1 })); lantai.position.set(0, -.2, -300); S.add(lantai);
    S.fog = new THREE.Fog('#c3d4e2', 120, 1500); cam.position.set(0, 26, 70); cam.lookAt(0, 48, -200); }
  if (nama === 'langit') { cam.fov = 70; cam.position.set(0, 1.6, 0); cam.lookAt(.8, 2.0, .6); }
  if (nama === 'gabungan') {
    await tile(13, 12, 8); const bt = await batuSemua(); bayangan(bt); const tata = [[-3.4, -2.5, 1.1, .4], [3.9, -5, 1.4, 2.1], [2.4, .6, .55, 4], [-6.5, -9, 1.2, 1]]; bt.children.slice().forEach((o, i) => { const [x, z, s, r] = tata[i % 4]; o.position.set(x, -.12, z); o.scale.setScalar(s); o.rotation.y = r; S.add(o); });
    const g = await muat('pegunungan/pegunungan.glb'); g.scene.position.set(0, -.5, -20); S.add(g.scene);
    const lantai = new THREE.Mesh(new THREE.PlaneGeometry(2400, 1400).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#5a6a2a', roughness: 1 })); lantai.position.set(0, -.35, -300); S.add(lantai);
    S.fog = new THREE.Fog('#c3d4e2', 110, 1400); cam.position.set(.5, 2.1, 9); cam.lookAt(0, 3.2, -12);
  }
  cam.updateProjectionMatrix(); ren.render(S, cam); return ren.domElement.toDataURL('image/png');
}
window.gambar = adegan; window.siap = true;
