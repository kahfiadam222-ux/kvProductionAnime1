# 01 — Combat Choreography & 3D Action Design (All Combat Styles)

This module defines the physical biomechanics, frame counts, spatial blocking, and combo grammar for **all four combat disciplines**:
1. **Close-Quarters Martial Arts (Hand-to-Hand / Silat / MMA / Anime Brawling)**
2. **Elemental-Infused Melee (Fire Fists, Lightning Strikes, Shadow Claws, Energy Chains)**
3. **Weapon Combat (Swords, Katanas, Daggers/Keris, Staffs/Spears + Elemental Slashes)**
4. **Mid-to-Long-Range Magic & Elemental Duels (Beams, Lightning Barrages, Summons, Shields)**

---

## 1. The Universal 3-Phase Action Law

Never animate or prompt a strike as a single Pose A -> Pose B interpolation. Every attack, block, dodge, or spell cast **must** divide into three distinct phases:

| Phase | Biomechanical Purpose | Body & Rig Checklist | Typical Duration (24fps / 30fps) |
| :--- | :--- | :--- | :--- |
| **1. Anticipation (Wind-Up)** | Stores kinetic energy and telegraphs intent to the viewer's eye | Drop center of gravity (`pelvis_y -0.08m to -0.18m`), coil torso away from strike (`spine_yaw -25° to -45°`), draw striking limb/weapon back, ignite elemental pre-glow | Light: `3–4f` / `4–5f`<br>Heavy: `7–12f` / `9–15f`<br>Ultimate: `14–22f` / `18–28f` |
| **2. Apex (Action & Contact)** | Releases stored energy in a violent, non-linear snap | Full hip-to-shoulder whip (`spine_yaw +35° to +60°`), full arm/leg/blade extension, **`2–5f` Hit-Stop freeze at exact point of impact**, target enters immediate shock pose | Travel: `2–3f` / `2–4f`<br>Hit-Stop: `2–5f` / `3–6f` |
| **3. Recovery & Recoil** | Conveys physical weight, momentum, and aftermath | Attacker settles weight onto front foot; cape/coat/hair whips forward past torso (`2–4f` phase lag); defender slides back, staggers, or launches airborne | Light: `5–7f` / `6–9f`<br>Heavy: `10–16f` / `12–20f` |

---

## 2. Archetype 1 & 2: Close-Quarters Martial Arts + Elemental Melee
*(Reference Benchmark: Magna vs. Dante Close-Quarters Brawl)*

### Core Maneuver Library
1. **Floor-Skimming Gap-Closing Dash**
   - Torso pitched forward `45°–60°`, head up with eyes locked onto target.
   - Push-off foot cracks stone/dirt and leaves a **blazing ground trail** (fire streak, electric scorch, or dust burst).
   - Never slide the character upright like a chess piece; drive `pelvis_y` in a low sinusoidal stride.
2. **Duck / Slip Inside Reach (`Weave Entry`)**
   - Defender drops knees rapidly beneath an incoming wide hook or horizontal slash (clearance `< 0.15m` below enemy arm/blade), simultaneously stepping **forward into the opponent's chest pocket**.
3. **Rising Elemental Uppercut / Sweeping Hook**
   - Launch from crouched weave: rear heel pivots `90°`, hips drive upward, fist coated in fire/lightning arcs vertically from waist through enemy chin/chest, lifting target `0.2m–0.6m` off the ground.
4. **Back-to-Back Pivot Counter**
   - After passing each other at high velocity, attacker snaps head over shoulder first (`eye-line leads by 3 frames`), then whips a spinning backfist, elbow, or reverse kick before the opponent finishes turning.
5. **Crossed-Arm X-Guard (`Heavy Impact Absorption`)**
   - Forearms cross tightly in front of brow/nose (`elbows tucked to ribs`, knees bent `35°`), glowing elemental fist or talisman visible near temples, feet skidding backward `0.5m–2.0m` carving dual dust/ember trenches into the floor.
6. **Tethered Brawl (`Soul-Chain / Lightning-Link Mechanic`)**
   - Connect fighters via an energy chain, shadow tendril, or grapple line. Use the tether to yank a retreating opponent back into a devastating counter-punch or create a taut glowing S-curve across the frame.

### Rhythm Pattern: The 3-1-Reset Rule
Avoid endless machine-gun punching at constant tempo. Group exchanges as:
- **Beat 1–2–3 (Rapid Flurry)**: Jab -> Slip-Counter -> Body Hook (`0.35s–0.5s` total)
- **Beat 4 (Heavy Punctuation)**: Overhead Slam / Fiery Uppercut + `4-frame` Hit-Stop + Knockback (`0.6s–0.9s`)
- **Micro-Reset (`0.4s–0.8s`)**: Heavy breathing, stance reset, glaring eye-lock, or environmental dust settling before the next escalation.

---

## 3. Archetype 3: Bladed & Polearm Weapon Choreography
*(Katana, Sword, Keris, Dual Blades, Staff/Spear + Elemental Arcs)*

1. **Blade Readability & Arc Geometry**
   - A fast 3D blade disappears in 2 frames without an **arc trail**. Always pair high-speed slashes with a curved **crescent smear mesh / elemental slash ribbon** tracing the tip's last `3–5` frames.
   - Alternate slash planes across cuts: `Diagonal High-to-Low (kesa-giri)` -> `Horizontal Parry` -> `Low-to-High Rising Cleave` -> `Linear Piercing Thrust`.
2. **Blade Bind / Clash Lock (`Tsub迫riai`)**
   - Weapons lock edge-to-edge at center-frame for `12–24 frames`.
   - Micro-vibrate both weapons (`±1.5°` high-frequency jitter), emit continuous metallic sparks + dynamic point-light flicker between the two faces, and push Tight Close-Ups / OTS angles on gritted teeth.
3. **Deflection & Disarm Mechanics**
   - **Hard Block**: Absorbs force perpendicularly; defender's knees buckle and boots skid.
   - **Sliding Parry**: Angles blade `30°–45°` to redirect enemy thrust past the shoulder, opening an immediate close-range pommel strike, kick, or elemental palm blast.

---

## 4. Archetype 4: Mid-to-Long-Range Magic & Elemental Duels
*(Lightning Bolts, Fire Pillars, Shadow Monsters, Energy Beams, Defensive Barriers)*

Never stage magic combat as two static 3D statues standing upright waving their hands in a stationary medium shot:

1. **Physical Casting Weight**
   - Casting high-tier magic requires **full-body athleticism**: plant a wide stance, claw fingers into the air/ground, lean against recoil wind, and whip robes/capes violently backward from the spell's shockwave.
2. **Projectile Travel & Spatial Bridging**
   - Never hold one static wide shot showing caster + projectile + target all tiny on screen.
   - **3-Shot Projectile Sequence**:
     - *Shot A (Tight CU / Low-Angle)*: Caster's hand/eyes ignite and release the bolt directly past/near camera (`whip-pan` follows projectile).
     - *Shot B (Tracking Close Shot)*: Camera races alongside the crackling lightning/fireball chewing up tiles and illuminating pillars along its path (`0.4s–0.7s`).
     - *Shot C (OTS / Low-Angle Impact)*: Projectile slams into defender's elemental barrier or X-guard with blinding flash, shockwave ring, and shattering floor debris.
3. **Scale Contrast vs. Giant/Shadow Entities**
   - When a human-sized protagonist (like Kai) faces a towering smoke/shadow monster:
     - Frame from **behind and below Kai (`Low-Angle OTS`)** so the monster towers across the upper 70% of the frame while Kai's glowing stance anchors the lower-middle foreground.
     - Use verticality: wall-runs, falling rubble stepping-stones, and aerial plunging strikes down toward the entity's glowing eyes.

---

## 5. Action-Reaction & Environmental Destruction Checklist

- **Poise & Mass Consistency**: Small fighters move rapidly with agile dodges and skidding recoveries; heavy/boss fighters move with slower wind-ups that crack the floor on every step.
- **Environmental Feedback**: Every heavy hit must disturb the world—cracked floor tiles, floating stone fragments, extinguished/flaring torches, swaying market awnings, or rippling water puddles.
