#!/usr/bin/env bash
# Pasang kebutuhan. Aman dijalankan berulang.
set -e
command -v ffmpeg >/dev/null || { echo "ffmpeg belum ada: pasang dulu (apt-get install -y ffmpeg / brew install ffmpeg)"; exit 1; }
command -v node >/dev/null || { echo "Node.js belum ada (butuh 18+)"; exit 1; }
python3 -c "import supertonic, faster_whisper, numpy, yt_dlp, f5_tts, torch, soundfile, scipy, huggingface_hub" 2>/dev/null || python3 -m pip install -q supertonic faster-whisper numpy yt-dlp f5-tts torch torchaudio soundfile scipy huggingface_hub
NODE_PATH="$(npm root -g)" node -e "require('playwright')" 2>/dev/null || { npm i -g playwright && npx playwright install chromium; }
echo "siap"
