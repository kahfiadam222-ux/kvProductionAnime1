exec(open('lembar_baju7.py').read().split("N={")[0]); bg='#66728a'
W={1:[('Kenshin Kurogane','Samurai petir','Pengembara badai · tiga pedang'),('Akira Hayami','Haori api','Petarung bara · pedang tungku')],2:[('Naira Prahara','Penari kipas','Pelaut serigala · cakram angin'),('Max Halvard','Viking pandai besi','Samurai basal · gada meteor')],3:[('Setsuna Shirayuki','Penari pedang','Pemburu kutub · glaive gletser'),('Elena Solene','Burung fajar','Ratu fajar · busur fajar')],4:[('Nora Noir','Penyihir putih','Ratu malam · sabit gerhana'),('Arno Waldheim','Manusia akar','Raja akar · tombak tanduk')],5:[('Carmen Draven','Iblis kapak','Penari magma · trisula iblis'),('Emma Laurent','Pendekar cermin','Perwira kaca · pedang faset')],6:[('Felix Moreau','Jas ular','Tabib langit · rantai bisa'),('Gunther Eisenhart','Jubah laga','Kaisar laga · bor uap')],7:[('Annika Lindner','Cheongsam','Petarung pita · cambuk bilah'),('Klara Falkner','Kimono benang','Penyihir benang · jarum takdir')],8:[('Rin Mizuno','Pendekar bertopeng','Gaya modern · pedang prisma'),('Levin Wassler','Petani air','Dewa arus · tombak arus')]}
f3=ImageFont.truetype(fp,24)
for hal in range(4):
    o=Image.new('RGB',(1080,1080*2+470),bg); d=ImageDraw.Draw(o); d.text((540,50),f'Evolusi 16 tokoh ({hal+1}/4)',font=f0,fill='white',anchor='mm')
    for i,x in enumerate(('Awal','Evolusi 2','Evolusi 3')): d.text((180+360*i,108),x,font=f3,fill='#ffd98a',anchor='mm')
    y=132
    for k in (hal*2+1,hal*2+2):
        im=Image.open(f'uj/ev6/{k}.png').convert('RGB')
        for r in (0,1):
            c=im.crop((0,r*603+8,1173,r*603+600)).resize((1080,545)); o.paste(c,(0,y)); y+=545
            d.rounded_rectangle((16,y,1064,y+62),14,fill='#2b3346'); a,b,e=W[k][r]; d.text((36,y+31),a,font=f1,fill='white',anchor='lm'); d.text((1044,y+31),f'{b}  →  {e}',font=f2,fill='#ffd98a',anchor='rm'); y+=74
    o.crop((0,0,1080,y+6)).save(f'uj/lb9/evolusi_tokoh_{hal+1}.jpg',quality=92)
