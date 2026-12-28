# 02 — Camera Angles, Multi-Aspect Framing (9:16 / 16:9 / 4:3 / 1:1), & Anti-Drone Protocol

This module cures **"Full Drone / Top-Down Shot Syndrome"** across all video aspect ratios while providing exact 3D camera coordinates (`height`, `distance`, `pitch`, `yaw`, `roll`, `fov`) and prompt keywords.

---

## 1. Why Top-Down / Drone Shots Ruin Stylized 3D Storytelling & Combat

In stylized 3D animation (especially characters with oversized hair geometry, hats, or cloaks):
1. **Top-down pitch (`< -45°`) hides facial acting**: Viewers only see hair crowns/conical hats; eyes, glasses reflections, and mouth expressions vanish completely.
2. **Flattens kinetic vectors**: Vertical jumps, rising uppercuts, and forward punches collapse into tiny 2D dots moving slowly across floor textures.
3. **Kills emotional intimacy**: Craning upward into a steep bird's-eye shot at the end of a dramatic beat pulls the audience *away* from the character's heartbreak or resolve right when intimacy matters most.

### Strict Anti-Drone Rules
- **Quota**: At most **1 aerial/bird's-eye shot per video** (`<= 2.0 seconds` and `<= 8%` of total runtime), permitted **only** as an opening world-geography establishment shot.
- **Combat Ban**: **0% drone/bird's-eye shots** once physical or elemental combat engages (an elevated `high-angle 30°–40°` arena-tether wide shot for `<= 1.2s` at fight start is the absolute ceiling, immediately dropping to ground/eye level on Shot 2).
- **Emotional Climax Ban**: Never crane up to top-down on the final word of a dramatic scene. Instead, **push in slowly to a Tight Close-Up (CU)** or **hold an Eye-Level Over-the-Shoulder (OTS)** with rack focus.

---

## 2. Multi-Aspect Framing & Safe-Zone Profiles (All Ratios Supported)

Adapt camera FOV, subject distance, and vertical target offset to the output aspect ratio:

| Aspect Ratio | Primary Use Case | Vertical Focal Sweet-Spot | Subtitle / UI Safe Zone | Camera Framing Adjustment |
| :--- | :--- | :--- | :--- | :--- |
| **9:16 Vertical** (`1080×1920`) | Reels, TikTok, Shorts | **38% – 74%** from bottom | **Bottom 0%–24%** (Subtitles + CTA) & **Right 12%** (Platform icons) | Stack action **depth-wise (Z-axis)** & **vertically (Y-axis)** using Low-Angle OTS, foreground fists, and rising flames/lightning. Increase vertical FOV or step back `+15%` only for Full Shots. |
| **16:9 Horizontal** (`1920×1080` / `4K`) | YouTube Cinematic, Widescreen | **35% – 70%** from bottom | **Bottom 0%–14%** (Subtitles) | Stage opponents along **horizontal diagonals** (rule-of-thirds left vs. right) with environmental foreground pillars/sparks framing edges. |
| **4:3 Classic Anime/AMV** (`1440×1080`) | Anime Fight Edits, Retro/AMV | **35% – 72%** from bottom | **Bottom 0%–15%** | Tight, punchy central framing; ideal for aggressive whip-pans, oversized foreground fists, and full-body leaping arcs. |
| **1:1 Square** (`1080×1080`) | Feed Carousels / Cross-post | **36% – 72%** from bottom | **Bottom 0%–18%** | Center-weighted compositions and tight OTS / medium-close exchanges. |

---

## 3. The 8 Mandatory Dynamic Camera Rigs (3D Math + Prompt Specs)

Assume `char_height = 1.60m` (adjust proportionally for chibi/tall rigs; `eye_y ≈ 0.88 * char_height`, `chest_y ≈ 0.70 * char_height`, `ankle_y ≈ 0.10 * char_height`).

### Rig 1: Ground-Level Low-Angle Dash Track (`ground_low_track`)
- **When to use**: Gap-closing sprints, flame/lightning floor trails, heroic leaps toward enemy.
- **3D Parameters**: `cam_y = 0.15m–0.35m`, `dist = 1.1m–1.8m`, `pitch = +16° to +28°` (looking UP), `roll = ±4°`, `vFOV = 55°–65°` (~22mm wide lens).
- **Motion**: Camera tracks backward ahead of runner (`lead tracking`) or sweeps alongside ankle-level embers.
- **Prompt Phrase**: `"ultra-low ground-level tracking camera skimming cracked stone floor, 22mm wide lens tilting up +22° as fighter sprints toward lens trailing blazing embers"`

### Rig 2: Tight Close-Up Foreground Fist Wind-Up (`cu_fist_windup`)
- **When to use**: Pre-strike grit, emotional defiance, charging elemental knuckles/weapon.
- **3D Parameters**: `cam_y = eye_y - 0.08m`, `dist = 0.65m–0.95m`, `pitch = +5° to +12°`, `vFOV = 36°–44°` (~45mm). Position glowing fist/weapon hilt `0.30m` from lens in lower-left/right foreground.
- **Prompt Phrase**: `"tight close-up on fighter's determined face, gritted teeth, glowing fiery fist rising sharp in lower foreground, shallow depth of field"`

### Rig 3: Extreme Close-Up Eye-Glint Lock (`ecu_eye_glint`)
- **When to use**: Split-second realization, dodge reflex, ultimate power activation (`0.6s–1.2s`).
- **3D Parameters**: `cam_y = eye_y`, `dist = 0.32m–0.50m`, `pitch = 0°`, `vFOV = 24°–30°` (~85mm telephoto).
- **Lighting Cue**: Add horizontal anamorphic golden/cyan specular flare across pupils or glasses.
- **Prompt Phrase**: `"85mm extreme close-up on eyes behind round glasses, fiery orange reflection and sharp horizontal lens-flare glint snapping across pupils"`

### Rig 4: Over-the-Shoulder Low-Angle Impact (`ots_low_impact`)
- **When to use**: **#1 best 9:16 fight shot**—uppercuts, hooks, sword slashes, and lightning blasts landing on target.
- **3D Parameters**: Behind attacker's non-striking shoulder (`offset_x = ±0.35m`, `cam_y = chest_y - 0.10m`, `dist_behind = 0.75m`), looking up `+10° to +22°` through the strike zone onto defender's face/chest (`vFOV = 42°–50°`).
- **Prompt Phrase**: `"low-angle over-the-shoulder shot from behind attacker's back looking up as blazing right hook crashes into opponent's jaw in a burst of sparks"`

### Rig 5: Close-Quarters Medium Two-Shot / Back-to-Back (`ms_two_shot_clash`)
- **When to use**: Rapid hand-to-hand exchanges, blade binds, weaving inside enemy guard, back-to-back counters.
- **3D Parameters**: `cam_y = chest_y`, `dist = 1.6m–2.4m`, `pitch = +4° to +10°`, `vFOV = 40°–48°`.
- **Prompt Phrase**: `"waist-up medium two-shot at chest height, fighter ducking under heavy swing and countering inside pocket, dramatic rim lighting"`

### Rig 6: Dutch-Angle Crisis / Heavy Recoil (`dutch_crisis_shake`)
- **When to use**: Taking heavy damage, overwhelming boss aura, sudden ambush, X-guard skidding backward.
- **3D Parameters**: `cam_y = chest_y - 0.20m`, `dist = 1.2m–2.0m`, `pitch = +12°`, **`roll = ±15° to ±25°`**, paired with high-frequency damped trauma shake on contact.
- **Prompt Phrase**: `"20-degree tilted Dutch angle medium-close shot with kinetic handheld impact shake as fighter throws up crossed-arm X-guard against lightning blast"`

### Rig 7: Mid-Air Floating Debris Hero Shot (`midair_debris_cu`)
- **When to use**: Slow-motion airborne apex, explosion shockwave, elemental awakening.
- **3D Parameters**: Orbit `25°–45°` arc around airborne character during `30%` slow-motion while shattered rock chunks drift past foreground (`cam_y = char_air_y - 0.25m`, `pitch = +14°`).
- **Prompt Phrase**: `"dynamic slow-motion low-angle medium close-up of airborne fighter framed by floating shattered stone blocks and roaring flames"`

### Rig 8: Eye-Level Intimate Emotional Two-Shot / Push-In (`intimate_eye_push`)
- **When to use**: Dialogue, quiet village moments, rejection/loss, calm before the night siege (**replaces top-down crane-outs!**).
- **3D Parameters**: `cam_y = eye_y`, `dist = 1.3m -> 0.85m` slow ease-out push-in, `pitch = 0° to +3°`, `vFOV = 30°–36°` (~65–85mm), strong background bokeh (`f/1.8`).

---

## 4. Shot Progression Rules & 180-Degree Continuity

1. **The 30-Degree & Scale-Jump Rule**: Every cut between two angles on the same subject **must** change camera angle by `>= 30°` **and** jump at least one shot-size step (e.g., `Full Shot` -> `Tight CU`, or `OTS Medium` -> `ECU Eye Glint`) to prevent awkward jump cuts.
2. **180-Degree Line of Action**: Draw an imaginary line connecting Fighter A and Fighter B. Keep all cameras on **one side** of this line so Fighter A stays consistently on one side of the frame and Fighter B on the other. To flip sides legally, show the camera physically arcing across the line during a continuous slow-mo or back-to-back pivot shot.
3. **Full-Body Footwork Visibility**: Whenever a kick, dash launch, or acrobatics move is the star of the beat, pull briefly (`0.8s–1.4s`) to a **Low-Angle Full Shot (head-to-toe inside the 25%–85% vertical band)** so feet touching ground are 100% visible, then snap back into CU/OTS on impact.
