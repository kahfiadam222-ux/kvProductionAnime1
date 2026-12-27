# sel3.sh keluaran.jpg kolom lebar t...   (memakai uj/e2/siap.json)
cd /tmp/claude-0/s/171780634141/scratchpad; o=$1; k=$2; w=$3; shift 3; rm -f uj/e2/f_*.png
for m in 0 1 2; do q=$(echo $@ | tr ' ' '\n' | awk -v m=$m 'NR%3==m' | paste -sd,); [ -n "$q" ] && timeout 105 node kk/scripts/render.mjs uj/e2/siap.json --draft --still $q --out uj/e2 2>&1 | grep -iv "^ok" | cut -c1-400 & done; wait
python3 lembar.py $o $k $w $(for t in $@; do f=uj/e2/f_$(printf %.2f $t).png; [ -f $f ] && echo $f; done)
