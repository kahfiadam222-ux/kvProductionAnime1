cd /tmp/claude-0/s/171780634141/scratchpad; rm -rf uj/m1 uj/m2; mkdir -p uj/m1 uj/m2
PATH=$PWD/palsu:$PATH python3 kk/scripts/buat.py laga2s.json --out uj/m1 --cek --draft > uj/m1/c.log 2>&1 &
PATH=$PWD/palsu:$PATH python3 kk/scripts/buat.py kk/contoh/serial_eps2_kai.json --rekaman vo2.wav --out uj/m2 --cek --draft > uj/m2/c.log 2>&1 & wait
