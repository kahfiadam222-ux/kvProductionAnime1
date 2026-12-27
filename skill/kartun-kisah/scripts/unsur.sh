#!/bin/bash
# Pabrik klip unsur: ./unsur.sh <folder keluar> [resep ...]   (tanpa resep = semua). Hasil: <resep>.g.mp4 (gas), <resep>.c.mp4 (cairan bila ada), <resep>.json
# Atur kualitas lewat DX (gas, m), DW (cairan, m), PX (lebar ubin), SUB (langkah per frame), JOB (berapa resep sekaligus), UTAS (utas per resep).
set -e; di="$(cd "$(dirname "$0")" && pwd)"; out="$(mkdir -p "$1" && cd "$1" && pwd)"; shift; tmp="${TMPDIR:-/tmp}/unsur_$$"; mkdir -p "$tmp"; trap 'rm -rf "$tmp"' EXIT
g++ -O3 -march=native -ffast-math -fopenmp -std=c++17 -o "$tmp/unsur" "$di/unsur/unsur.cpp"
[ $# -gt 0 ] || set -- api_air petir_angin tanah_es cahaya_gelap alam_magma cermin_racun kuat_lentur pusaran api air petir angin tanah es cahaya gelap alam magma cermin racun kuat lentur
export tmp out DX="${DX:-.0042}" DW="${DW:-.0115}" PX="${PX:-768}" SUB="${SUB:-8}" OMP_NUM_THREADS="${UTAS:-2}"
satu() { r="$1"; k="$tmp/$r"; mkdir -p "$k"; "$tmp/unsur" "$r" "$k" "$DX" "$DW" "$PX" 0 "$SUB"; for l in g c; do [ -f "$k/${l}_000.pgm" ] || continue; ffmpeg -v error -y -framerate 24 -i "$k/${l}_%03d.pgm" -c:v libx264 -preset slow -crf "${CRF:-19}" -pix_fmt yuv420p -color_range tv -g 24 -movflags +faststart "$k/$l.mp4"; done; for l in g c; do [ ! -f "$k/$l.mp4" ] || mv "$k/$l.mp4" "$out/$r.$l.mp4"; done; mv "$k/meta.json" "$out/$r.json"; rm -rf "$k"; }
export -f satu; printf '%s\n' "$@" | xargs -P "${JOB:-2}" -I{} bash -c 'satu {}'
