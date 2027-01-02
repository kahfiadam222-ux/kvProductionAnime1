"""Rakit Episode 8: bingkai render + teks + suara -> eps8.mp4. Pakai: python3 rakit8.py render.log"""
import json,re,subprocess,os,glob,sys,tempfile,numpy as np
D0=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D0+'/../../../..'); S=R+'/skill/kartun-kisah'
log=os.path.abspath(sys.argv[1]); os.chdir(D0)
B=json.load(open('eps8.json'))['bidikan']; D=sum(b['dur'] for b in B); TL=json.load(open('timeline_eps8.json'))
# ---- kait pembuka: (bidikan, detik awal di bidikan, lama) ----
KAIT=[('habisi',.1,1.0),('laga1',.6,1.6),('laga2',.3,1.7),('tebas_tali',1.5,1.7),('akui4',.03,2.3),('halaman',3.9,1.5)]
H=sum(round(k[2]*30) for k in KAIT)/30
def w(t): return '%d:%02d:%05.2f'%(t//3600,(t%3600)//60,t%60)
A=['[Script Info]','ScriptType: v4.00+','PlayResX: 720','PlayResY: 1280','','[V4+ Styles]',
 'Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV',
 'Style: s,Montserrat,42,&H00FFFFFF,&H00101010,&H80000000,1,4,0,2,50,50,190',
 'Style: j,Montserrat,46,&H0040D8FF,&H00101010,&H80000000,1,5,0,8,30,30,170',
 'Style: k,Montserrat,62,&H00FFFFFF,&H00101010,&H80000000,1,6,2,8,30,30,190',
 'Style: w,Montserrat,26,&H70FFFFFF,&H90000000,&H00000000,1,1,0,2,0,0,370','','[Events]','Format: Layer, Start, End, Style, Text']
for r in TL:
    k=r['teks'].split(); G=[' '.join(k[i:i+4]) for i in range(0,len(k),4)]; tot=sum(len(g) for g in G); p=r['mulai']+H
    for g in G:
        q=p+(r['selesai']-r['mulai'])*len(g)/tot; A.append(f'Dialogue: 0,{w(p)},{w(q)},s,{g}'); p=q
A.append('Dialogue: 0,%s,%s,j,{\\fad(150,200)}%s'%(w(H+.1),w(H+3.6),'EPISODE 8\\NSATU GEROBAK'))
def judul(a,z,teks): A.append('Dialogue: 0,%s,%s,k,{\\fad(0,60)}%s'%(w(a),w(z),teks))
judul(0,3.0,'AYAHNYA MENGARANG\\N{\\c&H40D8FF&}SEJARAH KOTA INI?')
judul(6.0,8.3,'AYAHNYA MENGARANG\\N{\\c&H40D8FF&}SEJARAH KOTA INI?')
A.append(f'Dialogue: 0,{w(.15)},{w(1.0)},s,Habisi mereka!')
A.append(f'Dialogue: 0,{w(6.1)},{w(8.2)},s,Separuhnya, aku karang.')
judul(8.3,H,'DAN ADA YANG\\N{\\c&H40D8FF&}SUDAH TAHU.')
A.append(f'Dialogue: 0,{w(0)},{w(H+D)},w,@kv1media')
# suara kait: kalimat Ayah, lalu hantaman
SR=48000
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
h=np.zeros(int(round(H*SR)),np.float32)
def taruh(x,t,g):
    i=int(t*SR); n=min(len(x),len(h)-i)
    if n>0: h[i:i+n]+=x[:n]*g
def bunyi(n,t,g):   # t = saat hantamannya terdengar
    x=baca(S+'/aset/sfx_ai/'+n+'.wav'); x=x*(.9/np.abs(x).max()); e=np.convolve(np.abs(x),np.ones(480)/480,'same'); p=np.argmax(e>.45*e.max())/SR
    i=t-p
    if i<0: x=x[int(-i*SR):]; i=0
    taruh(x,i,g)
def kalimat(awal,t,rms):
    r=next(r for r in TL if r['teks'].startswith(awal))
    v=baca('../suara/vo_eps8.mp3')[int(r['mulai']*SR):int(r['selesai']*SR)].copy(); v*=rms/np.sqrt(np.mean(v[np.abs(v)>.01]**2)); taruh(v,t,1)
kalimat('Habisi',.15,.2); kalimat('Separuhnya',6.12,.17)
for n,t,g in (('dentam',.03,.6),('adu_bilah',1.5,.85),('hantam_lantai',2.05,.55),('adu_bilah',3.2,.85),('hantam_lantai',3.55,.55),('tebas_kilat',4.9,.85),('puing_1',5.3,.5),('dentam',5.75,.6),('dentam',6.0,.5),('dentam',8.3,.85)): bunyi(n,t,g)
for nama,a,z,g in (('g1_duel',0,6.0,.11),('h2_misteri',6.0,H,.05)):
    m=baca(R+'/video/serial/eps6/musik/'+nama+'.mp3')[:int((z-a)*SR)].copy(); m*=g/np.sqrt(np.mean(m[np.abs(m)>.01]**2)); n=int(.08*SR); m[:n]*=np.linspace(0,1,n); m[-n:]*=np.linspace(1,0,n); taruh(m,a,1)
h[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
h.astype(np.float32).tofile('kait.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','kait.f32','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','kait.wav'],check=True); os.remove('kait.f32')
open('teks.ass','w').write('\n'.join(A)+'\n')
F={a:(b,int(c)) for a,b,c in re.findall(r'(\S+) film:(dr_[0-9a-f]+)/(\d+)',open(log).read())}
T=subprocess.run(['node','-e',f"import('{S}/scripts/dunia.mjs').then(m=>console.log(m.TEMBOLOK))"],capture_output=True,text=True,check=True).stdout.strip()
with tempfile.TemporaryDirectory() as tmp:
    n=0
    for nama,t0,lama in KAIT:
        b=next(b for b in B if b['nama'].split('_',1)[1]==nama); nm,jml=F[b['nama']]
        for i in range(round(lama*30)):
            f=f'{T}/film/{nm}/{min(round(t0*30)+i,jml-1)}.webp'; assert os.path.exists(f),f
            os.symlink(f,f'{tmp}/{n:05d}.webp'); n+=1
    for b in B:
        nm,jml=F[b['nama']]
        for i in range(b['nbingkai']):
            f=f'{T}/film/{nm}/{min(i,jml-1)}.webp'; assert os.path.exists(f),f
            os.symlink(f,f'{tmp}/{n:05d}.webp'); n+=1
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{tmp}/%05d.webp','-i','kait.wav','-i','akhir.wav','-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1[a]','-map','0:v','-map','[a]','-vf',f"eq=saturation=1.08:contrast=1.03,ass=teks.ass:fontsdir={S}/engine/fonts",'-c:v','libx264','-crf','24','-preset','medium','-maxrate','3200k','-bufsize','6400k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','../eps8_isi.mp4'],check=True)
print('bingkai',n,'harus',round((H+D)*30))
