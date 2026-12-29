import sys
from PIL import Image
o,*L=sys.argv[1:]; I=[Image.open(f).convert('RGB') for f in L]; W=max(i.width for i in I); H=sum(i.height for i in I); q=Image.new('RGB',(W,H)); y=0
for i in I: q.paste(i,(0,y)); y+=i.height
q.save(o,quality=88)
