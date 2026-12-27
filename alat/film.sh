while [ $(wc -l < pelat.log) -lt 17 ]; do sleep 3; done
printf "%s\n" buka,0,54 buka,54,108 buka,108,162 buka,162,216 lintas,0,48 dlaga,0,48 dlaga,48,96 | xargs -P 4 -I{} timeout 1500 node /home/user/kartun-kisah/scripts/dunia.mjs --film {} --ukuran 1080x1920
