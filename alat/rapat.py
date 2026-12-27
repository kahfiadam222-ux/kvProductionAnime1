import sys
from PIL import Image
S='/tmp/claude-0/s/171780634141/scratchpad/'
for n in sys.argv[2:]:
  k=int(sys.argv[1]); m=Image.open(S+n+'.jpg'); print(n,m.size)
