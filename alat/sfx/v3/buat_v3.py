import json,os,subprocess,time; from concurrent.futures import ThreadPoolExecutor; from daftar_v3 import D
KR=". Foley recorded close in an acoustically dead studio, dry, no reverb, no echo, no music"
def satu(q):
    k,d,j,p,n=q; f=f'mp3/{k}_{n}.mp3'
    if os.path.exists(f): return 0
    b=dict(text=p+(". No music" if j=='latar' else KR),duration_seconds=max(.5,d),prompt_influence=(.3,.45,.6)[n],model_id="eleven_text_to_sound_v3")
    for t in range(5):
        r=subprocess.run(['curl','-s','-m','90','-o',f+'.t','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
        if r=='200': os.rename(f+'.t',f); return 1
        if r in('400','401','402','403','422'): break
        time.sleep(3*(t+1))
    print('gagal',k,n,r,open(f+'.t',errors='ignore').read()[:200] if os.path.exists(f+'.t') else ''); return -1
with ThreadPoolExecutor(4) as x: R=list(x.map(satu,[(k,d,j,p,n) for k,_,d,j,p in D for n in range(1 if j=='latar' else 3)]))
print('jadi',sum(r>=0 for r in R),'gagal',R.count(-1))
