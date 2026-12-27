import json,subprocess,re,os
from PIL import Image,ImageDraw,ImageFont
src=open('kk/engine/dampak.js').read()
peta=lambda nama:dict(re.findall(r"(\w+): '([^']+)'",src.split('const '+nama+' = {')[1].split('};')[0]))
U,N=peta('UNSUR'),peta('NAMA_DAMPAK')
ORANG=dict(guntur='Kenshin Kurogane',bara='Akira Hayami',salju='Setsuna Shirayuki',gema='Rin Mizuno',upas='Felix Moreau',wira='Max Halvard',surya='Elena Solene',malam='Nora Noir',mira='Emma Laurent',kawah='Carmen Draven',tirta='Levin Wassler',rimba='Arno Waldheim',dalang='Klara Falkner',baja='Gunther Eisenhart',bayu='Naira Prahara',liuk='Annika Lindner')
def teks(un,lv):
    if un=='cermin': return 'Cermin memantulkan serangan'
    if un=='lentur': return 'Lentur: tak bisa ditangkap'
    if un=='meniru': return 'Meniru kekuatan lawan'
    nm=dict(petir='Petir',api='Api',angin='Angin',air='Air',tanah='Tanah',es='Es',cahaya='Cahaya',gelap='Bayangan',alam='Tumbuhan',magma='Magma',racun='Racun',benang='Benang',kuat='Tenaga')[un]
    k=N[un]
    return {'tanah':'Tanah menjepit lawan','magma':'Magma meletus di bawah lawan','kuat':'Gelombang kejut menghantam','benang':'Benang mengendalikan lawan'}.get(un,f'{nm} {k} lawan')
K=json.load(open('laga6_label.json'))
os.makedirs('uj/lbl',exist_ok=True)
F=lambda s:ImageFont.truetype('uj/mont.ttf',s)
masukan=['-i','uj/laga6/dampak_kekuatan.mp4']; filt=[]; lalu='0:v'
W,H=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',masukan[1]]).decode().strip().split(','))
for i,(a,z,nama,lv,lawan) in enumerate(K):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); s=W/1080
    for t,uk,y,w in [(ORANG[nama],58,200,'#ffffff'),(teks(U[nama],lv),40,278,'#ffe9a8'),(f'Evolusi {lv}',34,336,'#ffffff')]:
        f=F(int(uk*s))
        for var in ('Bold','SemiBold'):
            try: f.set_variation_by_name(var); break
            except Exception: pass
        d.text((W/2,y*s),t,font=f,fill=w,anchor='mm',stroke_width=int(5*s),stroke_fill=(10,8,20,230))
    p=f'uj/lbl/{i:02d}.png'; im.save(p); masukan+=['-i',p]
    filt.append(f"[{lalu}][{i+1}:v]overlay=enable='between(t,{a},{z-.001})'[v{i}]"); lalu=f'v{i}'
subprocess.run(['ffmpeg','-v','error','-y',*masukan,'-filter_complex',';'.join(filt),'-map',f'[{lalu}]','-map','0:a','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','uj/laga6/berlabel.mp4'],check=True)
print('ok',W,H)
