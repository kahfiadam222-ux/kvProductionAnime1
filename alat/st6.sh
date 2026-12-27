# still.sh keluaran kolom lebar t... (dua proses paralel)
o=$1; k=$2; w=$3; shift 3; rm -rf v6/s$$; E=v6/o/latihan_gerak_dan_tangan_siap.json
a=$(echo $@ | tr ' ' '\n' | awk 'NR<=int((n+1)/2)' n=$# | paste -sd,); b=$(echo $@ | tr ' ' '\n' | awk 'NR>int((n+1)/2)' n=$# | paste -sd,)
for q in $a $b; do timeout 150 node /home/user/kartun-kisah/scripts/render.mjs $E --draft --still $q --out v6/s$$ 2>&1 | grep -i "error" | cut -c1-500 & done; wait
python3 lembar.py $o $k $w $(for t in $@; do f=v6/s$$/f_$(printf %.2f $t).png; [ -f $f ] && echo $f; done)
