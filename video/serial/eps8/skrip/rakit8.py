"""Rakit Episode 8: bingkai render + teks + suara -> eps8.mp4. Pakai: python3 rakit8.py render.log [reels|yt|lebar]  (lebar = YouTube 16:9 tanpa kartu penutup, log dari render 1280x720)"""
import json,re,subprocess,os,glob,sys,tempfile,numpy as np
D0=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D0+'/../../../..'); S=R+'/skill/kartun-kisah'
log=os.path.abspath(sys.argv[1]); versi=sys.argv[2] if len(sys.argv)>2 else 'reels'; os.chdir(D0)
BAWAH={'reels':270,'yt':250,'lebar':36}[versi]
LEBAR=versi=='lebar'; PX,PY,VX,VY=(1280,720,1920,1080) if LEBAR else (720,1280,1080,1920)   # jarak teks dari bawah supaya tidak tertutup tombol aplikasi
B=json.load(open('eps8.json'))['bidikan']; D=sum(b['dur'] for b in B); TL=json.load(open('timeline_eps8.json'))
# ---- kait pembuka: (bidikan, detik awal di bidikan, lama) ----
KAIT=[('laga1',.28,1.1),('laga2',.9,.9),('tebas_tali',1.95,1.2),('akui4',.03,2.3),('mengarang',0,3.4),('halaman',4.2,1.3)]
H=sum(round(k[2]*30) for k in KAIT)/30
def w(t): return '%d:%02d:%05.2f'%(t//3600,(t%3600)//60,t%60)
A=['[Script Info]','ScriptType: v4.00+',f'PlayResX: {PX}',f'PlayResY: {PY}','','[V4+ Styles]',
 'Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV',
 f'Style: s,Montserrat,42,&H00FFFFFF,&H00101010,&H80000000,1,4,0,2,60,90,{BAWAH}',
 f'Style: j,Montserrat,46,&H0040D8FF,&H00101010,&H80000000,1,5,0,8,30,30,{40 if LEBAR else 170}',
 f'Style: k,Montserrat,{52 if LEBAR else 62},&H00FFFFFF,&H00101010,&H80000000,1,6,2,8,30,30,{36 if LEBAR else 190}',
 'Style: w,Montserrat,26,&H70FFFFFF,&H90000000,&H00000000,1,1,0,2,0,0,370','','[Events]','Format: Layer, Start, End, Style, Text']
if LEBAR: A.append(f'Dialogue: 0,{w(0)},{w(H+D)},w,{{\\an9\\pos(1256,22)}}@kv1media')   # tanpa penutup.py, jadi tanda akun dipasang di sini
for r in TL:
    k=r['teks'].split(); G=[' '.join(k[i:i+4]) for i in range(0,len(k),4)]; tot=sum(len(g) for g in G); p=r['mulai']+H
    for g in G:
        q=p+(r['selesai']-r['mulai'])*len(g)/tot; A.append(f'Dialogue: 0,{w(p)},{w(q)},s,{g}'); p=q
A.append('Dialogue: 0,%s,%s,j,{\\fad(150,200)}%s'%(w(H+.1),w(H+3.6),'EPISODE 8\\NSATU GEROBAK'))
def judul(a,z,teks): A.append('Dialogue: 0,%s,%s,k,{\\fad(0,60)}%s'%(w(a),w(z),teks))
# 0-3,2 laga | 3,2-5,5 Ayah | 5,5-8,9 sosok di perahu | 8,9-H halaman
judul(0,3.2,'AYAHNYA MENGARANG\\N{\\c&H40D8FF&}SEJARAH KOTA INI?')
judul(3.2,5.5,'DIA SENDIRI\\N{\\c&H40D8FF&}YANG MENGAKU')
A.append(f'Dialogue: 0,{w(3.3)},{w(5.4)},s,Separuhnya, Ayah karang.')
judul(5.5,8.9,'TAPI SIAPA\\N{\\c&H40D8FF&}SOSOK INI?')
A+=[f'Dialogue: 0,{w(5.65)},{w(7.3)},s,Bukan punya ayah lu juga,',f'Dialogue: 0,{w(7.3)},{w(8.85)},s,dia cuma ngarang.']
judul(8.9,H,'DIA SUDAH SAMPAI\\N{\\c&H40D8FF&}DI DEPAN PINTU.')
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
kalimat('Separuhnya',3.32,.18); kalimat('Bukan punya',5.65,.18)
for n,t,g in (('dentam',0,.6),('pedang_pipa',.08,1.0),('boom_3',.1,.35),('wus_cambuk',.48,.6),('bilah_katana',.75,.7),('pukul_tajam_2',.8,.85),('petir_bilah',.82,.55),('terpental',.9,.45),
  ('pukul_tajam_1',1.18,.9),('petir_bilah',1.2,.6),('wus_cambuk',1.52,.55),('dahsyat_tebas',1.87,.95),('dahsyat_k_tebas',1.92,.75),('gelombang_kejut',1.93,.8),('dahsyat_petir_sambar',1.95,.5),('boom_4',1.98,.55),
  ('bilah_katana',2.1,.85),('tali_putus',2.15,.95),('petir_bilah',2.18,.5),('buku_tumpah',2.7,.85),('dentum_dalam',3.2,.55),('dentum_dalam',5.5,.5),('dentum_dalam',8.9,.6),('pisau_tancap',9.89,.95),('dentum_dalam',9.89,.8)): bunyi(n,t,g)
for nama,a,z,g in (('g1_duel',0,3.2,.12),('h2_misteri',3.2,H,.055)):
    m=baca(R+'/video/serial/eps6/musik/'+nama+'.mp3')[:int((z-a)*SR)].copy(); m*=g/np.sqrt(np.mean(m[np.abs(m)>.01]**2)); n=int(.08*SR); m[:n]*=np.linspace(0,1,n) if a else 1; m[-n:]*=np.linspace(1,0,n); taruh(m,a,1)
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
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{tmp}/%05d.webp','-i','kait.wav','-i','akhir.wav','-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1'+(f',afade=t=out:st={H+D-.6:.2f}:d=0.6' if LEBAR else '')+'[a]','-map','0:v','-map','[a]','-vf',f"eq=saturation=1.08:contrast=1.03,scale={VX}:{VY}:flags=lanczos,ass=teks.ass:fontsdir={S}/engine/fonts",'-c:v','libx264','-crf','22' if LEBAR else '18','-preset','medium' if LEBAR else 'veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',*(['-maxrate','4500k','-bufsize','9000k'] if LEBAR else []),'-shortest','-movflags','+faststart',f'../eps8_{versi}{"_kv1media" if LEBAR else "_isi"}.mp4'],check=True)
if LEBAR: print('bingkai',n,'harus',round((H+D)*30)); sys.exit()
# penutup.py memakai tata letak 1080x1920, lalu dikompres ulang
ajakan='Follow untuk cerita' if versi=='reels' else 'Subscribe untuk cerita'
subprocess.run(['python3',S+'/scripts/penutup.py',f'../eps8_{versi}_isi.mp4',f'../eps8_{versi}_kartu.mp4','--font',S+'/engine/fonts/montserrat-latin-800-normal.woff2',
    '--part','9','--fps','30','--ajakan',ajakan,'--pesan-mulai',f'{H+D-1.8:.2f}','--pesan','Sejarah yang kamu percaya,|siapa yang menulisnya?'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'../eps8_{versi}_kartu.mp4','-c:v','libx264','-crf','22','-preset','medium','-maxrate','4500k','-bufsize','9000k','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',f'../eps8_{versi}_kv1media.mp4'],check=True)
os.remove(f'../eps8_{versi}_isi.mp4'); os.remove(f'../eps8_{versi}_kartu.mp4')
print('bingkai',n,'harus',round((H+D)*30))
