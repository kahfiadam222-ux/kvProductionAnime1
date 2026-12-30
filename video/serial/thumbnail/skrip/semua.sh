cd /tmp/claude-0/s/171780634141/scratchpad/thumb; python3 jadi.py hd2 out2 ${1:-90} && node judul.mjs out2 f/fontsource-anton-6.0.1/package/files/anton-latin-400-normal.woff2 && python3 -c "
from PIL import Image
I=[Image.open(f'out2/eps{i}.png').convert('RGB').resize((540,960),Image.LANCZOS) for i in range(1,7)]
s=Image.new('RGB',(1640,1930),'#111'); [s.paste(m,(i%3*550,i//3*970)) for i,m in enumerate(I)]; s.save('out2/lembar.jpg',quality=92)"
