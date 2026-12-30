#!/usr/bin/env node
/**
 * Pemeriksa Sinematografi, Variasi Kamera Anti-Drone, Transisi, Ekspresi, SFX, & Speed-Ramp
 * Pemakaian:
 *   node skill/kartun-kisah/scripts/periksa_sinema.mjs <berkas_episode.json> [--ketat]
 */

import fs from 'fs';
import path from 'path';

const args = process.argv.slice(2);
const ketat = args.includes('--ketat');
const files = args.filter((a) => !a.startsWith('--'));

if (!files.length) {
  console.log('Pemakaian: node skill/kartun-kisah/scripts/periksa_sinema.mjs <episode.json> [--ketat]');
  process.exit(1);
}

function tinggiKunciDrone(k) {
  if (typeof k.atas === 'number') return k.atas;
  if (Array.isArray(k.putar) && typeof k.putar[2] === 'number') return k.putar[2];
  if (Array.isArray(k.p) && typeof k.p[1] === 'number') return k.p[1];
  return 1.5;
}

function kategoriSkalaSinema(lebar, rasioLebar = 1) {
  const l = lebar / rasioLebar;
  if (l <= 0.85) return 'ECU_MATA';
  if (l <= 1.50) return 'CU_WAJAH';
  if (l <= 2.75) return 'MS_AKSI';
  return 'WS_DUEL';
}

function kategoriDrone(kunci) {
  if (!kunci.length) return 'DRONE_SEDANG';
  const maxAtas = Math.max(...kunci.map(tinggiKunciDrone));
  const minAtas = Math.min(...kunci.map(tinggiKunciDrone));
  if (maxAtas > 4.0 && minAtas > 3.2) return 'DRONE_UDARA_TINGGI';
  if (maxAtas > 4.0 && tinggiKunciDrone(kunci[kunci.length - 1]) <= 2.2) return 'DRONE_TUKIK_MASUK';
  if (minAtas <= 0.55) return 'DUNIA3D_RENDAH_TANAH';
  return 'DUNIA3D_MATA_DEKAT';
}

let gagalTotal = 0;

for (const berkas of files) {
  const abs = path.resolve(berkas);
  const ep = JSON.parse(fs.readFileSync(abs, 'utf8'));
  const adegan = ep.adegan || [];
  const W = ep.lebar || 1080;
  const H = ep.tinggi || 1920;
  const rasioSkala = W > H ? W / 1080 : 1;
  const fps = ep.fps || 24;

  const peringatan = [];
  const saran = [];

  let jmlDrone = 0;
  let jmlDroneTinggi = 0;
  let jmlCraneUpAkhir = 0;
  let jmlSinemaStudio = 0;
  let jmlLakon = 0;
  let jmlBidik = 0;
  let jmlPotong = 0;
  let jmlCambuk = 0;
  let jmlKilasanTransisi = 0;
  let jmlCetak = 0;
  let jmlSpeedRamp = 0;
  let jmlEkspresi = 0;
  let jmlSfx = 0;

  const jejakKategori = [];

  adegan.forEach((s, idx) => {
    if (s.potong) jmlPotong++;
    if (s.cetak) jmlCetak++;
    if (s.kilasan?.length || s.sorot?.length || s.impak) jmlKilasanTransisi++;
    if (s.sfx?.length || s.duel || s.klip) jmlSfx += (s.sfx?.length || 1);

    if (s.drone) {
      jmlDrone++;
      const kunci = s.drone.kamera?.kunci || [];
      const kat = kategoriDrone(kunci);
      jejakKategori.push(kat);

      const maxAtas = kunci.length ? Math.max(...kunci.map(tinggiKunciDrone)) : 1.5;
      const awalAtas = kunci.length ? tinggiKunciDrone(kunci[0]) : 1.5;
      const akhirAtas = kunci.length ? tinggiKunciDrone(kunci[kunci.length - 1]) : 1.5;

      if (maxAtas > 4.0 && akhirAtas > 3.2) {
        jmlDroneTinggi++;
      }
      if (kunci.length >= 2 && awalAtas <= 2.2 && akhirAtas >= 4.0) {
        jmlCraneUpAkhir++;
        peringatan.push(
          `Adegan #${idx + 1} (${s.drone.nama || 'drone'}): Kamera naik/crane-up ke atas kepala (${awalAtas}m -> ${akhirAtas}m). Ganti dengan dorong dekat setinggi mata atau OTS.`
        );
      }
      if (s.drone.kilatan?.length) jmlKilasanTransisi++;
      for (const a of s.drone.aktor || []) {
        if (!a.pindah && !a.jalur && ((a.laku || []).some((l) => /^~(jalan|lari)/.test(l[1])) || ['jalan', 'pikul', 'panggul', 'gerobak', 'lari'].includes(a.kerja) && !a.laku))
          peringatan.push(`Adegan #${idx + 1} (${s.drone.nama || 'drone'}): ${a.nama || a.tokoh || 'tokoh'} berjalan/berlari di tempat. Beri 'pindah' atau 'jalur', atau ganti dengan gerakan diam.`);
        if (a.toleh !== undefined || JSON.stringify(a.laku || []).match(/alis|mata|mulut|kaget|sinis|riang|lesu/)) {
          jmlEkspresi++;
        }
      }
    } else {
      jmlSinemaStudio++;
      if (s.lakon) {
        jmlLakon++;
        if (s.lakon.lambat?.length || s.lakon.henti?.length) jmlSpeedRamp++;
      }
      if (s.bidik?.length) {
        jmlBidik++;
        for (const b of s.bidik) {
          if (b.pakai === 'cambuk') jmlCambuk++;
          const lb = Array.isArray(b.lebar) ? b.lebar[0] : (b.lebar ?? 3.6);
          jejakKategori.push(`BIDIK_${(b.ke || 'badan').toUpperCase()}_${kategoriSkalaSinema(lb, rasioSkala)}`);
        }
      } else if (s.kamera?.length) {
        const lb = s.kamera[0].lebar ?? 4.0;
        jejakKategori.push(kategoriSkalaSinema(lb, rasioSkala));
      } else if (s.duel) {
        jejakKategori.push('DUEL_FLUIDA');
        jmlSpeedRamp++;
      } else {
        jejakKategori.push('SINEMA_UMUM');
      }

      for (const tk of s.tokoh || []) {
        if (tk.toleh !== undefined || JSON.stringify(tk.kunci || []).match(/alis|mata|mulut/)) {
          jmlEkspresi++;
        }
      }
    }
  });

  // 1. Cek Kuota Anti-Drone
  const porsiDroneTinggi = adegan.length ? jmlDroneTinggi / adegan.length : 0;
  if (jmlDrone === adegan.length && adegan.length > 3) {
    peringatan.push(
      `100% adegan (${jmlDrone}/${adegan.length}) memakai mode 'drone' tanpa adegan studio 'sinema' (lakon/bidik/klip/duel). Campurkan bidikan dekat sinema agar pertarungan & ekspresi maksimal.`
    );
  }
  if (porsiDroneTinggi > 0.12 || jmlDroneTinggi > 2) {
    peringatan.push(
      `Kuota Anti-Drone terlampaui: ${jmlDroneTinggi} adegan (${(porsiDroneTinggi * 100).toFixed(1)}%) terbang tinggi di atas 4m (batas maksimal <= 2 adegan atau <= 10%).`
    );
  }

  // 2. Cek Pengulangan Skala/Sudut Kamera Berturut-turut
  let ulangBeruntun = 0;
  for (let i = 2; i < jejakKategori.length; i++) {
    if (jejakKategori[i] === jejakKategori[i - 1] && jejakKategori[i - 1] === jejakKategori[i - 2]) {
      ulangBeruntun++;
    }
  }
  if (ulangBeruntun > 0) {
    saran.push(
      `Terdapat ${ulangBeruntun} rangkaian >=3 bidikan berurutan dengan kategori kamera yang sama. Variasikan ECU mata, CU kepalan, OTS bahu, dan sudut rendah tanah.`
    );
  }

  // 3. Cek FPS & Rana 180 Derajat (Motion Blur)
  if (!ep.kaburGerak) {
    peringatan.push(
      `kaburGerak bernilai ${ep.kaburGerak ?? 0} (mati). Nyalakan "kaburGerak": 1 agar gerakan cepat ${fps} fps memiliki kabur gerak rana 180° yang halus dan berbobot.`
    );
  }
  if (ep.duaan && jmlLakon > 0) {
    saran.push(`"duaan": 1 aktif pada episode berlaga; matikan agar koreografi cepat tidak terbaca patah-patah.`);
  }

  // 4. Cek Variasi Transisi
  const variasiTransisi = jmlPotong + jmlCambuk + jmlKilasanTransisi + jmlCetak;
  if (adegan.length > 3 && variasiTransisi === 0) {
    peringatan.push(
      `Transisi monoton: seluruh pergantian adegan hanya mengandalkan pudar silang (lebur: ${ep.lebur ?? 0}) tanpa potong aksi (potong: 1), whip-pan (pakai: "cambuk"), kilasan elemen, atau sapuan cetak.`
    );
  }

  // 5. Cek Audio 4-Layer & Ducking
  if (!ep.mantap) {
    saran.push(`Tambahkan "mantap": 1 (laga) atau "mantap": 0.8 (cerita VO) agar musik menyingkir sesaat pada tiap hantaman.`);
  }

  // 6. Cek Speed-Ramp pada Laga
  if (jmlLakon > 0 && jmlSpeedRamp === 0) {
    saran.push(`Adegan 'lakon' belum memakai 'lambat' (speed-ramp slow-mo) atau 'henti' (hit-stop) pada pukulan puncak.`);
  }

  const skor = Math.max(
    0,
    100 - peringatan.length * 18 - Math.min(20, saran.length * 5)
  );

  console.log(`\n=== AUDIT SINEMATOGRAFI & LAGA: ${path.basename(berkas)} ===`);
  console.log(`Rasio & FPS    : ${W}x${H} @ ${fps} fps | kaburGerak: ${ep.kaburGerak ? 'ON (180°)' : 'OFF'} | mantap: ${ep.mantap ?? 'OFF'}`);
  console.log(`Komposisi Mode : ${adegan.length} adegan (${jmlSinemaStudio} studio sinema [${jmlLakon} lakon, ${jmlBidik} bidik], ${jmlDrone} dunia-3D [${jmlDroneTinggi} udara tinggi >4m])`);
  console.log(`Transisi & Laga: potong=${jmlPotong}, cambuk=${jmlCambuk}, kilas/sorot/impak=${jmlKilasanTransisi}, cetak=${jmlCetak}, speed-ramp=${jmlSpeedRamp}, crane-up-akhir=${jmlCraneUpAkhir}`);
  console.log(`Skor Kualitas  : ${skor}/100`);

  if (peringatan.length) {
    console.log('\n[!] TEMUAN WAJIB DIPERBAIKI:');
    peringatan.forEach((p) => console.log(`  - ${p}`));
  }
  if (saran.length) {
    console.log('\n[*] SARAN PENINGKATAN:');
    saran.forEach((s) => console.log(`  - ${s}`));
  }
  if (!peringatan.length && !saran.length) {
    console.log('\n[OK] Lulus semua kriteria sinematografi laga, anti-drone, transisi, efek, & kecepatan!');
  }

  if (ketat && peringatan.length > 0) gagalTotal = 1;
}

process.exit(gagalTotal);
