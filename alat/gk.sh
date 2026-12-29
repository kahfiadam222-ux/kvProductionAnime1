# gk.sh folder kueri id... : 3 id bersamaan
O=$1; X=$2; w=$3; h=$4; shift 4; mkdir -p $O; printf '%s\n' "$@" | O=$O X="$X" w=$w h=$h xargs -P3 -n1 bash -c 'KK=kk TUNGGU=100000 timeout 110 node shotq.mjs "gesek_uji.html?id=$0&$X" $O/$0.png $w $h 2>&1 | grep -v "404\|Canvas2D" | cut -c1-600 | head -6'
