# st5b.sh folder t1,t2,... : gambar diam laga dari berkas siap, 2 proses
cd /tmp/claude-0/s/171780634141/scratchpad; rm -rf $1; python3 - "$2" > /tmp/claude-0/s/171780634141/scratchpad/.bg <<'P'
import sys; L=sys.argv[1].split(','); print(','.join(L[::2])); print(','.join(L[1::2]))
P
while read l; do timeout 560 node kk/scripts/render.mjs uj/m6/dampak_kekuatan_siap.json --still $l --out $1 2>&1 | grep -v "Shadow\|^$" | tail -3 & done < .bg; wait
python3 - $1 <<'P'
import sys; from PIL import Image; import glob
L=sorted(glob.glob(sys.argv[1]+'/*.png'),key=lambda f:float(f.split('_')[-1][:-4])); print(len(L)); o=Image.new('RGB',(6*340,(len(L)+5)//6*604))
for i,f in enumerate(L): o.paste(Image.open(f).convert('RGB').resize((340,604)),(i%6*340,i//6*604))
o.save(sys.argv[1]+'/all.jpg',quality=90)
P
