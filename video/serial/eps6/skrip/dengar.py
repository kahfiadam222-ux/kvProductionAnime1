# dengar tiap adegan terpisah supaya tidak ada bagian yang terlewat
import json,re,difflib,subprocess,numpy as np
from faster_whisper import WhisperModel
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo_eps6.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32); m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4); TL=json.load(open('timeline_eps6.json')); b=lambda s:re.sub(r'[^a-z ]','',s.lower()).strip()
for n in dict.fromkeys(q['adegan'] for q in TL):
    L=[q for q in TL if q['adegan']==n]; a,z=L[0]['mulai']-.2,L[-1]['selesai']+.3; seg,_=m.transcribe(x[int(max(0,a)*16000):int(z*16000)],language='id',beam_size=2,condition_on_previous_text=False); h=' '.join(s.text.strip() for s in seg); t=' '.join(q['teks'] for q in L); k=difflib.SequenceMatcher(None,b(h),b(t)).ratio(); print(n,round(k,2),h if k<.95 else '')
