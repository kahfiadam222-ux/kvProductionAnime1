# crop.py video keluar kolom x y w h lebar t...  potongan tajam dari frame penuh (koordinat 1080x1920)
import subprocess,sys
from PIL import Image,ImageDraw
F,o,C=sys.argv[1],sys.argv[2],int(sys.argv[3]); x,y,w,h,L=map(int,sys.argv[4:9]); T=sys.argv[9:]; H=L*h//w
P=[subprocess.Popen(['ffmpeg','-v','error','-ss',t,'-i',F,'-frames:v','1','-vf',f'crop={w}:{h}:{x}:{y},scale={L}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE) for t in T]
S=Image.new('RGB',(L*C,H*-(-len(T)//C)))
for i,p in enumerate(P):
    m=Image.frombytes('RGB',(L,H),p.communicate()[0]); ImageDraw.Draw(m).text((5,5),T[i],fill='white',stroke_width=2,stroke_fill='black'); S.paste(m,(i%C*L,i//C*H))
S.save(o,quality=90)
