"""Penghubung Poly Haven (polyhaven.com, semua aset CC0: bebas dipakai termasuk untuk video yang menghasilkan uang; tanpa akun atau kunci).
  python3 scripts/polyhaven.py cari lantern [--jenis models|textures|hdris]
  python3 scripts/polyhaven.py model wooden_bucket_01 [--px 512]      -> benda di bidikan: {"jenis": "ph_wooden_bucket_01", "di": [x, z]}
  python3 scripts/polyhaven.py tekstur rock_face_03 --untuk tebing   (tebing balok bata papan kulit genteng ijuk plester tanah rumput pasir salju; --lepas: tanpa relief)
  python3 scripts/polyhaven.py daftar | hapus NAMA"""
import argparse, hashlib, io, json, struct, sys, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image
D = Path(__file__).resolve().parent.parent / "engine/model/polyhaven"; API = "https://api.polyhaven.com/"
def ambil(u, md5=None):
    b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "asset-client/1.0"}), timeout=60).read()
    if md5 and hashlib.md5(b).hexdigest() != md5: sys.exit(f"Unduhan rusak: {u}")
    return b
LAPIS = ["tebing", "balok", "bata", "papan", "kulit", "genteng", "ijuk", "plester", "tanah", "rumput", "pasir", "salju"]
js = lambda q: json.loads(ambil(API + q)); IS = D / "isi.json"
isi = lambda: json.loads(IS.read_text()) if IS.exists() else {"model": {}, "tekstur": {}}
def simpan(d):
    """daftar.js ikut dihitung sidik mesin, jadi bingkai lama otomatis digambar ulang bila aset berubah."""
    D.mkdir(parents=True, exist_ok=True); IS.write_text(json.dumps(d, indent=1, ensure_ascii=False)); h = hashlib.sha1(b"".join(p.read_bytes() for p in sorted(D.iterdir()) if p.suffix in (".glb", ".jpg"))).hexdigest()[:10]
    (D / "daftar.js").write_text(f"// Dibuat scripts/polyhaven.py, jangan disunting. Isi: {h}\nexport const PH_MODEL = {json.dumps(sorted(d['model']))};\nexport const PH_TEKSTUR = {json.dumps({k: v['id'] for k, v in d['tekstur'].items()})};\n")
    B = [f"| {n} | {v['nama']} | {', '.join(v['pembuat'])} | model |" for n, v in sorted(d["model"].items())] + [f"| {v['id']} | {v['nama']} | {', '.join(v['pembuat'])} | tekstur {k} |" for k, v in d["tekstur"].items()]
    (D / "KREDIT.md").write_text("# Aset Poly Haven (CC0)\n| Berkas | Karya | Pembuat | Dipakai sebagai |\n|---|---|---|---|\n" + "\n".join(B) + "\n")
def matriks(n):
    if "matrix" in n: return np.array(n["matrix"], float).reshape(4, 4).T
    M = np.eye(4); x, y, z, w = n.get("rotation", [0, 0, 0, 1]); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
    M[:3, :3] = R * np.array(n.get("scale", [1, 1, 1])); M[:3, 3] = n.get("translation", [0, 0, 0]); return M
def pasang_model(id, px, paksa=False):
    info = js("info/" + id)
    if info["type"] != 2: sys.exit(f"{id} bukan model.")
    if info.get("polycount", 0) > 60000 and not paksa: sys.exit(f"{id} terlalu berat ({info['polycount']} segi). Pilih yang di bawah 60.000, atau pakai --paksa.")
    f = js("files/" + id)["gltf"]["1k"]["gltf"]; g = json.loads(ambil(f["url"], f["md5"])); L = f["include"]; berkas = {}
    muat = lambda u: berkas.setdefault(u, ambil(L[u]["url"], L[u]["md5"])); buf = [muat(b["uri"]) for b in g["buffers"]]
    TP = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; N = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
    def data(i):
        a = g["accessors"][i]; v = g["bufferViews"][a["bufferView"]]; t = np.dtype(TP[a["componentType"]]); n = N[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); s = v.get("byteStride", t.itemsize * n)
        return np.ndarray((a["count"], n), t, buf[v["buffer"]], o, (s, t.itemsize)).copy()
    K = {}
    def jalan(i, M):
        n = g["nodes"][i]; M = M @ matriks(n)
        if "mesh" in n:
            for p in g["meshes"][n["mesh"]]["primitives"]:
                A = p["attributes"]; P = data(A["POSITION"]) @ M[:3, :3].T + M[:3, 3]; Q = data(A["NORMAL"]) @ np.linalg.inv(M[:3, :3]); Q /= np.linalg.norm(Q, axis=1, keepdims=True) + 1e-9
                uv = data(A["TEXCOORD_0"]) if "TEXCOORD_0" in A else np.zeros((len(P), 2)); I = data(p["indices"]).ravel() if "indices" in p else np.arange(len(P)); K.setdefault(p.get("material", 0), []).append((P, Q, uv, I))
        for c in n.get("children", []): jalan(c, M)
    for i in g["scenes"][g.get("scene", 0)]["nodes"]: jalan(i, np.eye(4))
    semua = np.concatenate([q[0] for v in K.values() for q in v]); lo, hi = semua.min(0), semua.max(0); geser = np.array([(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2])  # berdiri di titik asal
    bv, ac, im, tx, mt, ms, nd, bin = [], [], [], [], [], [], [], bytearray()
    def tulis(b):
        while len(bin) % 4: bin.append(0)
        bv.append({"buffer": 0, "byteOffset": len(bin), "byteLength": len(b)}); bin.extend(b); return len(bv) - 1
    peta = {}
    def tek(q):
        if not q: return None
        s = g["textures"][q["index"]]["source"]
        if s not in peta:
            m = Image.open(io.BytesIO(muat(g["images"][s]["uri"]))); alfa = m.mode in ("RGBA", "LA"); m = m.convert("RGBA" if alfa else "RGB"); m.thumbnail((px, px), Image.LANCZOS); o = io.BytesIO(); m.save(o, "PNG" if alfa else "JPEG", **({} if alfa else {"quality": 90})); im.append({"bufferView": tulis(o.getvalue()), "mimeType": "image/png" if alfa else "image/jpeg"}); tx.append({"source": len(im) - 1}); peta[s] = len(tx) - 1
        return {"index": peta[s]}
    for k, v in K.items():
        o = 0; PI = []
        for q in v: PI.append(q[3].astype(np.uint32) + o); o += len(q[0])
        at = [np.concatenate([q[j] for q in v]).astype(np.float32) for j in range(3)]; at[0] = (at[0] - geser).astype(np.float32); at.append(np.concatenate(PI).astype(np.uint32)); ix = []
        for a, tp, ct in zip(at, ["VEC3", "VEC3", "VEC2", "SCALAR"], [5126, 5126, 5126, 5125]):
            q = {"bufferView": tulis(a.tobytes()), "componentType": ct, "count": len(a), "type": tp}
            if not ix: q |= {"min": a.min(0).tolist(), "max": a.max(0).tolist()}
            ac.append(q); ix.append(len(ac) - 1)
        m = g["materials"][k]; p = m.get("pbrMetallicRoughness", {}); u = {"baseColorFactor": p.get("baseColorFactor", [1, 1, 1, 1]), "metallicFactor": p.get("metallicFactor", 1), "roughnessFactor": p.get("roughnessFactor", 1)}
        for n in ("baseColorTexture", "metallicRoughnessTexture"):
            if t := tek(p.get(n)): u[n] = t
        b = {"name": m.get("name", ""), "pbrMetallicRoughness": u}
        for n in ("normalTexture", "emissiveTexture"):
            if t := tek(m.get(n)): b[n] = t
        if m.get("alphaMode") in ("MASK", "BLEND"): b |= {"alphaMode": "MASK", "alphaCutoff": m.get("alphaCutoff", .5)}
        mt.append(b); ms.append({"primitives": [{"attributes": {"POSITION": ix[0], "NORMAL": ix[1], "TEXCOORD_0": ix[2]}, "indices": ix[3], "material": len(mt) - 1}]}); nd.append({"mesh": len(ms) - 1, "name": m.get("name", id)})
    while len(bin) % 4: bin.append(0)
    j = json.dumps({"asset": {"version": "2.0", "generator": "polyhaven.py"}, "scene": 0, "scenes": [{"nodes": list(range(len(nd)))}], "nodes": nd, "meshes": ms, "materials": mt, "textures": tx, "images": im, "accessors": ac, "bufferViews": bv, "buffers": [{"byteLength": len(bin)}]}).encode(); j += b" " * (-len(j) % 4)
    D.mkdir(parents=True, exist_ok=True); (D / f"{id}.glb").write_bytes(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(bin)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(bin), b"BIN\0") + bytes(bin))
    d = isi(); uk = (hi - lo).round(2).tolist(); d["model"][id] = {"nama": info["name"], "pembuat": list(info["authors"]), "ukuran_m": uk, "segi": sum(len(q[3]) // 3 for v in K.values() for q in v)}; simpan(d); print(f"ph_{id}: {uk} m, {d['model'][id]['segi']} segi, {(D / f'{id}.glb').stat().st_size // 1024} KB")
def pasang_tekstur(id, untuk, px=512):
    info = js("info/" + id); f = js("files/" + id); q = lambda *K: next(f[k]["1k"]["jpg"] for k in K if k in f and "jpg" in f[k]["1k"]); buka = lambda r: Image.open(io.BytesIO(ambil(r["url"], r["md5"]))).convert("RGB").resize((px, px), Image.LANCZOS)
    n = np.asarray(buka(q("nor_gl")), float); w = np.asarray(buka(q("Diffuse", "diffuse", "diff_png")), float) @ [.3, .59, .11]; w = np.clip(127.5 + (w - w.mean()) / (w.std() + 1e-6) * 38, 0, 255)
    Image.fromarray(np.dstack([n[..., 0], n[..., 1], w]).round().astype(np.uint8)).save(D / f"{untuk}.jpg", quality=92, subsampling=0); d = isi(); d["tekstur"][untuk] = {"id": id, "nama": info["name"], "pembuat": list(info["authors"])}; simpan(d); print(f"tekstur {untuk} -> {id}")
if __name__ == "__main__":
    A = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); A.add_argument("apa", choices=["cari", "model", "tekstur", "daftar", "hapus"]); A.add_argument("nama", nargs="*"); A.add_argument("--jenis", default="models"); A.add_argument("--untuk", choices=LAPIS); A.add_argument("--px", type=int, default=512); A.add_argument("--paksa", action="store_true"); A.add_argument("--lepas", action="store_true"); a = A.parse_args()
    if a.apa == "cari":
        for n, v in sorted(js("assets?t=" + a.jenis).items(), key=lambda q: -q[1].get("download_count", 0)):
            if all(k.lower() in " ".join([n, v["name"], *v.get("tags", []), *v.get("categories", [])]).lower() for k in a.nama): print(n, "|", v["name"], "|", f"{v['polycount']} segi" if "polycount" in v else "", "|", f"https://polyhaven.com/a/{n}")
    elif a.apa == "model":
        for n in a.nama: pasang_model(n, a.px, a.paksa)
    elif a.apa == "tekstur":
        if not a.untuk: sys.exit("Sebutkan --untuk: " + ", ".join(LAPIS))
        if a.lepas: d = isi(); d["tekstur"].pop(a.untuk, None); (D / f"{a.untuk}.jpg").unlink(missing_ok=True); simpan(d)
        else: pasang_tekstur(a.nama[0], a.untuk)
    elif a.apa == "hapus":
        d = isi()
        for n in a.nama:
            if d["model"].pop(n, None): (D / f"{n}.glb").unlink(missing_ok=True)
        simpan(d)
    else: print(json.dumps(isi(), indent=1, ensure_ascii=False))
