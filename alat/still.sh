# still.sh keluaran kolom lebar t... (dua proses paralel)
o=$1; k=$2; w=$3; shift 3; rm -rf v1/s; E=v1/o/video1_asal_usul_dunia_siap.json
a=$(echo $@ | tr ' ' '\n' | awk 'NR<=int((n+1)/2)' n=$# | paste -sd,); b=$(echo $@ | tr ' ' '\n' | awk 'NR>int((n+1)/2)' n=$# | paste -sd,)
for q in $a $b; do timeout 110 node /home/user/kartun-kisah/scripts/render.mjs $E --draft --still $q --out v1/s 2>&1 | grep -i "error" | cut -c1-500 & done; wait
python3 lembar.py $o $k $w $(for t in $@; do f=v1/s/f_$(printf %.2f $t).png; [ -f $f ] && echo $f; done)
