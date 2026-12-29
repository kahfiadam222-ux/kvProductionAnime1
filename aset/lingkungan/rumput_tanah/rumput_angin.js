// Angin untuk three.js: ujung menyusul pangkal, tiap rumpun tidak serempak, loop mulus.
// Pakai: const angin = pasangAngin(mesh.material); ... angin.atur(detik)   (matikan AnimationMixer bila memakai ini)
export function pasangAngin(bahan, { kuat = 0.07, periode = 4, arah = [1, 0.35] } = {}) {
  const u = { aW: { value: 0 }, aKuat: { value: kuat } };
  bahan.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = 'uniform float aW, aKuat;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      float tg = 1.0 - uv.y;                       // 0 pangkal, 1 ujung
      float fase = (position.x + position.z * 0.5) * 3.14159265;
      float g = cos(aW - fase - 1.5 * tg) + 0.3 * cos(2.0 * aW - 2.3 * fase - 2.4 * tg);
      transformed.xz += vec2(${arah[0].toFixed(3)}, ${arah[1].toFixed(3)}) * (g * aKuat * tg * tg);
      transformed.y -= abs(g) * aKuat * 0.2 * tg * tg;`);
  };
  bahan.needsUpdate = true;
  return { atur: (t) => { u.aW.value = (t / periode) * Math.PI * 2; } };
}
