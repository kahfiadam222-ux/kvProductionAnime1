import sys,os,json
from pathlib import Path
S=os.environ['S']; M=S+'/gabung/skill/kartun-kisah'; K=json.load(open(M+'/aset/sfx_ai/katalog.json'))
T={'zirah_derit':('tajam_derit',.7),'zirah_langkah_a':('tajam_langkah_a',.9),'zirah_langkah_b':('tajam_langkah_b',.9),'mendarat_kuat':('tajam_mendarat',.85),'uap_desis':('tajam_uap',.55),'lompat':('tajam_lompat',.9),'peti_goyang':('tajam_peti',.8),'seret_kaki':('tajam_seret',.75),'hantam_bata':('tajam_bata',1.05),'jubah_kibas':('tajam_jubah',.6),'hantam_lantai':('tajam_hantam',1.15),'renyah_1':('tajam_remuk',.5),'renyah_2':('tajam_remuk',.6),'renyah_3':('tajam_remuk',.8),'renyah_4':('tajam_remuk',.4),'dentam':('tajam_dentam',.8),'kelebat_petir':('ref_kelebat',0.6),'genggam_pedang':('ref_genggam',1.0),'cabut_pedang':('ref_cabut',1.35),'petir_bilah':('ref_petir',0.85),'wus_cambuk':('ref_ayun',1.0),'hindar_a':('ref_ayun',0.85),'hindar_b':('ref_ayun',0.8),'tapak_geser':('tajam_geser',.55),'besi_jatuh':('tajam_besi',.75),'lesat':('tajam_lompat',.8),'tebas_kilat':('dahsyat_r_tebas',1.3),'hantam_pamungkas':('dahsyat_t_pamungkas',1.2),'zirah_belah':('dahsyat_t_zirah',1.15),'sarung_masuk':('ref_sarung',1.25)}
def ganti(sfx):
    out=[]; n=0; sisa=set()
    for t,nm,g in sorted(sfx):
        b=nm[3:] if nm.startswith('ai_') else nm
        if 100.7<t<138.8 and b in T:
            baru,gg=T[b]
            if 136.5<=t<138.0:   # saat narator bicara: lebih pelan
                if b=='wus_cambuk': baru,gg=('ref_putar',.6) if t<136.7 else ('ref_ayun',.4)
                if b=='cabut_pedang': baru,gg='ref_ayun',.35
                if b=='kelebat_petir': gg=.2
            elif b=='kelebat_petir': gg=1.1 if 133<t<134 else .3
            elif b=='genggam_pedang' and 133<t<134: gg=.8
            if 114.5<t<121.7: gg*=.5
            if 136.4<t<138.3: gg*=.6
            d=K.get(b,{}).get('puncak',0)-K[baru]['puncak']; out.append((round(max(0,t+d),3),'ai_'+baru,gg)); n+=1
        else:
            out.append((t,nm,g))
            if 100.7<t<138.8: sisa.add(b)
    out.append((123.35,'ai_ref_dengung',.55)); print('diganti',n,'| tetap:',sorted(sisa)); return out
src=Path(M+'/scripts/buat.py').read_text().split('# 4. gambar')[0]
kunci='ep["subtitle"] = sub; J ='; assert kunci in src
src=src.replace(kunci,'sfx = ganti(sfx)\n'+kunci)
sys.argv=['buat.py',S+'/eps6/eps6.json','--out',S+'/eps6/film3','--rekaman',S+'/eps6/vo_eps6.mp3']
exec(compile(src,M+'/scripts/buat.py','exec'),{'__file__':M+'/scripts/buat.py','__name__':'__main__','ganti':ganti})
