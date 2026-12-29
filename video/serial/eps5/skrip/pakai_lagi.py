import json,subprocess,os,shutil
S='/tmp/claude-0/s/171780634141/scratchpad/eps5/';o=json.load(open(S+'siap_lama.json'));n=json.load(open(S+'hasil/eps5_siap.json'))
A=list(zip(o['adegan'],n['adegan']));b=[i for i,(x,y) in enumerate(A) if x['drone']!=y['drone']]
print('data beda',b)
json.dump(n,open(S+'peta.json','w'),ensure_ascii=False)
subprocess.run(['node','scripts/drone.mjs',S+'peta.json','--detik','9999','--ukuran','1080x1920'],check=True)
F=os.path.expanduser('~/.cache/kartun-kisah/dunia/film/');q=json.load(open(S+'peta.json'));ganti={26,27,32,36,55}|set(b);k=0;kurang=[]
for i,a in enumerate(q['adegan']):
  if i in ganti: continue
  ol=o['adegan'][i]['latar'][5:].split('/')[0];nw,j=a['latar'][5:].split('/')
  if ol==nw: continue
  if not os.path.isdir(F+ol) or sum(f.endswith('.webp') for f in os.listdir(F+ol))<int(j): kurang.append(i);continue
  if os.path.islink(F+nw): os.unlink(F+nw)
  elif os.path.isdir(F+nw): shutil.rmtree(F+nw)
  os.symlink(F+ol,F+nw);k+=1
print('dipakai lagi',k,'digambar ulang',sorted(ganti),'tidak lengkap',kurang)
