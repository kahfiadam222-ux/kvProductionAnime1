import sys; from PIL import Image, ImageDraw, ImageFont, ImageFilter
L=[('suluh','Suluh','penguasa'),('arus','Arus','penguasa'),('halilintar','Halilintar','penguasa'),('basal','Basal','penguasa'),('beku','Beku','penguasa'),('zenit','Zenit','penguasa'),('gerhana','Gerhana','penguasa'),('kawah','Kawah','penguasa'),('kaca','Kaca','penguasa'),('tempa','Tempa','penguasa'),('panggung','Panggung','penguasa'),('layang','Layang',''),('tajuk','Tajuk',''),('upas','Upas',''),('pita','Pita',''),('gema','Gema',''),('dlaga','Dlaga','')]
import glob; F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and ('DejaVuSans-' in f or 'Liberation' in f or 'Poppins' in f)]; f1=ImageFont.truetype(F[0],30); f2=ImageFont.truetype(F[0],17)
for n,part in (('peta_1.jpg',L[:9]),('peta_2.jpg',L[9:])):
    w,h,g=480,720,10; r=-(-len(part)//3); o=Image.new('RGB',(3*w+4*g,r*h+(r+1)*g),(16,15,20)); d=ImageDraw.Draw(o)
    for i,(k,nm,p) in enumerate(part):
        x=g+i%3*(w+g); y=g+i//3*(h+g); im=Image.open(f'u_{k}.jpg').convert('RGB'); sh=Image.new('L',(w,h),0); ImageDraw.Draw(sh).rectangle([0,h-120,w,h],fill=170); sh=sh.filter(ImageFilter.GaussianBlur(40)); im.paste((0,0,0),(0,0),sh); o.paste(im,(x,y)); d.text((x+18,y+h-74),nm,font=f1,fill='white'); d.text((x+18,y+h-36),'ada istana penguasa' if p else 'tanpa penguasa, ada balai warga',font=f2,fill=(225,215,195))
    o.save(n,quality=88)
