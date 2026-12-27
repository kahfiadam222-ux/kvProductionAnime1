import numpy as np
from PIL import Image
o=Image.new('RGB',(1600,1160),'#66728a')
def isi(f): return np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255
bg=np.array([.40,.447,.54])
for r,f in enumerate(['sim/asap1.png','sim/asap2.png']):
    a=isi(f)
    for i,n in enumerate([0,5,12,20,28,36,42,47]):
        c=a[(n//8)*128:(n//8)*128+128,(n%8)*128:(n%8)*128+128]; col=np.array([.12,.13,.16])*(1-c[...,:1])+np.array([.93,.95,1])*c[...,:1]; q=bg*(1-c[...,1:2])+col*c[...,1:2]; o.paste(Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8)).resize((200,200),3),(i*200,r*200))
for r,f in enumerate(['sim/api1.png','sim/api2.png']):
    a=isi(f)
    for i,n in enumerate([0,3,6,9,14,19,25,31]):
        c=a[(n//8)*192:(n//8)*192+192,(n%8)*96:(n%8)*96+96]; e=c[...,:1]; col=np.concatenate([np.clip(e*2.6,0,1),np.clip(e*1.75-.22,0,1),np.clip(e*1.5-.75,0,1)],-1); q=bg*(1-np.clip(e*1.4+c[...,2:]*.5,0,1))+col*np.clip(e*1.6,0,1); o.paste(Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8)).resize((190,380),3),(i*200,400+r*380))
o.save('uj/h/sim.jpg',quality=92)
