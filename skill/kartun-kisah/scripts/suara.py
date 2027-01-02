"""VO: buat suara AI (Supertonic 3, lokal) atau pakai rekaman pengguna, lalu cari waktu tiap kata."""
import re, subprocess, difflib
import numpy as np
SR = 44100

def baca(path, sr=SR):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    if p.returncode: raise SystemExit(f"Audio tidak terbaca: {path}\n{p.stderr.decode()}")
    return np.frombuffer(p.stdout, np.float32).copy()

def tulis(path, x, sr=SR):
    x = np.asarray(x, np.float32); ch = 1 if x.ndim == 1 else x.shape[1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", str(ch), "-i", "-", "-c:a", "pcm_s16le", str(path)], input=np.clip(x, -1, 1).tobytes(), check=True)

polos = lambda s: s.replace("*", "")

def _pangkas(x, th=0.012, pad=0.03):
    i = np.flatnonzero(np.abs(x) > th)
    if not len(i): return x
    p = int(pad * SR); return x[max(0, i[0] - p): i[-1] + 2 * p]

def rapikan(x):
    """Rekaman pengguna: samakan kerasnya, buang hening di awal dan akhir (jeda di tengah dibiarkan)."""
    if not len(x) or np.max(np.abs(x)) < 1e-4: raise SystemExit("Rekaman kosong atau tidak bersuara")
    n = int(.03 * SR); e = np.sqrt(np.mean(x[: len(x) // n * n].reshape(-1, n) ** 2, 1)); amb = max(.12 * np.percentile(e, 95), 2.5 * np.percentile(e, 5)); i = np.flatnonzero(e > min(amb, .5 * e.max()))
    x = x[max(0, (i[0] - 2) * n): (i[-1] + 5) * n]; return np.tanh(x * (0.12 / np.sqrt(np.mean(e[i] ** 2))) * 1.1).astype(np.float32) / 1.1

def tts(naskah, suara="klon", tempo=1.0, langkah=16):
    """Kembalikan (gelombang penuh, [(mulai, selesai)] per baris). Bawaan 'klon' = klon suara asli video kv1media."""
    pakai_klon = (not suara or str(suara).lower().startswith(("klon", "kv", "asli")) or any(str(b.get("suara", "")).lower().startswith(("klon", "kv")) for b in naskah))
    if pakai_klon:
        import klon_suara
        return klon_suara.tts_klon(naskah, suara=suara or "klon", tempo=tempo, langkah=langkah)
    from supertonic import TTS
    m = TTS(auto_download=True); st = m.get_voice_style(suara); out, batas, t = [], [], 0.0
    for b in naskah:
        w, _ = m.synthesize(polos(b.get("ucapan", b["teks"])), voice_style=st, lang="id", speed=b.get("tempo", tempo), total_steps=langkah)
        w = np.asarray(w).squeeze(); sr = getattr(m, "sample_rate", 44100)
        if sr != SR: w = np.interp(np.arange(0, len(w), sr / SR), np.arange(len(w)), w)
        w = _pangkas(w.astype(np.float32)); w *= 0.12 / (np.sqrt(np.mean(w[np.abs(w) > 0.01] ** 2)) + 1e-9); w = np.tanh(w * 1.1) / 1.1
        batas.append((t, t + len(w) / SR)); g = np.zeros(int(b.get("jeda", 0.28) * SR), np.float32); out += [w, g]; t += (len(w) + len(g)) / SR
    return np.concatenate(out), batas

def whisper(x, model="small"):
    from faster_whisper import WhisperModel
    a = np.interp(np.arange(0, len(x), SR / 16000), np.arange(len(x)), x).astype(np.float32)
    seg, _ = WhisperModel(model, device="cpu", compute_type="int8").transcribe(a, language="id", word_timestamps=True, vad_filter=False)
    return [(w.word.strip(), w.start, w.end) for s in seg for w in s.words]

_n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())

def sejajarkan(naskah, x, batas=None):
    """Waktu tiap kata naskah. Teks SELALU dari naskah; pengenal suara hanya dipakai untuk waktunya."""
    dengar = whisper(x); hs, ht = "", []
    for w, a, b in dengar:
        k = _n(w)
        for i, c in enumerate(k): hs += c; ht.append((a + (b - a) * i / len(k), a + (b - a) * (i + 1) / len(k)))
    kata = [(bi, w) for bi, b in enumerate(naskah) for w in b["teks"].split()]
    ss, own = "", []
    for i, (_, w) in enumerate(kata):
        for c in _n(w): ss += c; own.append(i)
    sm = difflib.SequenceMatcher(None, ss, hs, autojunk=False); t0, t1 = [None] * len(ss), [None] * len(ss)
    for a, b, n in sm.get_matching_blocks():
        for q in range(n): t0[a + q], t1[a + q] = ht[b + q]
    mirip = sm.ratio()
    # kalau batas baris sudah pasti (TTS), jaga waktu tetap di dalam barisnya
    lo = [batas[kata[o][0]][0] if batas else 0 for o in own]; hi = [batas[kata[o][0]][1] if batas else len(x) / SR for o in own]
    for i in range(len(ss)):
        if t0[i] is not None and not (lo[i] - .15 <= t0[i] <= hi[i] + .15): t0[i] = None
    known = [(i, t0[i]) for i in range(len(ss)) if t0[i] is not None]
    if batas:
        pos = {}
        for i, o in enumerate(own): pos.setdefault(kata[o][0], []).append(i)
        for bi, ix in pos.items(): known += [(ix[0], batas[bi][0] + .02), (ix[-1] + .99, batas[bi][1] - .05)]
    known = sorted(dict(known).items()); X = [k[0] for k in known]; Y = np.maximum.accumulate([k[1] for k in known])
    f = lambda i: float(np.interp(i, X, Y)); hasil = []
    for wi, (bi, w) in enumerate(kata):
        ix = [i for i, o in enumerate(own) if o == wi]
        if not ix: hasil.append({"baris": bi, "kata": w, "t0": hasil[-1]["t1"] if hasil else 0, "t1": hasil[-1]["t1"] if hasil else 0}); continue
        hasil.append({"baris": bi, "kata": w, "t0": f(ix[0]), "t1": f(ix[-1] + .99)})
    if not batas and hasil:
        n = int(.02 * SR); e = np.sqrt(np.mean(x[: len(x) // n * n].reshape(-1, n) ** 2, 1)); on = np.flatnonzero(e > .1 * np.percentile(e, 95))
        for k in hasil:
            j = on[np.searchsorted(on, int(k["t0"] / .02)):][:1]
            if len(j) and j[0] * .02 < k["t1"]: k["t0"] = max(k["t0"], float(j[0] * .02))
    return hasil, mirip, " ".join(w for w, _, _ in dengar)

def potong_subtitle(kata, maks=13, akhir=None):
    """Potongan 1-2 kata, putus di tanda baca dan pergantian baris."""
    out, cur = [], []
    def flush():
        if cur: out.append({"t0": round(cur[0]["t0"], 3), "t1": round(min(cur[-1]["t1"], cur[-1]["t0"] + 1.1), 3), "teks": polos(" ".join(k["kata"] for k in cur)), "aksen": any("*" in k["kata"] for k in cur), "baris": cur[0]["baris"]}); cur.clear()
    for k in kata:
        if cur and (len(polos(" ".join(q["kata"] for q in cur + [k]))) > maks or len(cur) >= 2 or k["baris"] != cur[-1]["baris"] or re.search(r"[.,!?:;]\*?$", cur[-1]["kata"]) or ("*" in k["kata"]) != ("*" in cur[-1]["kata"])): flush()
        cur.append(k)
    flush()
    for a, b in zip(out, out[1:]): a["t1"] = b["t0"] if b["t0"] - a["t1"] < 0.35 else round(a["t1"] + 0.15, 3)
    if out: out[-1]["t1"] = round(out[-1]["t1"] + 0.35, 3)
    return out

def srt(sub):
    f = lambda t: "%02d:%02d:%02d,%03d" % (int(t // 3600), int(t // 60 % 60), int(t % 60), int(round(t % 1 * 1000)) % 1000)
    return "\n".join(f"{i}\n{f(s['t0'])} --> {f(s['t1'])}\n{s['teks']}\n" for i, s in enumerate(sub, 1))
