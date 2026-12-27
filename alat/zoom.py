from PIL import Image
import glob,sys
L=sys.argv[1].split(','); S=Image.new('RGB',(4*220*2,223*((len(L)+1)//2)),(58,62,80))
for r,i in enumerate(L):
    for m in range(4):
        z=7; im=Image.open(glob.glob(f'bz/{i}/{i}_{m}_*')[0]); y=80 if i in('kawah','wira','baja') and m>1 else 100; c=im.crop((135*z,y*z,200*z,(y+66)*z)).resize((220,223)); S.paste(c,((r%2)*880+m*220,(r//2)*223),c)
S.save('bz.jpg')
