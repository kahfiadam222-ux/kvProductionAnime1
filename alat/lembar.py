import sys; from PIL import Image, ImageDraw
# lembar.py <keluaran> <kolom> <lebar> berkas...
out, k, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = sys.argv[4:]; I = [Image.open(f).convert('RGB') for f in L]; h = round(I[0].height * w / I[0].width); r = -(-len(L) // k); o = Image.new('RGB', (k * w, r * h))
for i, m in enumerate(I): o.paste(m.resize((w, h), Image.LANCZOS), (i % k * w, i // k * h))
o.save(out, quality=88); print(o.size)
