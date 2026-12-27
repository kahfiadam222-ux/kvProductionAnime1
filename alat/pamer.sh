cd /tmp/claude-0/s/171780634141/scratchpad
(for r in 0-96 96-192 192-288 288-384; do node pamer.mjs uj/pm $r; done) & (for r in 384-480 480-576 576-672 672-768; do node pamer.mjs uj/pm $r; done) & wait; ls uj/pm/*.jpg | wc -l; echo PAMER_SELESAI
