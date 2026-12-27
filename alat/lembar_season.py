# Lembar season: satu gambar per tokoh, empat bentuk berjajar dengan nama. Plus satu lembar gabungan.
import glob,os,re
from PIL import Image,ImageDraw,ImageFont
A='/home/user/aset-dunia'; src=open('/home/user/kartun-kisah/engine/bentuk.js').read(); F=[f for f in glob.glob('/home/user/kartun-kisah/engine/fonts/*') if 'montserrat-latin' in f][0]
if 1:
    from fontTools.ttLib import TTFont; t=TTFont(F); t.flavor=None; t.save('/tmp/claude-0/s/171780634141/scratchpad/m.ttf'); F='/tmp/claude-0/s/171780634141/scratchpad/m.ttf'
def ft(n):
    f=ImageFont.truetype(F,n)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
os.makedirs(A+'/lembar_season',exist_ok=True); S=[]
for k,nm,w in re.findall(r"\n  (\w+): \{ nama: \[([^\]]*)\], W: \[([^\]]*)\]",src):
    N=re.findall(r"'([^']*)'",nm); W=re.findall(r"#\w+",w); W0=tuple(int(W[0][i:i+2],16) for i in (1,3,5))
    im=Image.new('RGB',(2400,820)); px=ImageDraw.Draw(im)
    for y in range(820): u=y/820; px.line([(0,y),(2400,y)],fill=tuple(int((24,26,36)[i]*(1-u*.6)+W0[i]*u*.6) for i in range(3)))
    for m in range(4):
        f=glob.glob(f'{A}/transformasi/{k}/{k}_{m}_*_siaga.png')[0]; p=Image.open(f).convert('RGBA'); p=p.resize((690,round(p.height*690/p.width)),Image.LANCZOS); im.paste(p,(m*600-70,75),p)
        px.text((m*600+300,724),N[m],font=ft(34),fill='#ffffff',anchor='mm'); px.text((m*600+300,768),['Normal','Transformasi pertama','Transformasi kedua','Transformasi ketiga'][m],font=ft(23),fill=W[3],anchor='mm')
    im.save(f'{A}/lembar_season/{k}.jpg',quality=92); S.append(im.resize((1200,410),Image.LANCZOS))
G=Image.new('RGB',(2400,410*8))
for i,s in enumerate(S): G.paste(s,((i%2)*1200,(i//2)*410))
G.save(A+'/lembar_season/semua_petarung.jpg',quality=90); print(len(S))
