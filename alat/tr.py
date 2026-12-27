import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
m=WhisperModel("small",device="cpu",compute_type="int8")
s,i=m.transcribe(a,language="id",word_timestamps=True)
for x in s: print(f"{x.start:.2f}-{x.end:.2f} {x.text}")
