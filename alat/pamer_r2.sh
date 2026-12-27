cd /tmp/claude-0/s/171780634141/scratchpad
(for r in 0-128 128-256 256-384; do node pamer_rb.mjs uj/pmr2 $r; done) & (for r in 384-512 512-640 640-768; do node pamer_rb.mjs uj/pmr2 $r; done) & wait
ls uj/pmr2/*.jpg | wc -l; echo PAMER_SELESAI
