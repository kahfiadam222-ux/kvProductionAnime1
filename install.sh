#!/usr/bin/env bash
set -euo pipefail

# Installer otomatis Claude Skill untuk kvProductionAnime1
# Memasang skill:
#   1. cinematic-3d-combat-director (koreografi 4 disiplin, kamera anti-drone multi-rasio, transisi, VFX/SFX, ekspresi, speed-ramp & FPS)
#   2. kv-voiceover-klon (klon suara narator asli @kv1media tanpa perlu rekam VO baru)
#   3. kartun-kisah (mesin produksi animasi 3D & sinema unsur Kai dari Dlaga)
#
# Pemakaian:
#   bash install.sh --global              # Pasang ke ~/.claude/skills/ agar aktif di semua proyek Claude Code
#   bash install.sh --project /path/proyek # Pasang ke /path/proyek/.claude/skills/
#   bash install.sh --check               # Verifikasi kelengkapan seluruh berkas skill di repo ini

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_COMBAT="${REPO_DIR}/.claude/skills/cinematic-3d-combat-director"
SRC_VOKLON="${REPO_DIR}/.claude/skills/kv-voiceover-klon"
SRC_KARTUN="${REPO_DIR}/skill/kartun-kisah"

MODE="${1:---global}"
TARGET_PROJECT="${2:-}"

verify_sources() {
  local missing=0
  for f in \
    "${SRC_COMBAT}/SKILL.md" \
    "${SRC_COMBAT}/references/01-combat-choreography-3d.md" \
    "${SRC_COMBAT}/references/02-camera-angles-9x16.md" \
    "${SRC_COMBAT}/references/03-transitions-flow.md" \
    "${SRC_COMBAT}/references/04-vfx-and-4layer-sfx.md" \
    "${SRC_COMBAT}/references/05-expressions-body-acting.md" \
    "${SRC_COMBAT}/references/06-speed-ramping-fps-math.md" \
    "${SRC_COMBAT}/templates/shot-list-storyboard.md" \
    "${SRC_COMBAT}/templates/camera-motion-presets.ts" \
    "${SRC_COMBAT}/templates/camera_motion_presets.py" \
    "${SRC_COMBAT}/examples/kai-dlaga-combat-episode.md" \
    "${SRC_VOKLON}/SKILL.md" \
    "${SRC_KARTUN}/SKILL.md" \
    "${SRC_KARTUN}/references/sinematografi-laga-anti-drone.md" \
    "${SRC_KARTUN}/scripts/periksa_sinema.mjs" \
    "${SRC_KARTUN}/scripts/klon_suara.py" \
    "${SRC_KARTUN}/aset/suara_narator/profil.json" \
    "${SRC_KARTUN}/aset/suara_narator/kv_tenang.wav" \
    "${SRC_KARTUN}/aset/suara_narator/kv_emosi.wav" \
    "${SRC_KARTUN}/aset/suara_narator/kv_tegang.wav" \
    "${SRC_KARTUN}/contoh/laga_anti_drone_kai.json" \
    "${SRC_KARTUN}/contoh/serial_eps4_klon_anti_drone.json"
  do
    if [[ ! -f "$f" ]]; then
      echo "[GAGAL] Berkas tidak ditemukan: $f" >&2
      missing=1
    fi
  done
  if [[ "$missing" -ne 0 ]]; then
    exit 1
  fi
}

install_to_dir() {
  local dest_skills="$1"
  mkdir -p "${dest_skills}"

  # Jika target berbeda dari .claude/skills milik repo sendiri, salin/tautkan ketiganya
  if [[ "$(cd "${dest_skills}" && pwd)" != "$(cd "${REPO_DIR}/.claude/skills" && pwd)" ]]; then
    rm -rf "${dest_skills}/cinematic-3d-combat-director" "${dest_skills}/kv-voiceover-klon" "${dest_skills}/kartun-kisah"
    cp -R "${SRC_COMBAT}" "${dest_skills}/cinematic-3d-combat-director"
    cp -R "${SRC_VOKLON}" "${dest_skills}/kv-voiceover-klon"
    ln -s "${SRC_KARTUN}" "${dest_skills}/kartun-kisah"
  fi

  echo "[SUKSES] Claude Skills berhasil dipasang ke: ${dest_skills}"
  echo "  - ${dest_skills}/cinematic-3d-combat-director"
  echo "  - ${dest_skills}/kv-voiceover-klon"
  echo "  - ${dest_skills}/kartun-kisah -> ${SRC_KARTUN}"
}

verify_sources

case "${MODE}" in
  --check)
    echo "[OK] Seluruh modul skill, template, contoh, dan skrip pemeriksa lengkap & siap dipakai."
    ;;
  --global)
    install_to_dir "${HOME}/.claude/skills"
    ;;
  --project)
    if [[ -z "${TARGET_PROJECT}" ]]; then
      echo "Pemakaian: bash install.sh --project /path/ke/proyek" >&2
      exit 1
    fi
    install_to_dir "${TARGET_PROJECT}/.claude/skills"
    ;;
  *)
    echo "Pemakaian: bash install.sh [--global | --project <folder> | --check]" >&2
    exit 1
    ;;
esac
