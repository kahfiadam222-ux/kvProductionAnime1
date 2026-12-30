import json,os,subprocess,time; from concurrent.futures import ThreadPoolExecutor; from daftar_kering import B
os.makedirs('mp3',exist_ok=True)
def satu(q):
    k,d,p,n=q; f=f'mp3/{k}_{n}.mp3'
    if os.path.exists(f): return 0
    b=dict(text=p,duration_seconds=max(.5,d),prompt_influence=(.45,.6,.75)[n%3],model_id="eleven_text_to_sound_v2")
    for t in range(4):
        r=subprocess.run(['curl','-s','-m','60','-o',f+'.t','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
        if r=='200': os.rename(f+'.t',f); return 1
        if r in('400','401','402','403','422'): break
        time.sleep(2*(t+1))
    print('gagal',k,n,r,open(f+'.t',errors='ignore').read()[:200]); return -1
with ThreadPoolExecutor(4) as x: R=list(x.map(satu,[(k,d,p,n) for k,d,c,p in B for n in range(c)]))
print('berhasil',R.count(1)+R.count(0),'gagal',R.count(-1))
