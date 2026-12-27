import sys
from PIL import Image, ImageDraw, ImageFont
Q=[('salju','Setsuna Shirayuki','Es',['Wujud awal','Es Tipis','Kristal Enam','Raga Es'],'#a9dcff'),('gema','Rin Mizuno','Meniru kekuatan',['Wujud awal','Dua Suara','Banyak Wajah','Seribu Senjata'],'#8fe6ff'),('surya','Elena Solene','Cahaya',['Wujud awal','Cahaya Siang','Zenit','Lingkar Matahari'],'#ffd676'),
('malam','Nora Noir','Kegelapan',['Wujud awal','Bayang Panjang','Gerhana','Jubah Seribu Tangan'],'#c79bff'),('mira','Emma Laurent','Cermin',['Wujud awal','Retak Halus','Seribu Faset','Kucing Seribu Kaca'],'#e6eefc'),('kawah','Carmen Draven','Magma',['Wujud awal','Celah Panas','Iblis Obsidian','Ratu Gunung Api'],'#ff8f6a'),
('dalang','Klara Falkner','Benang pengendali',['Wujud awal','Lima Benang','Panggung','Gunungan'],'#d8c4ff'),('bayu','Naira Prahara','Angin',['Wujud awal','Angin Naik','Pusaran','Serigala Topan'],'#86e6cf'),('liuk','Annika Lindner','Lentur',['Wujud awal','Pita','Lilitan','Sayap Pita'],'#ffb3cf')]
f=lambda n,s:ImageFont.truetype(sys.argv[1],s) if len(sys.argv)<3 else ImageFont.truetype(sys.argv[n],s)
def font(s,w=700):
    q=ImageFont.truetype(sys.argv[1],s)
    try: q.set_variation_by_axes([w])
    except Exception: pass
    return q
W,HR,KP,KK=2160,724,110,64; H=HR+KP+KK
for n in range(3):
    o=Image.new('RGB',(W,H*3),'#1a1f2b'); d=ImageDraw.Draw(o)
    for i,(k,nm,un,b,w) in enumerate(Q[n*3:n*3+3]):
        y=i*H; im=Image.open(f'uj/cw/{k}.png').convert('RGB'); assert im.size==(W,HR),im.size
        o.paste(im,(0,y+KP)); d.text((48,y+26),nm,font=font(56,800),fill='#fff'); d.text((W-48,y+66),un,font=font(38,600),fill=w,anchor='rm')
        for j,t in enumerate(b): d.text((270+540*j,y+KP+HR+KK/2),t if j==0 else f'Evolusi {j}: {t}',font=font(30,600),fill='#fff' if j==0 else w,anchor='mm')
    o.save(f'/home/user/video-serial/karakter_cewek_{n+1}.png')
