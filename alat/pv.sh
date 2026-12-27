# pv.sh "skrip nama frame,frame" ... : pratinjau klip
cd /tmp/claude-0/s/171780634141/scratchpad; printf '%s\n' "$@" | xargs -P3 -L1 bash -c 'timeout 170 node $0.mjs uj/pv/$1 $2 2>&1 | tail -2'
