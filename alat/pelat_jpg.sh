cd /tmp/claude-0/s/171780634141/scratchpad; mkdir -p kk/engine/latar3d; python3 - <<'P'
import glob,os; from PIL import Image
for f in glob.glob('uj/pelat/*.png'):
    n=os.path.basename(f).split('_')[0]; Image.open(f).convert('RGB').save(f'kk/engine/latar3d/{n}.jpg',quality=84)
P
for k in kk_naira kk_pamer kk_air kk_g kk_set; do cp -r kk/. $k/; done; du -sh kk/engine/latar3d
