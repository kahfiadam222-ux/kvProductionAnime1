# dk.sh folder id...   tampak dekat dua arah
O=$1; shift; mkdir -p $O; printf '%s\n' "$@" | O=$O xargs -P2 -I@ bash -c 'KK=kk_set TUNGGU=60000 node shotq.mjs "evo.html?id=@&k=2&s=3.3&w=164&h=219&hd=80,150&bl=3,3&p2=diam&ny=.03" $O/@.png 1080 724 2>&1 | grep -v "Shadow\|404\|Canvas2D" | cut -c1-200'
python3 - $O "$@" <<'P'
import sys
from PIL import Image
O,*L=sys.argv[1:]; n=(len(L)+3)//4; o=Image.new('RGB',(2160,n*362))
for i,x in enumerate(L): o.paste(Image.open(f'{O}/{x}.png').convert('RGB').resize((540,362)),((i%4)*540,(i//4)*362))
o.save(f'{O}/all.png')
P
