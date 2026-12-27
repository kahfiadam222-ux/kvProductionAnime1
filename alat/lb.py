# lb.py <folder> <keluar.jpg> [lebar kolom] [kolom]
import sys,glob; from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/*.png'),key=lambda p: float(p.rsplit('_',1)[1][:-4])); w=int(sys.argv[3]) if len(sys.argv)>3 else 480; k=int(sys.argv[4]) if len(sys.argv)>4 else len(f); h=w*16//9; r=(len(f)+k-1)//k; o=Image.new('RGB',(w*k,h*r))
for i,p in enumerate(f): o.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(w*(i%k),h*(i//k)))
o.save(sys.argv[2],quality=92)
