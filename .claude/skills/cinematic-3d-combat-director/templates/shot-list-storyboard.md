# Shot-by-Shot Cinematic Blueprint Template

Fill out this blueprint **before** writing episode JSON (`episode.json`), Three.js/Blender code, or AI video prompts, then verify all 8 Anti-Drone Validation Gate checks pass.

---

## Episode Metadata
- **Title / Episode**: `[e.g., Kai dari Dlaga — Malam Pengepungan Obor]`
- **Aspect Ratio**: `[9:16 (1080x1920) | 16:9 (1920x1080) | 4:3 (1440x1080) | 1:1 (1080x1080)]`
- **Master FPS & Shutter**: `[24 fps + 180° Motion Blur (kaburGerak: 1) | 30 fps]`
- **Combat Disciplines Used**: `[Hand-to-Hand | Elemental Melee | Bladed/Staff Weapon | Mid-Long Magic]`
- **Aerial / Top-Down Quota Check**: `[0 or max 1 opening shot <= 2.0s (<= 8% total runtime)]`

---

## Shot Matrix Table

| # | Time (`t0–t1`) | Engine Mode (`lakon+bidik` / `sinema` / `low-3d-world`) | Camera Rig & Lens (`ECU/CU/OTS/Low/Dutch`) | 3-Phase Choreography (`Wind-up -> Hit -> Recoil`) | 3D Expression & Eye-Line (`alis/mata/mulut/toleh`) | Speed-Ramp & Hit-Stop (`laju / henti`) | VFX & Dynamic Light + 4-Layer SFX | Outgoing Transition (`whip-pan / flash / action-cut / wipe + J/L-cut`) |
| :- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | `0.0s–1.8s` | `low-3d-world` *(ONLY allowed aerial if needed)* | High-to-Ground Dive (`atas: 14m -> 0.45m`, `fov: 54->42`) | Encirclement torches march; Kai steps forward planting rear boot | `jenisMata: tajam`, `alis: +0.4`, chin tucks `-0.08`, glasses glint | `1.0x -> 1.8x` camera dive (`easeInExpo`) | Torch orange point-lights on stone; Layer 1 march + wind rumble J-cut | **Elemental Torch Flash Wipe** (`2f` orange flare + `wus` J-cut) |
| 02 | `1.8s–3.3s` | `sinema + bidik` | `ground_low_track` (`ke: kaki->badan`, `lebar: 2.3`, `miring: +0.08`) | Kai launches diagonal sprint leaving dust/ember trail; slips under spear | `alis: +0.9`, `mata: 1.15`, `mulut: 0.6` gritted teeth, `toleh` locked | `2.4x` snap launch -> `0.32x` micro-slow under blade | Ground dust burst + blade spark rim light; `tapak` + `desing_berat` | **Whip-Pan Motion Blur** (`pakai: "cambuk"` right-to-left) |
| 03 | `3.3s–4.6s` | `sinema + bidik` | `ots_low_impact` (`ikut: kiri`, `ke: dada`, `lebar: [1.8, 1.4]`) | Rising counter elbow + tornado kick (`dollyoChagi -> dolkeChagi`) | `mulut: 1.0` battle shout; enemy `mata: 0.2` flinch | **`4-frame` Hit-Stop** + `0.30x` spin apex -> `1.6x` knockback | `1f` ink impact flash + radial `kejut` + `sorot` amber; `250ms` micro-silence -> `tonjok + hantam_berat` | **Double-Beat Cut-on-Action** (`potong: 1` into ECU) |

---

## Pre-Flight Validation Checklist
- [ ] Aerial / top-down shots `<= 1` (`<= 8%` duration) and **0** crane-ups to bird's-eye on emotional/combat endings.
- [ ] Every consecutive shot pair changes both **shot scale** and **camera elevation/angle (`>= 30°`)**.
- [ ] Primary faces and contact points sit in the **vertical sweet-spot (`38%–74%` for 9:16)** above subtitles.
- [ ] Zero unmotivated straight cuts across time/location shifts.
- [ ] Every shot defines facial parameters, interactive elemental lighting, 4-layer SFX, and non-linear velocity.
