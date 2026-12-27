# nama id pose sudut bentuk
TUNGGU=170000 timeout 180 node shotk.mjs "evo.html?id=$2&k=3&s=2.6&w=250&h=292&hd=$4&bl=$5&p2=$3&ny=.42" uj/mg/$1.png 1950 ${6:-1519} 2>&1 | grep -v "Shadow\|404" | cut -c1-600 | head -8; echo jadi $1
