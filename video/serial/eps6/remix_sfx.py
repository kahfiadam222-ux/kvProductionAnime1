# campur ulang suara Eps 6 saja (tanpa render gambar), bunyi duel diganti versi dahsyat
import sys,os,json
from pathlib import Path
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah'; K=json.load(open(M+'/aset/sfx_ai/katalog.json'))
def ganti(sfx):
    out=[]; n=0; wus=[]
    for t,nm,g in sorted(sfx):
        b=nm[3:] if nm.startswith('ai_') else nm; baru=None
        if 121.7<t<138.2:
            putar=136.5<=t<138.0
            T={'kelebat_petir':('hunus_kelebat',1.1 if 133<t<134 else .3),'genggam_pedang':('hunus_genggam',.95),'cabut_pedang':('hunus_cabut',1.35),'petir_bilah':('hunus_petir',.8),'wus_cambuk':('hunus_ayun',1.0),'hantam_lantai':('dahsyat_hantam',1.2),'tebas_kilat':('dahsyat_tebas',1.35),'hantam_pamungkas':('dahsyat_pamungkas',1.2),'zirah_belah':('dahsyat_zirah',1.15),'sarung_masuk':('hunus_sarung',1.25)}
            if putar: T.update({'wus_cambuk':('hunus_putar',.5) if t<136.7 else ('hunus_ayun',.4),'cabut_pedang':('hunus_ayun',.35),'kelebat_petir':('kelebat_petir',.2)})
            if b in T: baru=T[b]
        if baru:
            d=K.get(b,{}).get('puncak',0)-K[baru[0]]['puncak']; q=(round(max(0,t+d),3),'ai_'+baru[0],baru[1]); n+=1; print(f'{t:7.2f} {b:18s} -> {baru[0]}'); out.append(q)
        else: out.append((t,nm,g))
    print('diganti',n); return out
src=Path(M+'/scripts/buat.py').read_text().split('# 4. gambar')[0]
kunci='ep["subtitle"] = sub; J ='; assert kunci in src
src=src.replace(kunci,'sfx = ganti(sfx)\n'+kunci)
sys.argv=['buat.py',S+'/eps6/eps6.json','--out',S+'/eps6/film3','--rekaman',S+'/eps6/vo_eps6.mp3']
exec(compile(src,M+'/scripts/buat.py','exec'),{'__file__':M+'/scripts/buat.py','__name__':'__main__','ganti':ganti})
