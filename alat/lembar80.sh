# lembar80.sh huruf id keluar : sepuluh pose satu huruf
S=/tmp/claude-0/s/171780634141/scratchpad; d=$S/p80_$1; rm -rf $d; mkdir -p $d; L=$(for i in 01 02 03 04 05 06 07 08 09 10; do printf "$1-$i,"; done)
timeout 175 node /home/user/kartun-kisah/scripts/render.mjs --putar $d --id $2 --pose ${L%,} --hadap ikut --skala 2 --tokoh $S/kai.json 2>&1 | grep -v "PNG ->"
python3 - $d $S/$3 <<'P'
import sys,glob
from PIL import Image,ImageDraw
d,o=sys.argv[1:3]; I=[]
for f in sorted(glob.glob(d+'/*.png')):
    m=Image.open(f).convert('RGBA'); g=Image.new('RGBA',m.size,(196,200,208,255)); g.alpha_composite(m); g=g.crop((60,60,540,560)); ImageDraw.Draw(g).text((12,12),f.split('_')[-2],fill=(0,0,0),font_size=26); I.append(g.convert('RGB'))
C=Image.new('RGB',(5*400,2*417))
for n,m in enumerate(I): C.paste(m.resize((400,417),3),(n%5*400,n//5*417))
C.save(o,quality=90)
P
