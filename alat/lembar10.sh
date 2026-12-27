cd /tmp/claude-0/s/171780634141/scratchpad
C(){ TUNGGU=200000 timeout 210 node shotk.mjs "evo.html?id=$2&k=4&s=2.25&w=240&h=322&hd=70,64,60,56&bl=0,1,2,3&p2=diam&ny=.75&bg=343c50" uj/cw10/$1.png 2160 724 2>&1 | grep -v "Shadow\|404" | cut -c1-300 | head -4; echo ok $1; }
for i in "$@"; do C $i $i; done; echo JADI
