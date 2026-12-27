# tangan.sh keluar : tiap pose tangan dari dekat (tangan kanan, dua sudut)
S=/tmp/claude-0/s/171780634141/scratchpad; cat > $S/tangan.mjs <<'J'
import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
J
d=$S/tg; rm -rf $d; mkdir -p $d; timeout 170 node /home/user/kartun-kisah/scripts/render.mjs --putar $d --id kai --pose tangan --hadap 0,-35,-70 --skala 9 --tokoh $S/kai.json 2>&1 | grep -v "PNG ->"
python3 - $d $S/$1 <<'P'
import sys,glob
from PIL import Image,ImageDraw
d,o=sys.argv[1:3]; F=sorted(glob.glob(d+'/*.png'),key=lambda f:(int(f.split('@')[1].split('_')[0]),f)); I=[]
for f in F:
    m=Image.open(f).convert('RGBA'); g=Image.new('RGBA',m.size,(150,156,170,255)); g.alpha_composite(m); cx,cy=1350,2610; import re
    x,y=map(float,re.search(r'xy(-?[\d.]+),(-?[\d.]+)',f).groups()); px=1350+x*9; py=2610*0+2610*1-(y*9)-(2610-2610*.9*1.0)*0; py=290*9*.9-y*9
    g=g.crop((int(px-190),int(py-170),int(px+190),int(py+170))).convert('RGB'); ImageDraw.Draw(g).text((8,6),f.split('@')[0].split('_')[-1],fill=(20,20,30),font_size=30); I.append(g)
k=6; C=Image.new('RGB',(k*330,-(-len(I)//k)*295))
for n,m in enumerate(I): C.paste(m.resize((330,295),3),(n%k*330,n//k*295))
C.save(o,quality=90)
P
