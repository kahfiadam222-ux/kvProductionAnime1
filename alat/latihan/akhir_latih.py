# label kecil per gerakan + suara Kai pada potongan bicara
import json,subprocess as sp
d=json.load(open('la.json')); m={x['drone']['nama']:x['mulai'] for x in d['adegan']}; T=d['durasi']
L=[('1  JALAN','L1_jalan'),('2  BICARA','L2_bicara'),('3  LARI','L3_lari'),('4  PUKUL','L4_ancang'),('5  PEDANG','L5_tahan'),('6  LOMPAT','L6_akrobat')]
F='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; v=[]
for i,(t,n) in enumerate(L):
    a=m[n]; b=m[L[i+1][1]] if i<5 else T
    v.append(f"drawtext=fontfile={F}:text='{t}':x=70:y=210:fontsize=40:fontcolor=white@0.88:shadowcolor=black@0.6:shadowx=2:shadowy=2:enable='gte(t,{a})*lt(t,{b})'")
ms=int((m['L2_bicara']+.1)*1000)
sp.run(['ffmpeg','-v','error','-y','-i','hl/latihan_anime.mp4','-i','vo_l2.wav','-filter_complex',f"[0:v]{','.join(v)}[v];[1:a]adelay={ms}:all=1,apad[q];[0:a][q]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0[a]",'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','latihan_anime.mp4'],check=True)
