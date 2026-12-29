"""Naskah adegan Episode 5: menyusun serial_eps5.json dari VO dan daftar bidikan."""
import re as _re
S5 = '/tmp/claude-0/s/171780634141/scratchpad/eps5/'
exec(open(S5 + 'adegan6.py').read())
adegan.sort(key=lambda a: a['mulai'])
for i, a in enumerate(adegan):
    t0 = a['mulai']
    if 'drone' not in a: a.setdefault('gr', REDUP['gr']); a.setdefault('grB', REDUP['grB']); a.setdefault('grT', REDUP['grT']); continue
    d = a['drone']; d['nama'] = f"{i + 1:02d}_" + _re.sub(r'^\d+_', '', d['nama']); d['kamera']['rendah'] = .08
    for ak in d['aktor']:
        s = ak.pop('_s', None); ak.pop('_u', None)
        if s: ak['bicara'] = {'v': MULUT[s], 't0': round(-t0, 2), 'fps': FPS, 'alis': [[round(t - t0, 2), v] for t, v in ALIS[s]]}
        if ak.get('tokoh') and ak['laku'] == [[0, 'tegak']]: ak['laku'] = [[0, 'tegak', 'lurus', {'hy': 88, 'kl': [-6, 0], 'kr': [7, 0]}]]
    d['benda'] = d.get('benda', [])
    # lorong pandang kamera -> tokoh dibersihkan dari batu, semak, dan rumput tinggi supaya tidak ada yang menutupi badan
    J = []
    for k in d['kamera']['kunci']:
        for ak in d['aktor']:
            for u in (.15, .35, .55, .75, .9, 1.0, 1.12): J.append([round(k['p'][0] + (ak['di'][0] - k['p'][0]) * u, 2), round(k['p'][2] + (ak['di'][1] - k['p'][2]) * u, 2), .75])
    d['bersih'] = J + ([[-195.4, z, 2.2] for z in (20.5, 22.5, 24.5, 26.5)] if d.get('nama') == '37_mundur' else []); d['tanpaRumput'] = d.get('tanpaRumput', []) + J[::2]
    if d['jam'] == 'malam': a['gr'] = {'gr': [1.08, 1.0, 1, 0], 'grB': [.03, .05, .11], 'grT': [1, 1, 1]}
nas = [{'id': f'n{i}', 'teks': r['teks'], 'jeda': .25} for i, r in enumerate(TL)]
ep = {'nama': 'eps5', 'gaya': 'sinema', 'fps': 24, 'durasi': DURASI, 'gayaSubtitle': {'y': .845, 'ukuran': 56},
      'musik': {'bpm': 96, 'fase': [[0, .3], [T(4), .22], [T(6), .75], [T(11), .55], [T(12), .35], [T(15), .5], [T(16), .28], [T(19), .9], [T(22), 1], [T(24), .35], [T(27), .5], [T(30), .28], [T(33), .5], [T(35), .75]]},
      'musikDb': -20, 'sfxDb': -5, 'sfxAI': 1, 'gelegar': .8, 'hidup': 1, 'lincah': 1, 'modern': 1, 'mantap': .8, 'kaburGerak': 1, 'lebur': .2, 'jumlahCek': 48, 'tokoh': tokoh, 'naskah': nas, 'adegan': adegan}
ANCANG = {'ancang': {'tr': [8, 108], 'tl': [6, 97], 'th': 1.95}}
for a in ep['adegan']:
    for x in a.get('drone', {}).get('aktor', []):
        if x.get('alat') == 'w_katana': x['laku'] = [[l[0], l[1], l[2] if len(l) > 2 else 'lembut', {**(l[3] if len(l) > 3 else {}), 'dua': 1, **ANCANG.get(l[1], {})}] if l[1] in ('siaga', 'ancang', 'tebas', 'angkat') else l for l in x['laku']]
json.dump(ep, open(S + 'serial_eps5.json', 'w'), ensure_ascii=False, indent=1)
B_ = []
for i, a in enumerate(adegan):
    if 'drone' in a: dur = (adegan[i + 1]['mulai'] if i + 1 < len(adegan) else DURASI) - a['mulai'] + .3; B_.append({**a['drone'], 'dur': round(dur, 2), 'lihat': [round(dur * .62, 2)]})
json.dump({'tokoh': tokoh, 'bidikan': B_}, open(S + 'lihat5.json', 'w'), ensure_ascii=False)
L_ = [(adegan[i + 1]['mulai'] if i + 1 < len(adegan) else DURASI) - a['mulai'] for i, a in enumerate(adegan)]
print(len(adegan), 'adegan', DURASI, 'dtk; terpendek', round(min(L_), 2), 'terpanjang', round(max(L_), 2), [a.get('drone', {}).get('nama') for a, l in zip(adegan, L_) if l < .8])
