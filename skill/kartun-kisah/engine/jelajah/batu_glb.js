// Muat batu dari aset/lingkungan (GLB buatan sendiri: satu mesh, tekstur tertanam). Cukup untuk format itu saja.
import * as T from '../lib/three.module.js';
const simpanan = {};
async function muat(nama) {
  const b = await (await fetch(`/lingkungan/batu/batu_${nama}.glb`)).arrayBuffer(), n = new DataView(b).getUint32(12, true), g = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 20, n))), bin = 28 + n;
  const data = (i, K, m) => { const a = g.accessors[i], v = g.bufferViews[a.bufferView]; return new K(b.slice(bin + v.byteOffset, bin + v.byteOffset + a.count * m * K.BYTES_PER_ELEMENT)); };
  const p = g.meshes[0].primitives[0], at = p.attributes, geo = new T.BufferGeometry();
  for (const [k, nk, m] of [['position', 'POSITION', 3], ['normal', 'NORMAL', 3], ['uv', 'TEXCOORD_0', 2], ['color', 'COLOR_0', 3]]) geo.setAttribute(k, new T.BufferAttribute(data(at[nk], Float32Array, m), m));
  geo.setIndex(new T.BufferAttribute(data(p.indices, Uint32Array, 1), 1));
  const tekstur = async (i, warna) => { const im = g.images[g.textures[i].source], v = g.bufferViews[im.bufferView]; const t = new T.Texture(await createImageBitmap(new Blob([b.slice(bin + v.byteOffset, bin + v.byteOffset + v.byteLength)], { type: im.mimeType }))); t.flipY = false; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8; if (warna) t.colorSpace = T.SRGBColorSpace; t.needsUpdate = true; return t; };
  const m = g.materials[p.material], bahan = new T.MeshStandardMaterial({ map: await tekstur(m.pbrMetallicRoughness.baseColorTexture.index, true), normalMap: await tekstur(m.normalTexture.index), vertexColors: true, roughness: .93, metalness: 0 });
  return { geo, bahan };
}
/** daftar = [{k: 'bongkah'|'tebing'|'lempeng'|'runcing', di: [x, z], s, arah}] */
export async function batuGLB(D, daftar) {
  const G = new T.Group();
  for (const q of daftar) { const a = await (simpanan[q.k] ||= muat(q.k)), o = new T.Mesh(a.geo, a.bahan), s = q.s ?? 1; o.position.set(q.di[0], D.pijak(q.di[0], q.di[1]) - .15 * s, q.di[1]); o.scale.setScalar(s); o.rotation.y = (q.arah || 0) * Math.PI / 180; o.castShadow = o.receiveShadow = true; G.add(o); }
  return G;
}
