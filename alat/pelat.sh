# pelat.sh: render pelat latar 2400x1920 tiap negeri; kamera 1,15 m, 4,1 m dari tokoh, lensa 50 derajat
cd /tmp/claude-0/s/171780634141/scratchpad; mkdir -p uj/pelat; V0=0_1.15_4.1_0_1.17_0; V1=10_1.15_9.1_10_1.17_5
L=(halilintar:malam suluh:senja beku:siang gema:pagi upas:senja basal:siang zenit:senja gerhana:malam kaca:pagi kawah:malam arus:siang tajuk:senja panggung:senja tempa:senja layang:siang pita:senja dlaga:pagi)
for k in 0 1 2; do ( i=0; for s in "${L[@]}"; do if [ $((i%3)) = $k ]; then w=${s%%:*}; j=${s##*:}; case $w in pita|tempa|zenit) V=$V1;; *) V=$V0;; esac; f=uj/pelat/${w}_${j}_$V.png; [ -f $f ] || timeout 400 node kk/scripts/jelajah.mjs uj/pelat $s:$V --ukuran 2400x1920 --lensa 50 2>&1 | grep GALAT; fi; i=$((i+1)); done ) & done; wait; ls uj/pelat | wc -l
