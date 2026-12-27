# e3.sh mesin keluaran id... : bentuk 2 dan 3 berdampingan
K=$1; O=$2; shift 2; mkdir -p $O
printf '%s\n' "$@" | K=$K O=$O xargs -P3 -I@ bash -c 'KK=$K TUNGGU=35000 node shotq.mjs "evo.html?id=@&k=2&s=2.7&w=200&h=268&hd=70,70&bl=2,3&p2=diam&ny=.1" $O/@.png 1080 724 2>&1 | grep -v "Shadow\|404\|Canvas2D" | cut -c1-250 | head -4'
python3 - $O "$@" <<'P'
import sys
from PIL import Image
O,*L=sys.argv[1:]; n=(len(L)+3)//4; o=Image.new('RGB',(2160,n*362+0))
for i,x in enumerate(L): o.paste(Image.open(f'{O}/{x}.png').convert('RGB').resize((540,362)),((i%4)*540,(i//4)*362))
o.save(f'{O}/all.png')
P
