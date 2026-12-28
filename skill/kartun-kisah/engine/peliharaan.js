// Peliharaan: serigala yang ikut berevolusi (bentuk dari serigala.js). n = 1 ungu keabu-abuan, 2 lebih besar keemasan, 3 roh emas setinggi tuannya. Menghadap +x, telapak di y = 0.
import * as T from './lib/three.module.js';
import { createAnimeWolfRig } from './serigala.js';
/** Wujud roh: badan emas tembus cahaya (tepi lebih terang), mata tetap menyala. Lapisan kedalaman dulu supaya sambungan bola tidak terlihat. */
function jadiRoh(isi) {
  const roh = new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'varying vec3 vn; varying vec3 vp; varying float vy; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.); vn = normalize(normalMatrix * normal); vp = p.xyz; vy = (modelMatrix * vec4(position, 1.)).y; gl_Position = projectionMatrix * p; }', fragmentShader: 'varying vec3 vn; varying vec3 vp; varying float vy; void main(){ float tepi = pow(1. - abs(dot(normalize(vn), normalize(-vp))), 1.6); vec3 c = mix(vec3(1., .82, .22), vec3(1., 1., .86), tepi); float a = (.62 + .38 * tepi) * (.93 + .07 * sin(vy * .35)) * smoothstep(48., 100., vy); gl_FragColor = vec4(c, a); }' });
  const dalam = new T.MeshBasicMaterial({ colorWrite: false }), daftar = []; const tepi = []; isi.traverse((m) => { if (!m.isMesh) return; if (m.userData.tepi) tepi.push(m); else if (!m.userData.mata) daftar.push(m); }); for (const m of tepi) m.removeFromParent();
  for (const m of daftar) { const d = new T.Mesh(m.geometry, dalam); d.renderOrder = 5; m.add(d); m.material = roh; m.renderOrder = 6; }
}
export function serigalaKecil(bahan, n = 1) {
  const akar = new T.Group(), isi = new T.Group(), rig = createAnimeWolfRig({ warna: n === 1 ? 'ungu' : 'emas', tebal: n === 1 ? 2.6 : 2 }); akar.add(isi); isi.add(rig.root);
  isi.rotation.y = Math.PI / 2; isi.scale.setScalar([23, 30, 68][n - 1]);
  if (n >= 3) jadiRoh(isi);
  else { const M = new Set(); isi.traverse((m) => { if (m.isMesh && m.material.isMeshToonMaterial) M.add(m.material); }); for (const m of M) m.color.multiplyScalar(n === 1 ? .5 : .62); } // lampu panggung serial lebih terang daripada lampu pratinjau
  return { grup: akar, atur(t, H, lantai = 0, tampil = true) { akar.visible = tampil; rig.update(t); if (n >= 3) akar.position.set(H.x - 68, lantai + 42 + 4 * Math.sin(t * 1.4), 10); else akar.position.set(H.x - 12 - n * 8, lantai, 42 + n * 13); akar.rotation.y = -.25; } };
}
