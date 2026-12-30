# cek6.sh folder [nama,...] : cuplik semua, lalu beri warna adegan seperti di film
cd $S/eps6; O=$S/eps6/$1; rm -rf $O; mkdir -p $O; N=$(python3 - "$2" <<'P'
import json,sys
B=[b['nama'] for b in json.load(open('lihat6.json'))['bidikan']]; q=[x for x in sys.argv[1].split(',') if x]
print(','.join(b for b in B if not q or any(b.startswith(x.zfill(2)+'_') if x.isdigit() else b.endswith('_'+x) for x in q)))
P
); (cd $S/gabung/skill/kartun-kisah; node scripts/drone.mjs $S/eps6/lihat6.json --lihat $O --ukuran ${UK:-324x576} --pekerja 4 --pilih $N 2>&1 | grep -vE "png |BENTENG"); python3 warna.py $O ${KOL:-10} ${LB:-230}
