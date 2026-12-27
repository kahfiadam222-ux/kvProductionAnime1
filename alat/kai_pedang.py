import json
d=json.load(open('/home/user/kartun-kisah/contoh/serial_2_kai_dari_dlaga.json'))['tokoh']; k=d['kai']
json.dump({'tokoh':{'kai':k,'kaip':{**k,'senjata':'bokken'}}},open('/tmp/claude-0/s/171780634141/scratchpad/kai.json','w'))
