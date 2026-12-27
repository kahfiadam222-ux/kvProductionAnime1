from PIL import Image,ImageDraw,ImageFont
import glob
fp=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f and 'Condensed' not in f][0]
f1=ImageFont.truetype(fp,26); f2=ImageFont.truetype(fp.replace('-Bold','-Regular') if glob.glob(fp.replace('-Bold','-Regular')) else fp,21); f0=ImageFont.truetype(fp,46)
N={'a':[('Kenshin Kurogane','petir','Samurai'),('Felix Moreau','racun','Jas ular'),('Gunther Eisenhart','kuat','Muay thai jubah'),('Naira Prahara','angin','Penari kipas')],'b':[('Carmen Draven','magma','Iblis kapak'),('Annika Lindner','lentur','Cheongsam pendekar'),('Klara Falkner','manipulasi','Kimono benang'),('Rin Mizuno','meniru','Pendekar bertopeng')],'c':[('Akira Hayami','api','Haori api'),('Levin Wassler','air','Petani roh air'),('Max Halvard','tanah','Pandai besi Viking'),('Setsuna Shirayuki','es','Penari pedang')],'d':[('Elena Solene','cahaya','Burung fajar'),('Nora Noir','gelap','Penyihir gotik'),('Arno Waldheim','alam','Penjaga hutan'),('Emma Laurent','cermin','Pendekar cermin')]}
bg='#66728a'
for no,ks in ((1,'ab'),(2,'cd')):
    o=Image.new('RGB',(1080,1920+190+90),bg); d=ImageDraw.Draw(o); d.text((540,48),f'Baju 16 tokoh ({no}/2)',font=f0,fill='white',anchor='mm')
    for n,k in enumerate(ks):
        im=Image.open(f'uj/lb6c/{k}.png').convert('RGB'); 
        if k in 'bc': ImageDraw.Draw(im).rectangle((517,548,529 if k=='c' else 527,860),fill=im.getpixel((524,535)))
        for i,(a,u,g) in enumerate(N[k]):
            r,c=divmod(i,2); w=519; x=21+c*w; y=95+(n*2+r)*526
            if a=='Kenshin Kurogane': ImageDraw.Draw(im).rectangle((484,140,519,195),fill=im.getpixel((500,120)))
            o.paste(im.crop((c*w,r*528+20,(c+1)*w,r*528+520)).resize((476,459)),(x+21,y+4))
            d.rounded_rectangle((x+8,y+470,x+w-8,y+524),14,fill='#2b3346'); d.text((x+24,y+497),a,font=f1,fill='white',anchor='lm'); d.text((x+w-24,y+497),f'{g}',font=f2,fill='#ffd98a',anchor='rm')
    o.save(f'uj/lb9/lembar_baju_{no}.jpg',quality=92)
