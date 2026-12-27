# au.sh folder bentuk nyala id... : aura 4 tokoh per gambar
O=$1; B=$2; N=$3; shift 3; mkdir -p $O; printf '%s\n' "$@" | O=$O B=$B N=$N xargs -P3 -n1 bash -c 'KK=kk TUNGGU=100000 timeout 110 node shotq.mjs "evo.html?id=$0&k=4&s=2.6&w=240&h=290&hd=60&bl=$B&p=diam&ny=$N&bg=343c50" $O/$0.png 2496 754 2>&1 | grep -v "404\|Canvas2D" | cut -c1-900 | head -6'
python3 - $O "$@" <<'P'
import sys
from PIL import Image
O,*L=sys.argv[1:]; o=Image.new('RGB',(2496,len(L)*754))
for i,x in enumerate(L): o.paste(Image.open(f'{O}/{x}.png').convert('RGB').crop((0,0,2496,754)),(0,i*754))
o.save(f'{O}/all.jpg',quality=90)
P
