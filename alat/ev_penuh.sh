cd /tmp/claude-0/s/171780634141/scratchpad
r(){ for k in 1 2 3; do node "$@" && return; done; }
r evolusi.mjs uj/ev 0-288 & r evolusi.mjs uj/ev 288-576 & wait; echo EV_SELESAI $(ls uj/ev | wc -l)
(r pamer_f.mjs uj/pm3 40-104; r pamer_f.mjs uj/pm3 232-264) & (r pamer_f.mjs uj/pm3 376-440; r pamer_f.mjs uj/pm3 264-296) & wait; echo PM_SELESAI $(ls uj/pm3 | wc -l)
