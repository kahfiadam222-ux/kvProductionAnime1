#!/bin/bash
# siap.sh : jalankan buat.py sampai _siap.json + audio saja (render dilewati lewat PATH node palsu), cepat karena suara di-cache
cd /tmp/claude-0/s/171780634141/scratchpad; mkdir -p palsu; printf '#!/bin/bash\nexit 0\n' > palsu/node; chmod +x palsu/node; PATH=$PWD/palsu:$PATH python3 /home/user/kartun-kisah/scripts/buat.py /home/user/kartun-kisah/contoh/enam_belas_pendekar.json --out d3 2>&1 | tail -4
