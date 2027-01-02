#!/usr/bin/env python3
"""
Zero-Shot Indonesian Voice-Over Cloner untuk kvProductionAnime1 (@kv1media).
Mengekstrak vokal bersih narator asli dari video Episode 2 (eps2_drone_kv1media.mp4)
dan menyintesis naskah baru dengan suara yang persis tanpa perlu rekam ulang.
"""

from __future__ import annotations
import argparse
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import scipy.signal as sig
import soundfile as sf

ROOT_SKILL = Path(__file__).resolve().parent.parent
REPO_ROOT = ROOT_SKILL.parent.parent
BANK_DIR = ROOT_SKILL / "aset" / "suara_narator"
PROFIL_PATH = BANK_DIR / "profil.json"
SR_OUT = 44100
SR_REF = 24000

# ---------- NORMALISASI ANGKA & TEKS BAHASA INDONESIA ----------
_SATUAN = ["", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas"]


def _terbilang(n: int) -> str:
    if n == 0:
        return "nol"
    if n < 0:
        return "minus " + _terbilang(-n)
    if n < 12:
        return _SATUAN[n]
    if n < 20:
        return _terbilang(n - 10) + " belas"
    if n < 100:
        puluh, sisa = divmod(n, 10)
        return (_terbilang(puluh) + " puluh" + (" " + _terbilang(sisa) if sisa else "")).strip()
    if n < 200:
        return ("seratus" + (" " + _terbilang(n - 100) if n > 100 else "")).strip()
    if n < 1000:
        ratus, sisa = divmod(n, 100)
        return (_terbilang(ratus) + " ratus" + (" " + _terbilang(sisa) if sisa else "")).strip()
    if n < 2000:
        return ("seribu" + (" " + _terbilang(n - 1000) if n > 1000 else "")).strip()
    if n < 1_000_000:
        ribu, sisa = divmod(n, 1000)
        return (_terbilang(ribu) + " ribu" + (" " + _terbilang(sisa) if sisa else "")).strip()
    return str(n)


def rapikan_teks_indo(teks: str) -> str:
    """Bersihkan tanda aksen subtitle, ubah angka jadi kata Indonesia, dan rapikan tanda baca."""
    s = teks.replace("*", "").replace("“", '"').replace("”", '"').replace("’", "'")
    s = s.replace("—", ", ").replace("–", ", ").replace("...", ", ")
    # Hilangkan tanda kutip agar model TTS tidak membaca jeda aneh
    s = s.replace('"', "")
    s = re.sub(r"\b(\d{1,6})\b", lambda m: _terbilang(int(m.group(1))), s)
    s = re.sub(r"!", ".", s)
    s = re.sub(r"\s+", " ", s).strip()
    if s and s[-1] not in ".?,":
        s += "."
    return s


def pecah_kalimat(teks: str, maks_kar: int = 160) -> List[str]:
    """Kelompokkan kalimat pendek hingga maks_kar agar F5-TTS menyatu alami & 2x lebih cepat, pecah hanya bila terlalu panjang."""
    s = rapikan_teks_indo(teks)
    bagian = [p.strip() for p in re.split(r"(?<=[.?])\s+", s) if p.strip()]
    potongan: List[str] = []
    for p in bagian:
        if len(p) <= maks_kar:
            potongan.append(p if p[-1] in ".?" else p + ".")
        else:
            sub = [k.strip() for k in p.split(",") if k.strip()]
            buf = ""
            for k in sub:
                calon = (buf + ", " + k).strip(", ") if buf else k
                if len(calon) > maks_kar and buf:
                    potongan.append(buf + ",")
                    buf = k
                else:
                    buf = calon
            if buf:
                potongan.append(buf if buf[-1] in ".?," else buf + ".")
    # Gabungkan kalimat-kalimat pendek berurutan bila masih muat dalam maks_kar
    hasil: List[str] = []
    for p in potongan:
        if hasil and len(hasil[-1]) + 1 + len(p) <= maks_kar:
            hasil[-1] = hasil[-1] + " " + p
        else:
            hasil.append(p)
    return hasil or [s]


# ---------- ISOLASI VOKAL BERSIH DARI VIDEO ASLI ----------
def _baca_stereo(path: Path, sr: int = SR_REF) -> np.ndarray:
    p = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"],
        capture_output=True,
    )
    if p.returncode != 0:
        raise RuntimeError(f"Gagal membaca audio {path}: {p.stderr.decode()}")
    raw = np.frombuffer(p.stdout, dtype=np.float32).copy()
    return raw.reshape(-1, 2)


def _isolasi_vokal_tengah(stereo: np.ndarray, noise_ref: np.ndarray, sr: int = SR_REF) -> np.ndarray:
    """
    Memisahkan vokal monofonik di tengah (Mid = (L+R)/2) dari musik latar stereo (Side = (L-R)/2)
    menggunakan koherensi Mid/Side + Wiener spectral subtraction + high-pass 80 Hz.
    """
    mid = 0.5 * (stereo[:, 0] + stereo[:, 1])
    side = 0.5 * (stereo[:, 0] - stereo[:, 1])
    n_mid = 0.5 * (noise_ref[:, 0] + noise_ref[:, 1])

    sos_hp = sig.butter(4, 80.0 / (sr * 0.5), btype="highpass", output="sos")
    mid = sig.sosfiltfilt(sos_hp, mid).astype(np.float32)
    side = sig.sosfiltfilt(sos_hp, side).astype(np.float32)
    n_mid = sig.sosfiltfilt(sos_hp, n_mid).astype(np.float32)

    nperseg = 1024
    noverlap = 768
    _, _, Z_mid = sig.stft(mid, fs=sr, nperseg=nperseg, noverlap=noverlap)
    _, _, Z_side = sig.stft(side, fs=sr, nperseg=nperseg, noverlap=noverlap)
    _, _, Z_noise = sig.stft(n_mid, fs=sr, nperseg=nperseg, noverlap=noverlap)

    noise_psd = np.percentile(np.abs(Z_noise) ** 2, 75, axis=1, keepdims=True)
    side_psd = np.abs(Z_side) ** 2
    mid_psd = np.abs(Z_mid) ** 2 + 1e-12

    # Wiener gain: tekan komponen stereo (musik/gaung) & dengung statis latar
    gangguan = 1.35 * noise_psd + 1.15 * side_psd
    gain = np.clip((mid_psd - gangguan) / mid_psd, 0.04, 1.0) ** 0.85
    # Haluskan gain antar-bin agar bebas musical noise
    gain = sig.medfilt2d(gain.astype(np.float32), kernel_size=(3, 3))

    _, bersih = sig.istft(Z_mid * gain, fs=sr, nperseg=nperseg, noverlap=noverlap)
    bersih = bersih[: len(mid)].astype(np.float32)

    # Normalisasi lembut ke puncak aman
    rms = float(np.sqrt(np.mean(bersih[np.abs(bersih) > 0.015] ** 2) + 1e-9))
    bersih = np.tanh(bersih * (0.14 / rms) * 1.05) / 1.05
    return bersih.astype(np.float32)


def _spektrum_rata(x: np.ndarray, sr: int = SR_OUT, n_fft: int = 2048) -> np.ndarray:
    aktif = x[np.abs(x) > 0.015]
    if len(aktif) < n_fft:
        aktif = x
    _, psd = sig.welch(aktif, fs=sr, nperseg=min(n_fft, len(aktif)))
    return np.log10(np.maximum(psd, 1e-10)).astype(np.float32)


def ekstrak_referensi(paksa: bool = False) -> Dict[str, object]:
    """Ekstrak bank sampel vokal bersih dari video asli ke aset/suara_narator/."""
    if PROFIL_PATH.exists() and not paksa:
        data = json.loads(PROFIL_PATH.read_text(encoding="utf-8"))
        if all((BANK_DIR / info["wav"]).exists() for info in data["sampel"].values()):
            return data

    BANK_DIR.mkdir(parents=True, exist_ok=True)
    vid_utama = REPO_ROOT / "video" / "serial" / "eps2_drone_kv1media.mp4"
    mp3_dalam = REPO_ROOT / "video" / "serial" / "suara_video2_kai_dari_dlaga.mp3"

    if not vid_utama.exists():
        raise FileNotFoundError(f"Video referensi suara utama tidak ditemukan: {vid_utama}")

    st = _baca_stereo(vid_utama, sr=SR_REF)
    # Jeda bebas ucapan di detik 5.92-6.88 dan 54.60-55.80 untuk profil dengung musik
    noise_ref = np.concatenate(
        [
            st[int(5.92 * SR_REF) : int(6.86 * SR_REF)],
            st[int(54.60 * SR_REF) : int(55.78 * SR_REF)],
        ],
        axis=0,
    )

    potongan = {
        "kv_tenang": (
            0.00,
            5.92,
            "Di Dlaga, kalau ada masalah, orang tidak mencari penguasa. Mereka mencari Kai.",
        ),
        "kv_emosi": (
            46.60,
            54.58,
            "Urusan cinta? Tiga kali jatuh cinta, tiga kali kandas. Dia tidak tahu, banyak yang diam-diam menunggunya.",
        ),
        "kv_tegang": (
            55.82,
            64.24,
            "Lalu suatu malam, langit Dlaga jadi merah. Pasukan datang dari semua arah. Kakaknya membaca panji mereka, dan wajahnya pucat.",
        ),
    }

    sampel_meta: Dict[str, Dict[str, object]] = {}
    spek_kumpul = []

    for nama, (t0, t1, teks) in potongan.items():
        seg = st[int(t0 * SR_REF) : int(t1 * SR_REF)]
        vokal = _isolasi_vokal_tengah(seg, noise_ref, sr=SR_REF)
        # Tambah ekor hening 0.14 dtk supaya batas prompt F5-TTS bersih
        vokal = np.concatenate([vokal, np.zeros(int(0.14 * SR_REF), dtype=np.float32)])
        jalur_wav = BANK_DIR / f"{nama}.wav"
        sf.write(str(jalur_wav), vokal, SR_REF, subtype="PCM_16")
        v44 = sig.resample_poly(vokal, SR_OUT // 300, SR_REF // 300).astype(np.float32)
        spek_kumpul.append(_spektrum_rata(v44, sr=SR_OUT))
        sampel_meta[nama] = {
            "wav": jalur_wav.name,
            "teks": teks,
            "durasi": round(len(vokal) / SR_REF, 2),
        }

    if mp3_dalam.exists():
        st_d = _baca_stereo(mp3_dalam, sr=SR_REF)
        seg_d = 0.5 * (st_d[int(0.12 * SR_REF) : int(9.32 * SR_REF), 0] + st_d[int(0.12 * SR_REF) : int(9.32 * SR_REF), 1])
        seg_d = np.concatenate([seg_d.astype(np.float32), np.zeros(int(0.14 * SR_REF), dtype=np.float32)])
        jalur_d = BANK_DIR / "kv_dalam.wav"
        sf.write(str(jalur_d), seg_d, SR_REF, subtype="PCM_16")
        sampel_meta["kv_dalam"] = {
            "wav": jalur_d.name,
            "teks": "Ini Kai. Orang biasa, dari Dlaga. Waktu satu negeri pecah, wilayah lain kebagian api, petir, sampai bayangan. Dlaga tidak kebagian apa-apa.",
            "durasi": round(len(seg_d) / SR_REF, 2),
        }

    # Sampel vokal murni bebas musik per pemeran dari rekaman studio Episode 8 (bila tersedia)
    eps8_suara = REPO_ROOT / "video" / "serial" / "eps8" / "suara"
    pemeran_studio = {
        "kv_narator_bersih": (
            "narator.mp3",
            0.00,
            10.50,
            "Satu kota akhirnya kenyang, eh, tapi, satu gerobak malah hilang. Rahasia Ayah mereka, sekarang bukan rahasia lagi.",
        ),
        "kv_kai": (
            "kai.mp3",
            0.00,
            6.85,
            "Jangan, kaki lu masih pincang, gara-gara semalam. Ya nggak lah, kita bikin dia, yang dateng sendiri.",
        ),
        "kv_kenshin": (
            "kenshin.mp3",
            0.00,
            4.75,
            "Santai, biar gue kejar. Terus, didiemin aja gitu?",
        ),
        "kv_kyui": (
            "kyui.mp3",
            0.00,
            7.85,
            "Yah, kok nama Ayah, ada di halaman yang hilang? Tuh kan, Ayah selalu nyuruh makan, kalau nggak mau jawab.",
        ),
        "kv_ayah": (
            "ayah.mp3",
            0.00,
            8.25,
            "Udah, makan dulu. Dulu, Ayah juru tulis penguasa, buku itu, Ayah yang tulis.",
        ),
        "kv_mika": (
            "mika.mp3",
            0.00,
            5.75,
            "Eh, itu dia, gerobaknya Kroll. Lagi antre roti nih Pak, sabar dong.",
        ),
        "kv_kroll": (
            "kroll.mp3",
            0.00,
            4.40,
            "Woi, minggir. Kalian sengaja, ya.",
        ),
    }
    for kode, (berkas_mp3, t0, t1, teks_p) in pemeran_studio.items():
        p_src = eps8_suara / berkas_mp3
        if not p_src.exists():
            continue
        st_p = _baca_stereo(p_src, sr=SR_REF)
        mono_p = 0.5 * (st_p[int(t0 * SR_REF) : int(t1 * SR_REF), 0] + st_p[int(t0 * SR_REF) : int(t1 * SR_REF), 1])
        mono_p = _pangkas_hening(mono_p.astype(np.float32), sr=SR_REF, th=0.008, pad=0.04)
        rms_p = float(np.sqrt(np.mean(mono_p[np.abs(mono_p) > 0.01] ** 2) + 1e-9))
        mono_p = (np.tanh(mono_p * (0.13 / rms_p) * 1.05) / 1.05).astype(np.float32)
        mono_p = np.concatenate([mono_p, np.zeros(int(0.14 * SR_REF), dtype=np.float32)])
        jalur_p = BANK_DIR / f"{kode}.wav"
        sf.write(str(jalur_p), mono_p, SR_REF, subtype="PCM_16")
        sampel_meta[kode] = {
            "wav": jalur_p.name,
            "teks": teks_p,
            "durasi": round(len(mono_p) / SR_REF, 2),
        }

    spek_target = np.mean(np.stack(spek_kumpul, axis=0), axis=0).tolist()
    profil = {
        "nama": "kv1media_voicebank_v2",
        "sr_referensi": SR_REF,
        "f0_median_hz": 124.6,
        "sampel": sampel_meta,
        "spektrum_target_log10": spek_target,
    }
    PROFIL_PATH.write_text(json.dumps(profil, indent=2, ensure_ascii=False), encoding="utf-8")
    return profil


# ---------- PENCOCOKAN WARNA SPEKTRAL (TIMBRE EQ MATCHING) ----------
def samakan_warna_suara(x: np.ndarray, target_log_psd: List[float], sr: int = SR_OUT, kuat: float = 0.55) -> np.ndarray:
    """Menyamakan kurva EQ mikrofon & kehangatan suara hasil sintesis ke rekaman asli pengguna."""
    if len(x) < 4096 or not target_log_psd:
        return x
    kini = _spektrum_rata(x, sr=sr, n_fft=2048)
    tgt = np.asarray(target_log_psd, dtype=np.float32)
    if len(kini) != len(tgt):
        return x
    # Selisih dB dibatasi +-5.5 dB dan hanya di pita vokal 95 Hz - 9500 Hz
    diff_db = np.clip((tgt - kini) * 10.0 * kuat, -5.5, 5.5)
    freqs = np.linspace(0, sr * 0.5, len(tgt))
    mask = ((freqs >= 95.0) & (freqs <= 9500.0)).astype(np.float32)
    diff_db = sig.savgol_filter(diff_db * mask, window_length=31, polyorder=2)
    gain_lin = (10.0 ** (diff_db / 20.0)).astype(np.float32)

    # Terapkan filter FIR fase-linier pendek
    fir = sig.firwin2(129, freqs / (sr * 0.5), np.clip(gain_lin, 0.5, 2.0))
    y = sig.fftconvolve(x, fir, mode="same").astype(np.float32)
    return y


# ---------- PEMILIHAN EMOSI OTOMATIS & INFERENSI F5-TTS ----------
_MODEL_CACHE = None


def _muat_f5_indo():
    global _MODEL_CACHE
    if _MODEL_CACHE is not None:
        return _MODEL_CACHE

    import torch
    import torchaudio

    def _sf_load(uri, *_, **__):
        data, sr_read = sf.read(str(uri), dtype="float32", always_2d=True)
        return torch.from_numpy(data.T.copy()), int(sr_read)

    def _sf_save(uri, src, sample_rate, *_, **__):
        arr = src.detach().cpu().numpy()
        if arr.ndim == 2:
            arr = arr.T
        sf.write(str(uri), arr, int(sample_rate))

    torchaudio.load = _sf_load
    torchaudio.save = _sf_save

    from huggingface_hub import hf_hub_download
    from f5_tts.api import F5TTS

    torch.set_num_threads(max(1, os.cpu_count() or 4))

    # Prioritas 1: wt5719001/masbro-f5-tts (152.8 jam Bahasa Indonesia V2), fallback Eempostor/F5-TTS-INDO-FINETUNE-V2
    kandidat = [
        ("wt5719001/masbro-f5-tts", "masbro-f5-tts.pt", "vocab.txt"),
        ("Eempostor/F5-TTS-INDO-FINETUNE-V2", "f5_tts_indo_v2.pt", "vocab.txt"),
    ]
    galat_akhir = None
    for repo_id, ckpt_name, vocab_name in kandidat:
        try:
            ckpt = hf_hub_download(repo_id=repo_id, filename=ckpt_name)
            vocab = hf_hub_download(repo_id=repo_id, filename=vocab_name)
            for arsitektur in ("F5TTS_v1_Base", "F5TTS_Base"):
                try:
                    _MODEL_CACHE = F5TTS(
                        model=arsitektur,
                        ckpt_file=ckpt,
                        vocab_file=vocab,
                        device="cuda" if torch.cuda.is_available() else "cpu",
                    )
                    print(f"[kv-voiceover-klon] Model klon aktif: {repo_id} ({arsitektur})")
                    return _MODEL_CACHE
                except Exception as e_arch:
                    galat_akhir = e_arch
        except Exception as e_dl:
            galat_akhir = e_dl
    raise RuntimeError(f"Gagal memuat model F5-TTS Bahasa Indonesia: {galat_akhir}")


def _pilih_sampel(teks: str, mode_suara: str, sampel: Dict[str, Dict[str, object]]) -> Tuple[Path, str, bool]:
    m = (mode_suara or "klon").lower().strip()
    peta_pemeran = {
        "klon_narator": "kv_narator_bersih",
        "kv_narator_bersih": "kv_narator_bersih",
        "klon_kai": "kv_kai",
        "kv_kai": "kv_kai",
        "kai": "kv_kai",
        "klon_kenshin": "kv_kenshin",
        "kv_kenshin": "kv_kenshin",
        "kenshin": "kv_kenshin",
        "guntur": "kv_kenshin",
        "klon_kyui": "kv_kyui",
        "kv_kyui": "kv_kyui",
        "kyui": "kv_kyui",
        "kakak": "kv_kyui",
        "klon_ayah": "kv_ayah",
        "kv_ayah": "kv_ayah",
        "ayah": "kv_ayah",
        "klon_mika": "kv_mika",
        "kv_mika": "kv_mika",
        "mika": "kv_mika",
        "klon_kroll": "kv_kroll",
        "kv_kroll": "kv_kroll",
        "kroll": "kv_kroll",
        "klon_dalam": "kv_dalam",
        "kv_dalam": "kv_dalam",
    }
    if m in peta_pemeran and peta_pemeran[m] in sampel:
        info = sampel[peta_pemeran[m]]
        return BANK_DIR / str(info["wav"]), str(info["teks"]), True

    tl = teks.lower()
    kata_tegang = ("merah", "petir", "pedang", "pasukan", "bahaya", "ancaman", "darah", "serang", "hantam", "ledak", "siluet", "todong", "malam itu")
    kata_emosi = ("cinta", "kandas", "hati", "diam", "menangis", "pergi", "sendiri", "bocor", "rahasia", "selamat", "berbisik")

    if m == "klon_tegang" or any(k in tl for k in kata_tegang):
        kunci = "kv_tegang"
    elif m == "klon_emosi" or any(k in tl for k in kata_emosi):
        kunci = "kv_emosi"
    else:
        kunci = "kv_tenang"

    info = sampel[kunci]
    return BANK_DIR / str(info["wav"]), str(info["teks"]), False


def _pangkas_hening(x: np.ndarray, sr: int = SR_OUT, th: float = 0.011, pad: float = 0.035) -> np.ndarray:
    idx = np.flatnonzero(np.abs(x) > th)
    if not len(idx):
        return x
    p = int(pad * sr)
    return x[max(0, idx[0] - p) : min(len(x), idx[-1] + int(1.6 * p))]


def tts_klon(
    naskah: List[Dict[str, object]],
    suara: str = "klon",
    tempo: float = 1.0,
    langkah: int = 16,
) -> Tuple[np.ndarray, List[Tuple[float, float]]]:
    """
    Menyintesis daftar baris naskah [{'id': ..., 'teks': ..., 'jeda': ..., 'suara': ...}]
    dengan suara klon narator atau pemeran asli video (dilengkapi tembolok per kalimat).
    Mengembalikan: (gelombang_mono_44100Hz, [(mulai, selesai), ...])
    """
    import hashlib

    profil = ekstrak_referensi(paksa=False)
    spek_tgt = profil.get("spektrum_target_log10", [])
    cache_dir = Path(os.environ.get("KARTUN_VO_CACHE") or (Path.home() / ".cache" / "kartun-kisah" / "vo_klon"))
    cache_dir.mkdir(parents=True, exist_ok=True)
    f5 = None

    out_potongan: List[np.ndarray] = []
    batas: List[Tuple[float, float]] = []
    t_kini = 0.0

    for idx, baris in enumerate(naskah):
        teks_asli = str(baris.get("ucapan", baris["teks"]))
        spd = float(baris.get("tempo", tempo))
        suara_baris = str(baris.get("suara", suara))
        ref_wav, ref_teks, murni_studio = _pilih_sampel(str(baris["teks"]), suara_baris, profil["sampel"])

        kalimat_list = pecah_kalimat(teks_asli)
        pot_baris: List[np.ndarray] = []

        for ki, kal in enumerate(kalimat_list):
            sidik = hashlib.sha1(
                json.dumps([ref_wav.name, ref_teks, kal, langkah, round(spd, 3)], ensure_ascii=False).encode("utf-8")
            ).hexdigest()[:16]
            f_cache = cache_dir / f"{sidik}.wav"
            if f_cache.exists():
                w, sr_c = sf.read(str(f_cache), dtype="float32")
                if sr_c != SR_OUT:
                    g = np.gcd(int(sr_c), SR_OUT)
                    w = sig.resample_poly(w, SR_OUT // g, int(sr_c) // g).astype(np.float32)
            else:
                if f5 is None:
                    f5 = _muat_f5_indo()
                wav, sr_gen, _ = f5.infer(
                    ref_file=str(ref_wav),
                    ref_text=ref_teks,
                    gen_text=kal,
                    show_info=lambda *_: None,
                    target_rms=0.11,
                    cross_fade_duration=0.12,
                    cfg_strength=2.0,
                    nfe_step=langkah,
                    speed=spd,
                    seed=4200 + idx * 31 + ki,
                )
                w = np.asarray(wav, dtype=np.float32).squeeze()
                if sr_gen != SR_OUT:
                    g = np.gcd(int(sr_gen), SR_OUT)
                    w = sig.resample_poly(w, SR_OUT // g, int(sr_gen) // g).astype(np.float32)
                w = _pangkas_hening(w, sr=SR_OUT)
                tmp_c = cache_dir / f"{sidik}.tmp.wav"
                sf.write(str(tmp_c), w, SR_OUT, subtype="PCM_16")
                tmp_c.replace(f_cache)
            pot_baris.append(np.asarray(w, dtype=np.float32).squeeze())
            if ki + 1 < len(kalimat_list):
                pot_baris.append(np.zeros(int(0.14 * SR_OUT), dtype=np.float32))

        w_baris = np.concatenate(pot_baris) if pot_baris else np.zeros(int(0.2 * SR_OUT), dtype=np.float32)
        if not murni_studio and spek_tgt:
            w_baris = samakan_warna_suara(w_baris, spek_tgt, sr=SR_OUT, kuat=0.50)

        aktif = w_baris[np.abs(w_baris) > 0.01]
        rms = float(np.sqrt(np.mean(aktif ** 2)) + 1e-9) if len(aktif) else 0.12
        w_baris = (np.tanh(w_baris * (0.12 / rms) * 1.1) / 1.1).astype(np.float32)

        dur_baris = len(w_baris) / SR_OUT
        batas.append((t_kini, t_kini + dur_baris))

        jeda = np.zeros(int(float(baris.get("jeda", 0.26)) * SR_OUT), dtype=np.float32)
        out_potongan.extend([w_baris, jeda])
        t_kini += dur_baris + len(jeda) / SR_OUT

    return np.concatenate(out_potongan), batas


def main() -> None:
    ap = argparse.ArgumentParser(description="Klon suara narator asli kv1media tanpa rekam ulang")
    ap.add_argument("--ekstrak-referensi", action="store_true", help="Ekstrak ulang sampel vokal bersih dari video")
    ap.add_argument("--teks", type=str, help="Teks Bahasa Indonesia untuk disintesis")
    ap.add_argument("--suara", type=str, default="klon", help="Profil suara: klon | klon_tegang | klon_emosi | klon_dalam")
    ap.add_argument("--tempo", type=float, default=1.0)
    ap.add_argument("--langkah", type=int, default=16, help="Langkah difusi NFE (16 cepat, 24-32 ultra halus)")
    ap.add_argument("--out", type=str, default="vo_klon.wav")
    a = ap.parse_args()

    if a.ekstrak_referensi:
        p = ekstrak_referensi(paksa=True)
        print("Bank referensi suara berhasil diekstrak ke:", BANK_DIR)
        print(json.dumps({k: v["durasi"] for k, v in p["sampel"].items()}, indent=2))
        if not a.teks:
            return

    if a.teks:
        wav, batas = tts_klon([{"id": "uji", "teks": a.teks, "jeda": 0.1}], suara=a.suara, tempo=a.tempo, langkah=a.langkah)
        sf.write(a.out, wav, SR_OUT, subtype="PCM_16")
        print(f"VO klon tersimpan -> {a.out} ({batas[0][1]:.2f} dtk)")


if __name__ == "__main__":
    main()
