import json,subprocess,os,concurrent.futures as cf
def kirim(url,d,f):
    if os.path.exists(f): return
    c=subprocess.run(['curl','-s','-m','400','-o',f,'-w','%{http_code}','-X','POST',url,'-H','content-type: application/json','-d',json.dumps(d)],capture_output=True,text=True).stdout
    print(f,c,'' if c=='200' else open(f,errors='ignore').read()[:300])
    if c!='200': os.remove(f)
K=' Completely dry, no reverb, no echo, close and punchy, single sound, no music, no voice.'
SFX=dict(tebas=("Extremely fast razor katana slash: sharp air cut whoosh with a bright metallic shing and a hard cutting impact",.8),
 hantam=("Huge heavy anime finishing blow impact: deep sub bass thud with a crisp crack, very powerful",1.2),
 beruntun=("Rapid barrage of eight lightning fast sword slashes in quick succession, sharp whooshes and steel cuts, aggressive",2.2),
 adu=("Violent steel sword clash, two heavy blades colliding hard with sharp ring and grinding sparks",.9),
 roboh=("Armored body slammed hard onto a metal rooftop, heavy thud with short metal rattle",1.0),
 lesat=("Supersonic dash of a swordsman: very fast air rip whoosh with electric crackle",.8))
MUS=dict(tarung=("Ferocious high speed anime sword battle theme, 170 BPM, starts at full power on the first beat: thunderous taiko, rapid shamisen riffs, driving low strings ostinato, sharp brass stabs, shakuhachi screams, heroic and relentless.",40000),
 terdesak=("Desperate anime battle theme, 150 BPM, starts immediately: pounding machine-like percussion, urgent low strings climbing, heavy brass hits, a lone swordsman surrounded and being overwhelmed, intense to the last second.",26000))
def s(q): n,(p,d)=q; kirim('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_192',dict(text=p+'.'+K,duration_seconds=d,prompt_influence=.6),f'bunyi/{n}.mp3')
def m(q): n,(p,d)=q; kirim('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192',dict(prompt=p+' Instrumental only, no vocals.',music_length_ms=d,model_id='music_v2',force_instrumental=True),f'bunyi/{n}.mp3')
with cf.ThreadPoolExecutor(2) as x: list(x.map(s,SFX.items()))
with cf.ThreadPoolExecutor(2) as x: list(x.map(m,MUS.items()))
