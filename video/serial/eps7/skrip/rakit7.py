import json,re,subprocess,os,glob
S='/tmp/claude-0/s/171780634141/scratchpad/'
B=json.load(open('eps7.json'))['bidikan']; D=sum(b['dur'] for b in B); TL=json.load(open('timeline_eps7.json'))
at={b['nama'].split('_',1)[1]:b['mulai'] for b in B}
def w(t): return '%d:%02d:%05.2f'%(t//3600,(t%3600)//60,t%60)
A=['[Script Info]','ScriptType: v4.00+','PlayResX: 720','PlayResY: 1280','','[V4+ Styles]',
 'Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV',
 'Style: s,Montserrat,42,&H00FFFFFF,&H00101010,&H80000000,1,4,0,2,50,50,190',
 'Style: j,Montserrat,46,&H0040D8FF,&H00101010,&H80000000,1,5,0,8,30,30,170',
 'Style: w,Montserrat,26,&H70FFFFFF,&H90000000,&H00000000,1,1,0,2,0,0,370','','[Events]','Format: Layer, Start, End, Style, Text']
for r in TL:
    k=r['teks'].split(); G=[' '.join(k[i:i+4]) for i in range(0,len(k),4)]; tot=sum(len(g) for g in G); p=r['mulai']
    for g in G:
        q=p+(r['selesai']-r['mulai'])*len(g)/tot; A.append(f'Dialogue: 0,{w(p)},{w(q)},s,{g}'); p=q
def judul(a,z,t): A.append('Dialogue: 0,%s,%s,j,{\\fad(150,200)}%s'%(w(a),w(z),t))
judul(.1,3.6,'EPISODE 7\\NMALAM TEMPA PADAM')
judul(at['kepung']+.1,at['pesan'],'PARA PENDEKAR TEMPA')
A.append(f'Dialogue: 0,{w(0)},{w(D)},w,@kv1media')
open('teks.ass','w').write('\n'.join(A)+'\n')
F={a:(b,int(c)) for a,b,c in re.findall(r'(\S+) film:(dr_[0-9a-f]+)/(\d+)',open('render.log').read())}
T=subprocess.run(['node','-e',f"import('{S}gabung/skill/kartun-kisah/scripts/dunia.mjs').then(m=>console.log(m.TEMBOLOK))"],capture_output=True,text=True,check=True).stdout.strip()
os.makedirs('bingkai',exist_ok=True); [os.remove(f) for f in glob.glob('bingkai/*')]; n=0
for b in B:
    nm,jml=F[b['nama']]; k=b['nbingkai']
    for i in range(k):
        f=f'{T}/film/{nm}/{min(i,jml-1)}.webp'; assert os.path.exists(f),f
        os.symlink(f,f'bingkai/{n:05d}.webp'); n+=1
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','bingkai/%05d.webp','-i','akhir.wav','-vf',f"eq=saturation=1.08:contrast=1.03,ass=teks.ass:fontsdir={S}gabung/skill/kartun-kisah/engine/fonts",'-c:v','libx264','-crf','24','-preset','medium','-maxrate','3200k','-bufsize','6400k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','eps7.mp4'],check=True)
print('bingkai',n,'harus',round(D*30))
