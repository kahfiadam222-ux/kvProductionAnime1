exec(open(S5 + 'dasar6.py').read())
END = lambda i: T(i + 1) - .08 if i + 1 < len(TL) else DURASI
def kam(L, a, b, dur, fov=(42, 40), mr=(0, 0)): return [cam(L, a[0], a[1], a[2], fov[0], mr=mr[0]), cam(L, b[0], b[1], b[2], fov[1], t=dur, mr=mr[1])]
def saringan(ak, kk):
    """kerumunan: hanya yang utuh di layar dan tidak bertumpuk yang ikut (yang terdekat didahulukan)"""
    by = {a['nama']: a for a in ak}; O = []; Q = lambda a: [layar(None, a, k, by) for k in kk]
    for a in sorted(ak, key=lambda a: Q(a)[0][2] if Q(a)[0] else 99):
        q = Q(a)
        if any(not z or z[0] < -1 or z[1] > 1 for z in q): continue
        if any(min(z[1], y[1]) - max(z[0], y[0]) > .04 for b in O for z, y in zip(q, Q(b))): continue
        O.append(a)
    return O
def shotD(t0, t1, nama, jam, ak, L, a, b, fov=(42, 40), mr=(0, 0), sfx=None, goyang=.12, isi=None, saring=0, **kw): return D(t0, nama, jam, saringan(ak, kam(L, a, b, t1 - t0, fov, mr)) if saring else ak, kam(L, a, b, t1 - t0, fov, mr), sfx, goyang=goyang, **(isi or {}), **kw)
S_ = {'senyum': 1}
# ===== A. MAKAN MALAM =====
shotD(0, 1.5, 'hidangan', 'malam', [], RUMAH, ((.42, .55), 1.75, [.05, .72, -.22]), ((.15, .72), 1.62, [0, .74, -.24]), (34, 38), sfx=[(.05, 'ai_gelas_piring', .7), (0, 'ai_suasana_dlaga', .35)], isi=isiM, potong=0)
shotD(1.5, 4.1, 'makan_bersama', 'malam', meja(ayah=[[0, 'duduk', 'lembut', S_]], darsa=[[0, 'duduk', 'lembut', S_]]), RUMAH, ((-.15, 4.7), 1.4, [0, .98, -.6]), ((.05, 4.6), 1.35, [0, 1.0, -.6]), (56, 54), isi=isiM)
ambil(0, RUMAH, meja, 'ayah', 'cu', 'malam', isiM, {'ayah': [[0, 'duduk', 'lembut', S_], [.3, 'duduk', 'cepat', {'tr': [46, 84], **S_}]]}, t0=4.1, t1=5.3)
ambil(0, RUMAH, meja, 'darsa', 'cu', 'malam', isiM, {'darsa': [[0, 'duduk', 'lembut', S_], [.4, 'duduk', 'lembut', {'tl': [44, 80], **S_}]]}, t0=5.3, t1=T(1) - .08)
ambil(1, RUMAH, lambda: meja(ibu=[[0, 'anggun', 'lembut', S_], [.5, '~ulur_tangan']]), 'ibu', 'med', 'malam', isiM)
ambil(2, RUMAH, meja, 'darsa', 'med', 'malam', isiM, {'darsa': [[0, 'duduk', 'lembut', S_], [1.1, 'duduk', 'lembut', {'tl': [30, 100], **S_}], [2.2, 'duduk']]}, t1=T(2) + 2.6, side=-1)
ambil(2, RUMAH, meja, 'kakak', 'dutch', 'malam', isiM, {'kakak': [[0, 'duduk', 'lembut', S_]], 'kai': [[0, 'duduk', 'lembut', S_]]}, t0=T(2) + 2.6)
m = T(3) + 2.0
shotD(T(3) - .08, m, 'tawa_sekeluarga', 'malam', meja(ayah=[[0, 'duduk', 'lembut', S_], [.5, 'duduk', 'lembut', {'tr': [38, 112], **S_}]], darsa=[[0, 'duduk', 'lembut', S_]], ibu=[[0, '~tepuk']]), RUMAH, ((.3, 4.8), 1.75, [0, 1.0, -.5]), ((.1, 4.7), 1.65, [0, 1.0, -.5]), (56, 54), isi=isiM)
shotD(m, END(3), 'senyum_pudar', 'malam', meja(darsa=[[0, 'duduk', 'lembut', S_], [1.1, 'duduk', 'lembut', {'geram': 0, 'mulut': 0, 'senyum': -.7, 'alis': 0, 'mata': .78, 'kp': .06}]]), RUMAH, ((.45, 1.6), 1.15, [1.12, .98, -.13]), ((.55, 1.35), 1.13, [1.12, 1.0, -.13]), (33, 29), sfx=[(1.0, 'ai_detak_jantung', .6)], isi=isiM)
# ===== B. KECURIGAAN =====
ambil(4, RUMAH, buku, 'kakak', 'cu', 'malam', isiR, {'kakak': [[0, 'pikir'], [1.5, '~tunjuk']]}, sfx=[(.1, 'ai_buka_buku', .6)])
adegan[-1]['potong'] = 0
m = T(5) + 1.35
ambil(5, RUMAH, buku, 'kai', 'ecu', 'malam', isiR, t1=m, sfx=[(.6, 'ai_kacamata', .6)])
d = END(5) - m
shotD(m, END(5), 'lentera_malam', 'malam', [A(RUMAH, 'darsa', -1.5, -2.2, 62, [[0, '~jalan_mengendap', 3]], pegang={'jenis': 'oborTangan', 'api': 1, 'sApi': .15, 'tangan': 'kanan'}, pindah=[[0, 0], [d, .8 * d, 'lurus']])], RUMAH, ((.9, 1.6), .8, [-.8, 1.1, -1.8]), ((.8, 1.3), .85, [-.4, 1.15, -1.6]), (40, 37), sfx=[(0, 'ai_langkah_kayu', .8), (.2, 'ai_naik_tegang', .5)], isi={**isiR, 'terang': .82})
# ===== C. GUDANG TERBAKAR =====
m = T(6) + 1.75; ak = buku(); ak[0]['laku'] = [[0, 'baca'], [.35, 'kaget', 'cepat']]; ak[1]['laku'] = [[0, 'tegak'], [.3, 'kaget', 'cepat']]
shotD(T(6) - .08, m, 'ribut_di_luar', 'malam', ak, RUMAH, ((.3, 5.0), 1.1, [.05, 1.1, 0]), ((.1, 4.6), 1.15, [.05, 1.15, 0]), (42, 40), (5, 8), sfx=[(.05, 'ai_sorak', .4), (.6, 'ai_api_bakar', .5)], goyang=.3, isi={**isiR, 'lampu': [lampu(RUMAH, -1.9, 2.3, 1.6, '#ff6a20', .20), lampu(RUMAH, 1.8, 2.0, 1.4, '#ff8030', .15)], 'semburan': [bara(RUMAH, 0, .6, 1.6, 50)]})
d = END(6) - m; ak = [lariW(4, .1, -2.6, 0, .9, d), lariW(16, -1.15, -2.9, 4, .8, d), lariW(1, 1.25, -2.8, -4, .8, d)]
shotD(m, END(6), 'gudang_terbakar', 'malam', ak, G, ((.9, 4.6), .45, [0, 2.1, -4.2]), ((.3, 3.9), .55, [0, 1.95, -4.0]), (58, 55), sfx=[(0, 'ai_api_semburan', .9), (0, 'ai_api_bakar', .7), (.1, 'ai_sorak', .35)], goyang=.35, isi=isiG())
ambil(7, G, lambda: ramai((4, 'warga')), 'w4', 'low', 'malam', isiG(), {'w4': [[0, '~tunjuk', 3]]}, sfx=[(0, 'ai_api_bakar', .5), (1.4, 'ai_sorak', .35)], goyang=.3)
m1, m2 = T(8) + 2.1, T(8) + 4.2
ambil(8, GR, kita, 'kenshin', 'low', 'malam', isiGR(), {'kenshin': [[0, 'tegak'], [.35, 'siaga', 'cepat', {'alis': 1}]]}, t1=m1, sfx=[(.35, 'ai_tarik_pedang', .9)])
ambil(8, GR, kita, 'kai', 'med', 'malam', isiGR(), {'kai': [[0, 'tegak'], [.2, 'lerai', 'lembut']], 'kenshin': [[0, 'siaga']]}, t0=m1, t1=m2)
shotD(m2, END(8), 'warga_panik', 'malam', ramai(), G, ((-.3, 3.6), 1.35, [0, 1.15, -1.0]), ((.2, 3.4), 1.3, [0, 1.15, -1.0]), (46, 45), saring=1, sfx=[(0, 'ai_sorak', .4), (1.0, 'ai_puing_1', .7)], goyang=.3, isi=isiG())
ambil(9, GR, kita2, 'ayah', 'med', 'malam', isiGR(), {'ayah': [[0, '~pijak_mantap'], [.5, 'pinggang', 'cepat', {'alis': 1}], [1.5, '~tunjuk']]}, goyang=.25, sfx=[(.05, 'ai_dentam', .8)])
ambil(10, GR, kita2, 'ibu', 'cu', 'malam', isiGR(), {'ibu': [[0, 'tegap'], [1.3, '~panggil']]})
m = T(11) + 1.25
shotD(T(11) - .08, m, 'semua_diam', 'malam', ramai(**{f'w{q[0]}': [[0, 'kaget', 'cepat'], [.9, 'tegap']] for q in KER}), G, ((.25, 3.5), 1.2, [0, 1.15, -1.1]), ((.2, 3.3), 1.2, [0, 1.15, -1.1]), (46, 45), saring=1, isi=isiG())
d = END(11) - m; ak = [lariW(4, -.95, -.9, 178, .9, d), lariW(12, .10, -.5, 181, 1.0, d), lariW(16, 1.10, -1.0, 183, .9, d)]
iG = isiG(kecil=2.2); iG['semburan'] = iG['semburan'] + [airG(-.9, .5), airG(.8, 1.1), {'jenis': 'asap', 'di': G.w(0, -3.9), 'naik': 1.8, 'luas': [1.6, .6, .3], 'n': 40, 'umur': 2, 'laju': [0, 1.0, 0], 'sebar': .4, 'ukur': [.3, 1.2], 'warna': '#d8d0cc', 'alfa': .3, 'mulai': .8}]
shotD(m, END(11), 'padamkan', 'malam', ak, G, ((-.2, 3.9), .8, [.1, 1.6, -3.4]), ((0, 3.7), .9, [.1, 1.6, -3.4]), (56, 53), saring=1, sfx=[(0, 'ai_lari_tanah', .8), (.5, 'ai_air', .8), (1.2, 'ai_air', .7)], goyang=.35, isi=iG)
# ===== D. DEDUKSI =====
m = T(12) + 1.0
ambil(12, GR, tiga, 'kai', 'med', 'malam', isiGR(), {'kai': [[0, 'tegak'], [.1, 'pikir', 'cepat']]}, t1=m)
ambil(12, GR, tiga, 'kai', 'cu', 'malam', isiGR(), {'kai': [[0, 'pikir'], [.8, 'kacamata'], [1.9, 'tegak', 'lembut', {'alis': 1}]]}, t0=m, sfx=[(1.0, 'ai_kacamata', .8)])
ambil(13, GR, tiga, 'kenshin', 'dutch', 'malam', isiGR(), side=-1)
ambil(14, GR, tiga, 'kai', 'ecu', 'malam', isiGR(), {'kai': [[0, 'tegak', 'lurus', {'mata': 1.15, 'alis': 1}]]}, sfx=[(.5, 'ai_hentak_judul', .7)])
# ===== E. BUKIT =====
m1, m2 = T(15) + 2.5, T(15) + 4.7
shotD(T(15) - .08, m1, 'naik_bukit', 'malam', [A(BUKIT, 'darsa', .3, 1.2, 176, [[0, '~lari_kecil', 7]], pegang={'jenis': 'oborTangan', 'api': 1, 'sApi': .15, 'tangan': 'kiri'}, **lari(2.7))], BUKIT, ((-.2, 3.9), .35, [.25, 1.0, -.2]), ((0, 3.3), .45, [.2, 1.0, -2.0]), (50, 46), sfx=[(0, 'ai_lari_tanah', .8), (0, 'ai_guntur_jauh', .5)], goyang=.35, isi=isiB(), potong=0)
shotD(m1, m2, 'sandal_anyam', 'malam', [A(BUKIT, 'darsa', -.12, .1, 178, [[0, '~jalan_cepat', 6]], pindah=[[0, 0], [2.6, 1.7, 'lurus']])], BUKIT, ((.55, 2.9), .95, [.08, .15, .5]), ((.45, 2.8), .8, [.06, .28, .2]), (36, 37), sfx=[(.1, 'ai_seret_kaki', .6)], isi=isiB(b=[B(BUKIT, 'jejakSandal', .15, .9, 180)]))
shotD(m2, END(15), 'ternyata_darsa', 'malam', [A(BUKIT, 'darsa', 0, 0, 0, [[0, 'tegak'], [.5, 'kaget', 'cepat', {'senyum': -1.1, 'alis': 0}]], pegang={'jenis': 'oborTangan', 'api': 1, 'sApi': .15, 'tangan': 'kiri'}, hadap=[[0, 175], [.5, 15, 'cepat']])], BUKIT, ((.3, 3.0), 1.2, [.1, 1.45, 0]), ((.2, 2.5), 1.35, [.1, 1.5, 0]), (42, 38), sfx=[(.45, 'ai_hentak_judul', .9)], isi=isiB())
ambil(16, BUKIT, temu, 'ayah', 'med', 'malam', isiB(), {'ayah': [[0, 'kaget'], [.9, '~ulur_tangan']]})
m = T(17) + 1.9
ambil(17, BUKIT, temu, 'darsa', 'cu', 'malam', isiB(), {'darsa': [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0}]]}, t1=m)
ambil(17, BUKIT, temu, 'darsa', 'low', 'malam', isiB(), {'darsa': [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0}], [.5, '~tadah']]}, t0=m, side=1)
m = T(18) + 2.7
shotD(T(18) - .08, m, 'diancam', 'malam', [A(BUKIT, 'darsa', .5, -.7, -25, [[0, 'rem', 'lembut', {'senyum': -1.1, 'alis': 0}]]), sil(BUKIT, 'dalang', -.62, -1.2, 60, 'tudung', [[0, 'tegap']], sl={'tinggi': 1.25})], BUKIT, ((-.2, 2.9), .55, [-.05, 1.35, -.4]), ((.1, 2.6), .6, [0, 1.35, -.4]), (46, 43), (-4, -7), sfx=[(0, 'ai_bisik_fitnah', .7), (.4, 'ai_naik_tegang', .6)], isi={**isiB(), 'terang': .8})
ambil(18, BUKIT, temu, 'darsa', 'ecu', 'malam', isiB(), {'darsa': [[0, 'lesu', 'lurus', {'mata': .8, 'senyum': -1.1, 'alis': 0}], [1.2, 'lesu', 'lembut', {'mata': .3, 'senyum': -1.1, 'alis': 0}]]}, t0=m, sfx=[(.6, 'ai_detak_jantung', .6)])
ambil(19, BUKIT, temu, 'kenshin', 'cu', 'malam', isiB(kilatan=[[.1, .3, 1.0]]), {'kenshin': [[0, 'siaga', 'cepat', {'alis': 1}]]}, sfx=[(0, 'ai_guntur_jauh', .9)], goyang=.35)
# ===== F. LAGA =====
m = T(20) + 2.75
ak = [sil(BUKIT, 'incar1', .1, -5.4, 0, 'pemburu', **lomp(.15, .9, 2.8)), sil(BUKIT, 'incar2', 1.45, -4.9, -10, 'pengintai', **lomp(.45, .7, 2.6)), sil(BUKIT, 'incar3', -1.35, -4.6, 10, 'penjagal', **lomp(.7, .8, 2.7))]
shotD(T(20) - .08, m, 'tiga_bayangan', 'malam', ak, BUKIT, ((.2, 3.9), .6, [0, 1.8, -2.6]), ((0, 3.4), .7, [0, 1.15, -2.2]), (58, 54), (5, -4), sfx=[(.1, 'ai_lompat', .9), (.45, 'ai_kelebat_bayang', .9), (.98, 'ai_mendarat_kuat', .9), (1.3, 'ai_mendarat_kuat', .8), (1.55, 'ai_mendarat_kuat', .9)], goyang=.4, guncang=[[.98, .25, .06], [1.3, .25, .05], [1.55, .35, .07]], kilatan=[[.35, .35, 1.2]], isi={**isiB(s=[debu(BUKIT, .1, -1.6, .98, '#6a7090'), debu(BUKIT, 1.1, -2.0, 1.3, '#6a7090'), debu(BUKIT, -.8, -1.8, 1.55, '#6a7090')]), 'batu': batuL})
d = END(20) - m; _LK = json.load(open(S + 'lari_kecil.json'))
def lariPanik(dur, cepat, muka, tangan):   # siklus lari yang dipercepat, badan condong, wajah ikut takut
    K, lama, H = _LK, _LK[-1][0], []; u = 0
    while u * lama * cepat < dur + .3:
        for x in (K[1:] if u else K): p = dict(x[1]); p['cd'] = p.get('cd', .14) + .16; p.update(muka); p.update(tangan(len(H))); H.append([round((u * lama + x[0]) * cepat, 3), p, *x[2:]])
        u += 1
    return H
_takut = {'mata': 1.2, 'alis': -.9, 'mulut': .75, 'senyum': -1.0}; _tegas = {'mata': 1.05, 'alis': 1, 'mulut': .55, 'senyum': -.5}
ak = [A(BUKIT, 'ayah', .62, -1.3, 0, lariPanik(d, .72, _tegas, lambda i: {}), pindah=[[0, 0], [d, 2.3 * d, 'lurus']]), A(BUKIT, 'darsa', -.52, -1.6, 0, lariPanik(d, .66, _takut, lambda i: {}), pindah=[[0, 0], [d, 2.3 * d, 'lurus']]), sil(BUKIT, 'incar1', .22, -4.6, 0, 'pemburu', [[0, '~lari_kecil', 6]], pindah=[[0, 0], [d, 2.75 * d, 'lurus']])]
shotD(m, END(20), 'mundur', 'malam', ak, BUKIT, ((-.6, 3.6), .60, [.12, 1.05, -1.2]), ((-.75, 9.0), .75, [.12, 1.1, 3.0]), (54, 47), (6, 3), sfx=[(0, 'ai_lari_tanah', 1), (.4, 'ai_kelebat_bayang', .7)], goyang=.6, isi=isiB())
ambil(21, BUKIT, tarung, 'kenshin', 'low', 'malam', isiB(s=percikP(.75, .6, 1.2, .3), kilatan=[[.3, .3, .9]], kilat=[sambar(.75, .4, .3, 1.9)]), {'kenshin': [[0, 'siaga'], [.3, 'angkat', 'cepat', {'alis': 1}], [1.5, 'siaga']]}, sfx=[(.3, 'ai_petir_serang', .8)], goyang=.3)
f0 = TL[22]['z'] + .08; f1, f2, f3 = f0 + 1.45, f0 + 3.75, T(23) - .1
ambil(22, BUKIT, tarung, 'kai', 'med', 'malam', isiB(), {'kai': [[0, 'tegak'], [.1, '~tunjuk', 2]]}, side=-1, goyang=.4, t1=f0)
d = f1 - f0; ak = [A(BUKIT, 'kenshin', .6, -1.4, 0, [[0, '~lari_kecil', 6]], alat='w_katana', pindah=[[0, 0], [d, 2.0 * d, 'lurus']]), A(BUKIT, 'kai', -.6, -1.7, 0, [[0, '~lari_kecil', 6]], pindah=[[0, 0], [d, 2.0 * d, 'lurus']]), sil(BUKIT, 'incar2', 0, -4.8, 0, 'pengintai', [[0, '~lari_kecil', 6]], pindah=[[0, 0], [d, 2.4 * d, 'lurus']])]
shotD(f0, f1, 'lari_berdua', 'malam', ak, BUKIT, ((.1, 3.4), .5, [0, 1.15, -1.4]), ((-.1, 6.0), .55, [0, 1.2, .8]), (50, 46), (-7, 5), sfx=[(0, 'ai_lari_tanah', 1), (.7, 'ai_wus_lembut', .8)], goyang=.55, isi=isiB())
k3 = T(23) + 1.35; k4 = T(23) + 2.35
exec(open(S5 + 'laga6.py').read())
ak = [A(BUKIT, 'kenshin', .1, 1.0, -28, [[0, 'tebas'], [.5, 'tebas', 'lurus'], [1.0, 'siaga']], alat='w_katana'), sil(BUKIT, 'incar1', -.95, -.9, 70, 'pemburu', [[0, 'kaget'], [.45, 'lesu', 'masuk', {'cd': .9}]], hilang=.8), sil(BUKIT, 'incar2', 1.05, -1.1, -70, 'pengintai', [[0, 'kaget'], [.55, 'lesu', 'masuk', {'cd': .9}]], hilang=.9)]
shotD(k3, k4, 'dua_tumbang', 'malam', ak, BUKIT, ((.2, 4.6), .32, [.05, 1.1, 0]), ((.1, 4.3), .4, [.05, 1.1, 0]), (52, 49), (-5, 0), sfx=[(.02, 'ai_dahsyat_1', 1), (.05, 'ai_guntur_jauh', .8), (.6, 'ai_dentam', .8)], guncang=[[0, .5, .10]], kilatan=[[0, .35, 1.4]], goyang=.3, isi=isiB(s=[asapH(-.95, -.9, .5), asapH(1.05, -1.1, .6), debu(BUKIT, -.95, -.8, 0, '#707898'), debu(BUKIT, 1.05, -1.0, 0, '#707898')] + percikP(-.95, -.8, 1.1) + percikP(1.05, -1.0, 1.1), kilat=[sambar(-.95, -.9, .0, .9), sambar(1.05, -1.1, .06, .9)]))
ak = [sil(BUKIT, 'incar3', u, v - 1.5, 5, 'penjagal', [[0, '~lari_kecil', 3], [.65, 'rem', 'cepat'], [1.0, 'tahanDiri', 'cepat'], [1.5, 'rem']], pindah=[[0, 0], [.65, 1.5, 'lurus'], [.8, 1.6]], sl={'dasar': .42})]
shotD(k4, END(23), 'terbenam', 'malam', ak, BUKIT, ((u + .7, v + 3.4), .8, [u + .05, .9, v]), ((u + .5, v + 3.0), .85, [u + .05, .85, v]), (52, 47), (5, 0), sfx=[(0, 'ai_lari_tanah', .7), (.62, 'ai_tenggelam', 1), (1.1, 'ai_seret_kaki', .7)], guncang=[[.65, .3, .05]], goyang=.3, isi=isiB(s=becek() + [cip(u, v + .1, .6, 260), cip(u, v + .1, 1.2, 120)]))
ambil(24, BUKIT, usai, 'kenshin', 'ots', 'malam', isiB(), {'kenshin': [[0, 'siaga'], [.6, 'tegak', 'lembut', {'senyum': .6}]]}, dari='kai', sfx=[(.5, 'ai_sarung_klik', .8)])
ambil(25, BUKIT, usai, 'kai', 'cu', 'malam', isiB(), {'kai': [[0, 'kacamata'], [.8, 'santai', 'lembut', S_]]}, sfx=[(.1, 'ai_kacamata', .7)])
ambil(26, BUKIT, usai, 'kenshin', 'ecu', 'malam', isiB(), {'kenshin': [[0, 'tegak', 'lurus', {'mata': .8, 'alis': .2}]]})
ambil(27, BUKIT, tanya, 'kai', 'med', 'malam', isiB(s=becek()), {'kai': [[0, '~tunjuk']]})
m = T(28) - .08; shotD(m, END(28), 'bayangan_bicara', 'malam', tanya(), BUKIT, ((u + .9, v + 2.6), .5, [u, .92, v]), ((u + .5, v + 2.0), .6, [u, .98, v]), (42, 36), (5, 8), sfx=[(0, 'ai_bisik_fitnah', .8), (1.0, 'ai_detak_jantung', .7)], isi=isiB(s=becek()))
m = T(29) + 2.4; ak = tanya(); ak[2]['hilang'] = 1.7; ak[0]['laku'] = [[0, 'tegak'], [1.5, 'rem', 'cepat']]; ak = [a for a in ak if a['nama'] != 'kenshin']
shotD(T(29) - .08, m, 'jadi_asap', 'malam', ak, BUKIT, ((u + .3, v + 5.0), .9, [u + .75, 1.05, v]), ((u + .4, v + 4.6), 1.0, [u + .75, 1.1, v]), (48, 46), sfx=[(1.3, 'ai_kelebat_lenyap', .9), (1.6, 'ai_angin', .5)], isi=isiB(s=becek() + [asapH(u, v, 1.0, 260)]))
ambil(29, BUKIT, usai, 'kai', 'cu', 'malam', isiB(), {'kai': [[0, 'tegak', 'lurus', {'mata': 1.15}], [.9, 'kacamata']]}, t0=m)
# ===== G. FAJAR =====
m1, m2 = T(30) + 2.2, T(30) + 4.1
shotD(T(30) - .1, m1, 'fajar_bukit', 'pagi', [A(BUKIT, 'darsa', .1, .2, 150, [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0}]])], BUKIT, ((-.6, 4.2), 1.0, [.05, 1.3, -1.0]), ((-.4, 3.6), 1.15, [.05, 1.3, -1.0]), (50, 47), sfx=[(0, 'ai_suasana_dlaga', .6), (.3, 'ai_burung_terbang', .5)], isi=isiF(), potong=0)
ambil(30, BUKIT, fajar, 'darsa', 'cu', 'pagi', isiF(), {'darsa': [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0, 'mata': .6}], [1.2, 'tegak', 'lembut', {'senyum': -1.1, 'alis': 0}]]}, t0=m1, t1=m2)
d = END(30) - m2; ak = [A(BUKIT, 'ayah', -.3, -1.8, 0, [[0, '~jalan_santai', 4]], pindah=[[0, 0], [d, 1.1 * d, 'lurus']]), A(BUKIT, 'ibu', .5, -2.1, 0, [[0, '~jalan_santai', 4]], pindah=[[0, 0], [d, 1.1 * d, 'lurus']]), A(BUKIT, 'kai', -1.0, -2.5, 0, [[0, '~jalan_santai', 4]], pindah=[[0, 0], [d, 1.1 * d, 'lurus']]), A(BUKIT, 'kakak', 1.1, -2.8, 0, [[0, '~jalan_santai', 4]], angin=-22, pindah=[[0, 0], [d, 1.1 * d, 'lurus']])]
shotD(m2, END(30), 'keluarga_datang', 'pagi', ak, BUKIT, ((.2, 4.2), .6, [0, 1.2, -1.6]), ((.1, 5.2), .75, [0, 1.25, -.6]), (52, 50), isi=isiF())
ambil(31, BUKIT, fajar, 'ayah', 'med', 'pagi', isiF(), {'ayah': [[0, 'tegak', 'lembut', S_], [.3, '~ulur_tangan']], 'darsa': [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0}]]})
ambil(32, BUKIT, fajar, 'ibu', 'cu', 'pagi', isiF(), {'ibu': [[0, 'anggun', 'lembut', S_], [.6, 'belai', 'lembut', S_]]})
m1, m2 = T(33) + 1.8, T(33) + 4.3
ambil(33, BUKIT, fajar, 'darsa', 'med', 'pagi', isiF(), {'darsa': [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0}], [.5, 'tahanDiri', 'lembut', {'senyum': -1.1, 'alis': 0, 'mulut': .3}]]}, t1=m1)
ambil(33, BUKIT, fajar, 'kai', 'cu', 'pagi', isiF(), {'kai': [[0, 'dengar'], [1.2, 'tegak', 'lembut', {'mata': 1.15, 'alis': .8}]]}, t0=m1, t1=m2, sfx=[(1.2, 'ai_bisik_fitnah', .5)])
shotD(m2, END(33), 'buka_buku', 'pagi', buka()[-1:] if buka()[-1]['nama'] == 'kai' else [a for a in buka() if a['nama'] == 'kai'], BUKIT, ((.35, 2.1), 1.5, [-.3, 1.1, .2]), ((.1, 1.65), 1.55, [-.33, 1.08, .25]), (38, 32), sfx=[(.1, 'ai_buka_buku', 1)], isi=isiF())
ambil(34, BUKIT, buka, 'kakak', 'dutch', 'pagi', isiF(), {'kakak': [[0, 'kaget', 'cepat']]}, sfx=[(0, 'ai_hentak_judul', .9)], goyang=.3)
# ===== H. SOSOK =====
m1, m2 = T(35) + 2.9, T(35) + 4.9
shotD(T(35) - .1, m1, 'sosok_bukit', 'malam', [sos()], P, ((.7, 4.2), .3, [0, 1.35, 0]), ((.35, 3.0), .5, [.05, 1.35, 0]), (46, 42), sfx=[(0, 'ai_angin', .6), (.3, 'ai_jubah_kibas', .7), (.2, 'ai_naik_tegang', .7)], isi=isiH(kertas(.10, 1.06, .42, .82)), potong=0)
shotD(m1, m2, 'kertas_sobekan', 'malam', [sos()], P, ((.45, 1.75), 1.35, [.12, 1.16, .42]), ((.3, 1.4), 1.3, [.12, 1.17, .42]), (34, 30), sfx=[(.2, 'ai_buka_buku', .7)], isi=isiH(kertas(.10, 1.06, .42, .82)))
shotD(m2, DURASI, 'sosok_akhir', 'malam', [sos(8)], P, ((-.2, 2.6), .55, [.04, 1.42, 0]), ((-.1, 2.1), .7, [.04, 1.46, 0]), (40, 34), (4, 0), sfx=[(.9, 'ai_hentak_judul', 1), (1.2, 'ai_guntur_jauh', .9)], kilatan=[[1.1, .4, 1.1]], isi=isiH(kertas(.10, 1.06, .42, .82)))
