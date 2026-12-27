"""python3 lembar_tokoh.py font.ttf folder_gambar folder_keluar : lembar 16 tokoh (3 per halaman) + PDF. Gambar <id>.png 2160x724 berisi 4 wujud."""
import sys
from PIL import Image, ImageDraw, ImageFont
F,IN,OUT=sys.argv[1:4]; A='Wujud awal'
Q=[('salju','Setsuna Shirayuki','Es',['Es Tipis','Kristal Enam','Raga Es'],'#a9dcff'),('gema','Rin Mizuno','Meniru kekuatan',['Dua Suara','Banyak Wajah','Seribu Senjata'],'#8fe6ff'),('surya','Elena Solene','Cahaya',['Cahaya Siang','Zenit','Lingkar Matahari'],'#ffd676'),
('malam','Nora Noir','Kegelapan',['Bayang Panjang','Gerhana','Jubah Seribu Tangan'],'#c79bff'),('mira','Emma Laurent','Cermin',['Retak Halus','Seribu Faset','Kucing Seribu Kaca'],'#e6eefc'),('kawah','Carmen Draven','Magma',['Celah Panas','Iblis Obsidian','Ratu Gunung Api'],'#ff8f6a'),
('dalang','Klara Falkner','Benang pengendali',['Lima Benang','Panggung','Gunungan'],'#ff9aa8'),('bayu','Naira Prahara','Angin',['Angin Naik','Pusaran','Serigala Topan'],'#86e6cf'),('liuk','Annika Lindner','Lentur',['Pita','Lilitan','Sayap Pita'],'#ffb3cf'),
('guntur','Kenshin Kurogane','Petir',['Kilat Pertama','Badai Terikat','Harimau Halilintar'],'#c0b0ff'),('bara','Akira Hayami','Api',['Bara Terjaga','Lidah Api','Raga Api'],'#ffb070'),('upas','Felix Moreau','Racun dan penawar',['Bisa','Sisik Racun','Ular Semesta'],'#b8f060'),
('wira','Max Halvard','Tanah',['Batu Bangun','Zirah Basal','Tangan Gunung'],'#ffbe84'),('tirta','Levin Wassler','Air',['Arus Pasang','Palung','Naga Palung'],'#80d4ff'),('rimba','Arno Waldheim','Alam',['Ranting','Tajuk','Rimba Tua'],'#a8d878'),('baja','Gunther Eisenhart','Kekuatan',['Urat Baja','Tekanan','Empat Lengan'],'#ff9c8c')]
def font(s,w=700):
    q=ImageFont.truetype(F,s)
    try: q.set_variation_by_axes([w])
    except Exception: pass
    return q
W,HR,KP,KK=2160,724,110,64; H=HR+KP+KK; hal=[]
for n in range(0,len(Q),3):
    P=Q[n:n+3]; o=Image.new('RGB',(W,H*len(P)),'#1a1f2b'); d=ImageDraw.Draw(o)
    for i,(k,nm,un,b,w) in enumerate(P):
        y=i*H; im=Image.open(f'{IN}/{k}.png').convert('RGB'); assert im.size==(W,HR),im.size
        o.paste(im,(0,y+KP)); d.text((48,y+26),nm,font=font(56,800),fill='#fff'); d.text((W-48,y+66),un,font=font(38,600),fill=w,anchor='rm')
        for j,t in enumerate([A]+b): d.text((270+540*j,y+KP+HR+KK/2),t if j==0 else f'Evolusi {j}: {t}',font=font(30,600),fill='#fff' if j==0 else w,anchor='mm')
    hal.append(o)
for i,o in enumerate(hal): o.save(f'{OUT}/karakter_{i+1}.png')
hal[0].save(f'{OUT}/karakter_16_tokoh_kv1media.pdf',save_all=True,append_images=hal[1:],resolution=200,quality=92)
