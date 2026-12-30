import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
A=[a['mulai'] for a in json.load(open('eps6.json'))['adegan']]+[169.64]
T=[(i,(A[i]+A[i+1])/2) for i in range(len(A)-1)]
def f(q): i,t=q; subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i','film2/eps6.mp4','-frames:v','1','-vf','scale=216:-1',f'lkb/{i:02d}.png'],check=True)
list(ThreadPoolExecutor(3).map(f,T))
from PIL import Image
for p in range(2):
    s=Image.new('RGB',(10*218,4*386)); 
    for j in range(40 if p==0 else len(T)-40): s.paste(Image.open(f'lkb/{p*40+j:02d}.png'),(j%10*218,j//10*386))
    s.save(f'lkb{p}.jpg',quality=90)
