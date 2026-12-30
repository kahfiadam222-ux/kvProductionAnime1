# 04 — Combat VFX, Interactive Lighting, & 4-Layer SFX Engineering

Visual and audio effects must be **physically coupled** to the world lighting and character bodies—never pasted on top as disconnected overlays.

---

## 1. Six Essential Combat VFX Systems

### 1. Ground Elemental & Dust Trails (`floor_dash_trail`)
- Every high-speed sprint, skid, or knockback slide must interact with the ground plane:
  - **Fire/Magma Melee**: Blazing orange-gold scorch ribbon (`#FF5A00 -> #FFD060`) + rising ember particles trailing `0.8m–2.5m` behind feet.
  - **Lightning/Speed**: Jagged cyan-white arcs (`#58F3FF -> #FFFFFF`) snapping between cobblestones and ankles.
  - **Unarmed / Weapon Footwork**: Directional dust plumes (`kepulan` / `semburan`) kicking *opposite* to push-off vector, plus twin heel-skid trenches during X-guard blocks.

### 2. Impact Frames (`impact_frames` — `1 to 2 frames MAX`)
- On heavy strikes (`power >= 1.0`, uppercuts, blade crits, lightning slams):
  - **Frame 0 of Contact**: High-contrast **ink stencil black-and-white** silhouette + radial impact spikes centered on the exact collision coordinates `(hit_x, hit_y)`.
  - **Frame 1 of Contact** *(for ultimate finishers `power >= 1.25`)*: **Inverted chromatic flash** (white/gold/crimson or cyan) before restoring full color on Frame 2.
  - **Epilepsy & Pacing Guardrail**: Never exceed **3 full-screen flashes per second** or **2–3 impact-frame moments per minute**.

### 3. Dynamic Point & Rim Light Coupling (`interactive_elemental_light`)
- Whenever fire, lightning, blade sparks, or magic runes appear, inject a synchronized light source onto nearby characters and wet/stone floors:
  - **Fire**: `#FF6E1A`, flicker `11Hz + 17Hz` sine mix, warm rim highlight along jaw, glasses rim, hair tips, and cloak folds.
  - **Lightning**: `#7CEEFF`, sharp exponential decay (`exp(-t * 14)`), hard electric rim shadow across torso and surrounding towers.
  - **Shadow/Darkness**: Deep violet-black aura (`#0B0714`) with contrasting bright rim edge (`#8A7CFF` or ember-orange slit eyes) so dark silhouettes remain readable against night skies.

### 4. Specular Eye & Blade Glints (`eye_blade_glint`)
- Place a `4–8 frame` expanding horizontal anamorphic flare across:
  - Fighter's pupil or glasses lens right before launching a counterattack.
  - Sword/keris tip at the apex of an unsheathe (`iai`) or parry lock.

### 5. Floating Shattered Debris & Foreground Particles (`debris_parallax`)
- Heavy slams (`gelegar`) crack floor tiles radially and eject `8–20` stone/wood fragments upward.
- Pass `2–4` out-of-focus embers, sparks, or rock chips close to the virtual lens (`foreground layer`) to amplify 3D depth on mobile screens.

### 6. Shockwave Distortion & Background Spotlight (`kejut` & `sorot`)
- **Radial Air-Refraction Ring (`kejut`)**: Expands from contact point over `0.30s–0.45s`, warping background pillars slightly.
- **Climax Background Color Wash (`sorot`)**: Floods the background behind full-color characters into saturated crimson/amber/cyan with speed lines for `0.22s–0.35s` on the decisive blow of a duel.

---

## 2. The 4-Layer Combat SFX Formula

Mobile phone speakers roll off frequencies below `150 Hz`. A punch or explosion built only from low bass sounds weak on phones. Every major action hit must combine **four frequency/timing layers**:

| Layer | Timing Relative to Contact (`t = 0 ms`) | Frequency Band | Sonic Ingredients | Native `kartun-kisah` SFX Keys |
| :--- | :--- | :--- | :--- | :--- |
| **1. Pre-Impact (Anticipation)** | `-220 ms` to `-15 ms` | `400 Hz – 6 kHz` | Cloth snap, boot scrape on stone, sharp breath inhale, elemental charge hum, pitched weapon/fist whoosh | `kibas`, `gesekan`, `langkah`, `tapak`, `hisap`, `wus`, `desing`, `desing_berat`, `tarik` |
| **2. Transient Snap (Crack)** | `0 ms` to `+25 ms` | **`900 Hz – 8 kHz`** *(critical for phone speakers!)* | Crisp bone/leather crack, sword metallic clang, whip snap, electric spark crackle | `tonjok`, `bilah`, `sabet`, `denting`, `kilatan`, `setrum`, `kaca` |
| **3. Body & Sub-Bass Weight** | `+5 ms` to `+160 ms` | `55 Hz – 600 Hz` | Chest thud, low drum/808 sub-drop, thunder core, boulder smash | `hantam`, `hantam_berat`, `dentam`, `ledak`, `gelegar`, `guntur` |
| **4. Aftermath Tail & Micro-Silence** | `-280 ms` pre-silence & `+120 ms` to `+900 ms` tail | Full spectrum, `-12 dB` decay | Crushed gravel scatter, body slide, room echo, heavy exhale | `tanah_retak`, `batu`, `mendarat`, `duk`, `gemuruh`, `api`, `desis` |

---

## 3. Micro-Silence & Voiceover Sidechain Mixing

1. **The Pre-Climax Vacuum (`Micro-Silence`)**:
   - Right before the episode's biggest strike or thunderbolt (`200 ms – 350 ms` window), duck background music and ambient wind by `-18 dB to -24 dB` (leave only a faint heartbeat, breath, or blade ring). When Layer 2 + Layer 3 slam back in at `0 dB`, perceived impact doubles without clipping.
2. **Voiceover Narration Protection**:
   - Keep narration crystal clear at `-14 LUFS` center.
   - During active voiceover lines: set `musikDb: -19 to -21`, `sfxDb: -5 to -6`, and `mantap: 0.8` (transient ducking).
   - During pure combat gaps between sentences: let `sfxDb` rise to `-1 to -2` and `mantap: 1.0`.
