# susun ulang naskah laga 7 sampai berkas siap render
cd /tmp/claude-0/s/171780634141/scratchpad; python3 laga8.py && node laga8_waktu.mjs | cat ; node kk/scripts/laga.mjs laga8.json laga8s.json | tail -1; python3 - <<'P'
import subprocess,time,os
f='uj/l8/roh_bertarung_siap.json'; 
if os.path.exists(f): os.remove(f)
p=subprocess.Popen(['python3','kk/scripts/buat.py','laga8s.json','--out','uj/l8','--cek'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
while not os.path.exists(f) and p.poll() is None: time.sleep(.3)
time.sleep(1); p.terminate(); p.wait(); print('siap',os.path.getsize(f))
P
