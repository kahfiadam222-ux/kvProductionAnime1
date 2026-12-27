import subprocess,sys
from PIL import Image,ImageDraw
# klip.py video keluar kolom lebar langkah a-b ...
F,o,C,W,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); H=W*16//9; M=[]
for r in sys.argv[6:]:
    a,b=map(float,r.split('-')); p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',F,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; s=W*H*3
    for i in range(0,len(p)//s,st): m=Image.frombytes('RGB',(W,H),p[i*s:i*s+s]); ImageDraw.Draw(m).text((4,4),f'{a+i/24:.2f}',fill='white',stroke_width=2,stroke_fill='black'); M.append(m)
S=Image.new('RGB',(W*C,H*-(-len(M)//C)))
for i,m in enumerate(M): S.paste(m,(i%C*W,i//C*H))
S.save(o,quality=88); print(S.size,len(M))
