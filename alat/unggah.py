import os,subprocess,shutil,time
A='/home/user/kvProductionAnime1';R='/home/user/kvproductionanime1'
def g(*a,**k): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True,**k)
T='\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_015oJmZdjvn4z9i9x1K9PAaS'
g('config','core.compression','1');g('config','http.postBuffer','524288000')
F=[os.path.relpath(os.path.join(d,f),A) for d,_,fs in os.walk(A) for f in fs]
G=[('Skill kartun-kisah, alat, dan dunia 3D',[f for f in F if not f.startswith(('aset/','video/'))])]
for nm,p in [('Aset dunia','aset/dunia/'),('Aset gambar Kai','aset/tokoh/'),('Pustaka SFX ElevenLabs','aset/sfx_elevenlabs/'),('Aset tokoh, senjata, dan unsur','aset/kartun-kisah/'),('Video pertarungan','video/pertarungan/'),('Video serial','video/serial/')]:
    b=[];s=0;k=0;L=sorted(f for f in F if f.startswith(p));B=[]
    for f in L:
        z=os.path.getsize(A+'/'+f)
        if b and s+z>140e6: B.append(b);b=[];s=0
        b.append(f);s+=z
    B.append(b)
    for i,b in enumerate(B): G.append((nm+(f' ({i+1}/{len(B)})' if len(B)>1 else ''),b))
print(len(F),sum(len(b) for _,b in G),len(G),flush=True)
for nm,b in G:
    for f in b:
        os.makedirs(os.path.dirname(f'{R}/{f}'),exist_ok=True)
        shutil.copy2(f'{A}/{f}',f'{R}/{f}')
    r=g('add','-f','--pathspec-from-file=-',input='\n'.join(b))
    if r.returncode: print('ADD',r.stderr[-400:]);break
    if g('diff','--cached','--quiet').returncode:
        r=g('commit','-q','-m',nm+T)
        if r.returncode: print('COMMIT',r.stderr[-400:],r.stdout[-300:]);break
    ok=0
    for t in range(5):
        r=g('push','-u','origin','main')
        if r.returncode==0: ok=1;break
        print('ULANG',t,r.stderr[-400:],flush=True);time.sleep(2**(t+1))
    print('OK' if ok else 'GAGAL',nm,len(b),flush=True)
    if not ok: break
else: print('SELESAI')
