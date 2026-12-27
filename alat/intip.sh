#!/bin/bash
# intip.sh <awalan> <ukuran> <lebar> <y> id... : satu proses per wilayah, paling banyak 3 sekaligus
S=/tmp/claude-0/s/171780634141/scratchpad; P=$1; U=$2; L=$3; Y=$4; shift 4
printf '%s\n' "$@" | xargs -P 3 -I{} timeout 200 node /home/user/kartun-kisah/scripts/dunia.mjs --intip $S/${P}_{}.jpg --wilayah {} --ukuran $U --lebar $L --y $Y 2>&1 | cut -c1-900
