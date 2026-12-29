// Langit three.js: gradasi + awan bervolume (lukisan raymarch) yang bergeser pelan dan sedikit berubah bentuk.
// Pakai: const langit = buatLangit(THREE, gradasiTex, awanTex); scene.add(langit.mesh); ... langit.atur(detik)
export function buatLangit(THREE, gradasi, awan, { radius = 900, periode = 480 } = {}) {
  for (const t of [gradasi, awan]) { t.wrapS = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.flipY = true; t.needsUpdate = true; }
  const u = { g: { value: gradasi }, a: { value: awan }, f: { value: 0 } };
  const mesh = new THREE.Mesh(new THREE.SphereGeometry(radius, 64, 48), new THREE.ShaderMaterial({
    uniforms: u, side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: 'varying vec3 d; void main() { d = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D g, a; uniform float f; varying vec3 d;
      void main() {
        vec3 n = normalize(d);
        vec2 p = vec2(atan(n.x, n.z) / 6.2831853, asin(n.y) / 3.14159265 + 0.5);
        float goyang = sin(p.x * 50.2655 + f * 6.2831853 * 6.0) * 0.0015 * smoothstep(0.5, 0.7, p.y);
        vec4 c = textureGrad(a, vec2(p.x + f, p.y + goyang), vec2(0.0005, 0.0), vec2(0.0, 0.0005));
        gl_FragColor = vec4(mix(textureGrad(g, p, vec2(0.0005, 0.0), vec2(0.0, 0.0005)).rgb, c.rgb, c.a), 1.0);
        #include <colorspace_fragment>
      }`,
  }));
  mesh.renderOrder = -1;
  return { mesh, atur: (t) => { u.f.value = (t / periode) % 1; } };
}
