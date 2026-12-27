import subprocess,numpy as np,sys
F,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); W,H=270,480
p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',F,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
x=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(np.float32); d=np.abs(np.diff(x,axis=0))[:,60:400].mean((1,2)); n=len(d)
# selang-seling: beda besar-kecil bergantian = gambar tokoh tertahan 2 frame
alt=[i for i in range(1,n-1) if d[i]<.55*min(d[i-1],d[i+1])]; print(F.split('/')[-1],'frame',n+1,'tertahan',len(alt),f'{100*len(alt)/n:.0f}%','hampir diam',int((d<.25).sum()))
r=''.join('X' if i in alt else '.' for i in range(n)); [print(f'{a+i/24:6.2f}',r[i:i+48]) for i in range(0,n,48)] if '-v' in sys.argv else 0
