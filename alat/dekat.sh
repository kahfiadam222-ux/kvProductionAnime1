# dekat.sh keluar id hadap [pose] [wujud] : kepala & badan dari dekat, baris = tokoh
S=/tmp/claude-0/s/171780634141/scratchpad; d=$S/dk_$1; rm -rf $d; mkdir -p $d; timeout 170 node /home/user/kartun-kisah/scripts/render.mjs --putar $d --id $2 --hadap $3 --pose ${4:-tenang} --wujud ${5:-0} --skala 3.4 --tokoh /home/user/kartun-kisah/contoh/serial_2_kai_dari_dlaga.json 2>&1 | grep -v PNG
python3 - $d $S/$1.jpg $2 $3 ${6:-0} <<'P'
import sys,glob
from PIL import Image
d,o,ids,hs,kp=sys.argv[1:6]; I=[]
for i in ids.split(','):
  for f in sorted(glob.glob(f'{d}/{i}_*.png'),key=lambda f:[f.split('_')[-3 if 0 else -4] if 0 else f.split('_')[-3],hs.split(',').index(f.split('_')[-1][:-4])]):
    m=Image.open(f).convert('RGBA'); b=m.split()[3].point(lambda v:255*(v>200)).getbbox(); g=Image.new('RGBA',m.size,(104,112,132,255)); g.alpha_composite(m); g=g.convert('RGB')
    cx=510 if 1 else 0; I.append(g.crop((cx-210,b[1]-10,cx+210,b[1]+(290 if kp=='1' else 680))))
k=min(6,len(I)); w=340; h=I[0].height*w//I[0].width; C=Image.new('RGB',(k*w,-(-len(I)//k)*h))
for n,m in enumerate(I): C.paste(m.resize((w,h),3),(n%k*w,n//k*h))
C.save(o,quality=92)
P
