from PIL import Image,ImageDraw,ImageFont
import glob
b=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if f.endswith('Sans-Bold.ttf')][0]
F=lambda n:ImageFont.truetype(b,n)
L=[('Tinggi & ramping',['Konrad','Felix','Annika','Rin · ramping']),('Kekar & sixpack',['Arno','Gunther','Akira','Max · berisi kokoh']),('Bodygoals',['Kenshin','Setsuna','Elena','Carmen']),('Berisi & agak pendek',['Levin · sedikit berisi','Jonas · agak pendek','Nora · agak pendek','Emma · agak pendek'])]
o=Image.new('RGB',(1080,2230),'#66728a'); d=ImageDraw.Draw(o); d.text((540,46),'Proporsi tubuh 16 tokoh',font=F(44),fill='white',anchor='mm')
for i,(j,N) in enumerate(L):
    y=90+i*534; o.paste(Image.open(f'uj/h/t_{i+1}.png').convert('RGB').crop((2,2,1046,472)),(18,y+44)); d.rounded_rectangle((15,y,1065,y+42),10,fill='#2b3347'); d.text((34,y+21),j,font=F(25),fill='#ffd98a',anchor='lm')
    for k,n in enumerate(N): d.text((15+262*k+131,y+504),n,font=F(20),fill='white',anchor='mm')
o.save('uj/lb5/proporsi.jpg',quality=93)
