cd /tmp/claude-0/s/171780634141/scratchpad; rm -f uj/L_lengan*.json uj/P_lengan*.json
for k in 0 1; do node lengan.mjs uj/L.json 4 $k/2 & done; for k in 0 1; do node lengan.mjs uj/P.json 9 $k/2 & done; wait; echo ukur beres
