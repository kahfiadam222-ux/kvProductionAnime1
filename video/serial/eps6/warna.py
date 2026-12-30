import sys,json,glob,re,os,numpy as np
from PIL import Image
O,K,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R=json.load(open('rona6.json')); F=sorted(glob.glob(O+'/*.png')); I=[]
for f in F:
    n=re.sub(r'_\d+\.png$','',os.path.basename(f)); a=np.asarray(Image.open(f).convert('RGB').resize((W,W*16//9)),np.float32)/255; c=a**2.2; g=R[n]
    c=c*g['gr'][0]; l=(c@[.2126,.7152,.0722])[...,None]; c=l+(c-l)*g['gr'][1]; k=np.clip((l-.15)/.75,0,1); k=np.maximum(k*k*(3-2*k)*.8,g['gr'][3]); c=c+(c*np.array(g['grT'])-c)*k+np.array(g['grB'])*.1*np.maximum(0,1-l)**6
    I.append(Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype('uint8')))
h=W*16//9; per=K*2
for p in range(0,len(I),per):
    q=I[p:p+per]; s=Image.new('RGB',(K*(W+4),((len(q)-1)//K+1)*(h+4)))
    for i,m in enumerate(q): s.paste(m,(i%K*(W+4),i//K*(h+4)))
    s.save(f'{O}_{p//per}.jpg',quality=88)
print(len(I),'gambar')
