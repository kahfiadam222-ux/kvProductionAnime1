from PIL import Image,ImageDraw,ImageFont
import glob
S='/tmp/claude-0/s/171780634141/scratchpad/'; ft='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
F=lambda s:ImageFont.truetype(ft,s); BG=(236,233,226)
N=[('R','LARI'),('J','LOMPAT'),('C','TARUNG'),('W','PEDANG'),('V','PANJAT DAN LOMPATI'),('H','MENGENDAP'),('M','TENAGA'),('F','JATUH')]
w,h=230,250; C=Image.new('RGB',(10*w+40,90+8*(h+44)),BG); D=ImageDraw.Draw(C); D.text((24,22),'80 POSE LATIHAN KAI',font=F(40),fill=(40,28,24)); y=90
for k,n in N:
    D.text((24,y+6),n,font=F(24),fill=(150,60,30)); y+=38
    for i,f in enumerate(sorted(glob.glob(S+f'p80_{k}/*.png'))):
        m=Image.open(f).convert('RGBA'); g=Image.new('RGBA',m.size,BG+(255,)); g.alpha_composite(m); g=g.crop((70,60,530,560)).convert('RGB').resize((w,h),3); C.paste(g,(20+i*w,y)); D.text((20+i*w+8,y+4),f'{k}-{i+1:02d}',font=F(15),fill=(90,80,76))
    y+=h+6
C.save('/home/user/video-serial/lembar_80_pose.jpg',quality=90)
G=sorted(glob.glob(S+'tg/*_0.png'),key=lambda f:int(f.split('@')[1].split('_')[0])); T=Image.new('RGB',(6*340+20,80+3*300),BG); D=ImageDraw.Draw(T); D.text((20,18),'18 BENTUK TANGAN',font=F(36),fill=(40,28,24))
for n,f in enumerate(G):
    m=Image.open(f).convert('RGBA'); g=Image.new('RGBA',m.size,BG+(255,)); g.alpha_composite(m); px,py=1350+34*9,int(290*9*.9-106*9); g=g.crop((px-105,py-105,px+125,py+85)).convert('RGB'); x,yy=10+n%6*340,80+n//6*300; T.paste(g.resize((332,274),3),(x,yy)); D.text((x+10,yy+268),f.split('@')[0].split('_')[-1],font=F(20),fill=(90,80,76))
T.save('/home/user/video-serial/lembar_tangan.jpg',quality=92)
