# bash evo.sh nama id,id,id,id pose,.. -> 4 tokoh x bentuk 0,2,3
cd /tmp/claude-0/s/171780634141/scratchpad; TUNGGU=150000 timeout 175 node shotk.mjs "evo.html?id=$2&k=3&s=2.3&w=170&h=262&hd=72,68,72&bl=0,2,3&p2=$3&ny=.42" uj/ev2/$1.png 1173 2410 2>&1 | grep -v Shadow | head -4
