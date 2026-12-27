// Peliharaan: serigala yang ikut berevolusi. n = 1 anak serigala putih, 2 agak besar putih keemasan, 3 roh emas setinggi tuannya. Menghadap +x, telapak di y = 0.
import * as T from './lib/three.module.js';
/** Wujud roh: badan emas tembus cahaya (tepi lebih terang), mata tetap menyala. Lapisan kedalaman dulu supaya sambungan bola tidak terlihat. */
function jadiRoh(isi, mata) {
  const roh = new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'varying vec3 vn; varying vec3 vp; varying float vy; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.); vn = normalize(normalMatrix * normal); vp = p.xyz; vy = (modelMatrix * vec4(position, 1.)).y; gl_Position = projectionMatrix * p; }', fragmentShader: 'varying vec3 vn; varying vec3 vp; varying float vy; void main(){ float tepi = pow(1. - abs(dot(normalize(vn), normalize(-vp))), 1.6); vec3 c = mix(vec3(1., .82, .22), vec3(1., 1., .86), tepi); float a = (.62 + .38 * tepi) * (.93 + .07 * sin(vy * .35)) * smoothstep(80., 140., vy); gl_FragColor = vec4(c, a); }' });
  const dalam = new T.MeshBasicMaterial({ colorWrite: false }), daftar = []; isi.traverse((m) => { if (m.isMesh && m.material !== mata) daftar.push(m); });
  for (const m of daftar) { const d = new T.Mesh(m.geometry, dalam); d.renderOrder = 5; m.add(d); m.material = roh; m.renderOrder = 6; }
}
export function serigalaKecil(bahan, n = 1) {
  const { sin, cos, PI, max } = Math, akar = new T.Group(), isi = new T.Group(); akar.add(isi);
  const bulu = bahan(['#f7f8fb', '#ffeab0', '#ffd860'][n - 1], { kasar: .8 }), muda = bahan(['#ffffff', '#fff8e2', '#fff0b0'][n - 1], { kasar: .85 }), tua = bahan(['#b9c0ce', '#e6b53e', '#d9a32c'][n - 1], { kasar: .7 }), hitam = bahan('#181820', { kasar: .3 }), mata = bahan(n === 3 ? '#ffd040' : '#3fc8d8', { kasar: .1, nyala: n === 3 ? '#ffd040' : '#3fc8d8', kNyala: .6 }), emas = bahan('#eab53c', { kasar: .22, logam: .8 });
  const bola = (x, y, z, sx, sy, sz, b, p = isi) => { const m = new T.Mesh(new T.SphereGeometry(1, 22, 16).scale(sx, sy, sz), b); m.position.set(x, y, z); p.add(m); return m; };
  const kerucut = (x, y, z, r, t, b, p = isi, rx = 0, rz = 0) => { const m = new T.Mesh(new T.ConeGeometry(r, t, 14), b); m.position.set(x, y, z); m.rotation.set(rx, 0, rz); p.add(m); return m; };
  // badan, dada, kaki
  bola(-3, 20, 0, 15, 10.5, 9.5, bulu); bola(6, 19, 0, 8, 10, 8.4, muda);
  for (const x of [-12, 8]) for (const s of [1, -1]) { const k = new T.Mesh(new T.CylinderGeometry(3, 2.4, 15, 12), bulu); k.position.set(x, 9, s * 5.4); isi.add(k); bola(x + 1.4, 2.2, s * 5.4, 4, 2.4, 3.2, muda); }
  // kepala
  const kp = new T.Group(); kp.position.set(12, 33, 0); isi.add(kp);
  bola(0, 0, 0, 10, 9.6, 10.4, bulu, kp); bola(8.6, -2.6, 0, 6.6, 4, 5, muda, kp); bola(14.8, -1.6, 0, 1.7, 1.5, 2, hitam, kp);
  for (const s of [1, -1]) { bola(8.6, 2, s * 4.6, 1.5, 2.2, 1.9, mata, kp); bola(9.9, 2, s * 4.8, .6, 1.5, .8, hitam, kp); const t = kerucut(-2, 11.6, s * 6.4, 4.4, 11, bulu, kp, s * .3, .12); t.scale.z = .75; kerucut(-.6, 10.8, s * 6.4, 2.6, 7.4, tua, kp, s * .3, .12); kerucut(-1, -3, s * 9.6, 3.4, 8, muda, kp, s * 2.1); }
  // ekor tebal
  const ek = new T.Group(); ek.position.set(-16, 23, 0); isi.add(ek);
  [[-3, 2, 5], [-7.5, 6, 6.4], [-11, 11.5, 6.8], [-12, 18, 5.6], [-10.5, 23, 3.6]].forEach(([x, y, r], i) => bola(x, y, 0, r, r, r, i > 2 ? muda : bulu, ek));
  if (n >= 2) { const k = new T.Mesh(new T.TorusGeometry(8.2, 1.3, 8, 30), emas); k.position.set(9, 26, 0); k.rotation.set(PI / 2, -.7, 0); k.rotation.order = 'YXZ'; isi.add(k); bola(16, 23, 0, 2.2, 2.8, 2.2, mata); }
  if (n >= 3) { for (let i = 0; i < 16; i++) { const a = i / 16 * PI * 2, m = kerucut(6 - 2.5 * max(0, cos(a)), 28 + cos(a) * 9.4, sin(a) * 9.6, 3.4, 13, i % 2 ? tua : muda); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(-.85, cos(a), sin(a)).normalize()); } for (let i = 0; i < 4; i++) kerucut(-4 - i * 4.4, 31 - i * .8, 0, 2.6, 10 - i, tua, isi, 0, .7); }
  isi.scale.setScalar([.62, .92, 2.45][n - 1]);
  if (n >= 3) jadiRoh(isi, mata);
  return { grup: akar, atur(t, H, lantai = 0, tampil = true) { akar.visible = tampil; if (n >= 3) akar.position.set(H.x - 66, lantai + 84 + 4 * sin(t * 1.4), 10); else akar.position.set(H.x - 2 - n * 6, lantai, 36 + n * 11); ek.rotation.x = .32 * sin(t * 4.2); ek.rotation.z = .08 * sin(t * 2.1); kp.rotation.y = -.35 + .14 * sin(t * .9); kp.rotation.z = .06 * sin(t * 1.7); isi.position.y = .5 * sin(t * 2.6); } };
}
