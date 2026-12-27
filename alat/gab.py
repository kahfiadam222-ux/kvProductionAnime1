import sys
from PIL import Image
F=[Image.open(f'uj/mg/{n}.png').convert('RGB') for n in sys.argv[2:]]; w=max(f.width for f in F); o=Image.new('RGB',(w,sum(f.height for f in F))); y=0
for f in F: o.paste(f,(0,y)); y+=f.height
z=min(1,1500/w); o.resize((int(w*z),int(o.height*z))).save('uj/h/'+sys.argv[1]+'.jpg',quality=90)
