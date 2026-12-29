import json,os,subprocess,sys,time; from concurrent.futures import ThreadPoolExecutor; from daftar import D
def satu(q):
    kel,k,dt,p=q; f=f'mp3/{kel}/{k}.mp3'; os.makedirs(os.path.dirname(f),exist_ok=True)
    if os.path.exists(f): return 0
    lp=kel.startswith('08'); b={"text":p+(", seamless background" if lp else "")+", no music","duration_seconds":dt,"prompt_influence":.45,"model_id":"eleven_text_to_sound_v2","loop":lp}
    for t in range(4):
        r=subprocess.run(['curl','-s','-m','90','-D',f+'.h','-o',f+'.t','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
        if r=='200':
            c=[int(l.split(':')[1]) for l in open(f+'.h') if l.lower().startswith('character-cost')]; os.remove(f+'.h'); os.rename(f+'.t',f); open('biaya.txt','a').write(f'{k} {c[0] if c else 0}\n'); return 1
        e=open(f+'.t',errors='ignore').read()[:300] if os.path.exists(f+'.t') else ''
        if r in('401','402','403','400','422'): print(k,r,e,flush=True); return -1
        time.sleep(3*(t+1))
    print('gagal',k,r,e); return -1
if __name__=='__main__':
    L=[(g,a,d,p) for g,v in D.items() for a,_,d,p in v]; print(len(L),'bunyi',sum(q[2] for q in L),'dtk, perkiraan',round(sum(q[2] for q in L)*11),'kredit',flush=True)
    if len(sys.argv)>1: sys.exit()
    with ThreadPoolExecutor(3) as x: R=list(x.map(satu,L))
    print('baru',R.count(1),'gagal',R.count(-1))
