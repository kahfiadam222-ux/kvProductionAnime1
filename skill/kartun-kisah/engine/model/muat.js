// Model GLB kiriman (sudah dirapikan skrip olah: satuan, arah, tekstur kecil). Pembuat dan lisensinya di KREDIT.md.
// Naikkan VERSI tiap kali berkas .glb berubah, supaya bingkai lama tidak dipakai lagi.
import * as T from '../lib/three.module.js';
export const VERSI = 8;
const DAFTAR = ['katana_ungu', 'katana_ungu_sarung', 'katana_putih', 'katana_putih_sarung', 'katana_zoro', 'katana_zoro_sarung', 'kapak_magma', 'kapak_hitam', 'gerobak', 'obor', 'peti1', 'peti3', 'peti6', 'peti8', 'meja', 'bangku', 'rumput0', 'rumput1', 'batu_a', 'batu_b', 'batu_c'];
async function baca(nama) {
  const r = await fetch(new URL(`./${nama}.glb`, import.meta.url)); if (!r.ok) throw new Error(`${nama}.glb: ${r.status}`);
  const b = await r.arrayBuffer(), n = new DataView(b).getUint32(12, true), g = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 20, n))), bin = 28 + n;
  const data = (i, K, m) => { const a = g.accessors[i], v = g.bufferViews[a.bufferView]; return new K(b.slice(bin + v.byteOffset, bin + v.byteOffset + a.count * m * K.BYTES_PER_ELEMENT)); }, simpan = {};
  const tek = async (q, warna) => { if (!q) return null; const k = q.index + '|' + !!warna; if (simpan[k]) return simpan[k]; const im = g.images[g.textures[q.index].source], v = g.bufferViews[im.bufferView], t = new T.Texture(await createImageBitmap(new Blob([b.slice(bin + v.byteOffset, bin + v.byteOffset + v.byteLength)], { type: im.mimeType }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' })); t.flipY = false; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8; if (warna) t.colorSpace = T.SRGBColorSpace; t.needsUpdate = true; return simpan[k] = t; };
  const bahan = await Promise.all(g.materials.map(async (m) => { const p = m.pbrMetallicRoughness, mr = await tek(p.metallicRoughnessTexture), em = await tek(m.emissiveTexture, 1), o = new T.MeshStandardMaterial({ name: m.name, color: new T.Color().setRGB(...p.baseColorFactor.slice(0, 3)), map: await tek(p.baseColorTexture, 1), normalMap: await tek(m.normalTexture), roughnessMap: mr, metalnessMap: mr, roughness: p.roughnessFactor, metalness: p.metallicFactor, side: T.DoubleSide, alphaTest: m.alphaCutoff || 0 }); if (em) { o.emissiveMap = em; o.emissive.set('#fff'); } return o; }));
  return g.nodes.map((q) => { const p = g.meshes[q.mesh].primitives[0], geo = new T.BufferGeometry(); for (const [k, nk, m] of [['position', 'POSITION', 3], ['normal', 'NORMAL', 3], ['uv', 'TEXCOORD_0', 2]]) geo.setAttribute(k, new T.BufferAttribute(data(p.attributes[nk], Float32Array, m), m)); geo.setIndex(new T.BufferAttribute(data(p.indices, Uint32Array, 1), 1)); return { nama: q.name, geo, bahan: bahan[p.material] }; });
}
/** MODEL[nama] = [{ nama, geo, bahan }]; null bila berkasnya tak terbaca (mesin lalu memakai bentuk lamanya). */
export const MODEL = Object.fromEntries(await Promise.all(DAFTAR.map(async (n) => [n, await baca(n).catch((e) => { console.warn('Model tidak termuat:', String(e)); return null; })])));
/** Grup siap pakai. ubah(bahan) menyetel salinan bahannya; dunia = bayangan + ikut lapisan dunia. */
export const model = (nama, { ubah, dunia = 1, pilih } = {}) => { const G = new T.Group(); for (const p of MODEL[nama]) { if (pilih && !pilih(p)) continue; const b = p.bahan.clone(); ubah?.(b); const m = new T.Mesh(p.geo, b); if (dunia) { m.castShadow = m.receiveShadow = true; m.layers.enable(1); } G.add(m); } return G; };
