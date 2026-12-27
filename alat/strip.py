import subprocess,sys
from PIL import Image
o,skip,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); C=13; rows=[]
for f in sys.argv[4:]:
    H=W*16//9; p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; n=len(p)//(W*H*3)
    rows.append([Image.frombytes('RGB',(W,H),p[i*W*H*3:(i+1)*W*H*3]) for i in range(skip,min(n,skip+26))])
S=Image.new('RGB',(W*C,H*2*len(rows)))
for r,L in enumerate(rows):
    for i,m in enumerate(L): S.paste(m,(i%C*W,(r*2+i//C)*H))
S.save(o,quality=90)
