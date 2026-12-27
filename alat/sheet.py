import sys,glob
from PIL import Image,ImageDraw,ImageFont
out,ids,w=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]); d=sys.argv[4]; per=int(sys.argv[5]) if len(sys.argv)>5 else 2
rows=-(-len(ids)//per); h=None; S=None
for n,i in enumerate(ids):
    for m in range(4):
        f=sorted(glob.glob(f'{d}/{i}/{i}_{m}_*'))[0]; im=Image.open(f).convert('RGBA'); hh=round(im.height*w/im.width); im=im.resize((w,hh))
        if S is None: h=hh; S=Image.new('RGB',(w*4*per,h*rows),(58,62,80))
        S.paste(im,((n%per)*4*w+m*w,(n//per)*h),im)
S.save(out,quality=90); print(S.size)
