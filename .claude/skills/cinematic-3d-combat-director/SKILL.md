---
name: cinematic-3d-combat-director
description: >
  Directs, choreographs, and codes dynamic 3D/2D/AI action and storytelling videos
  (optimized for 9:16 vertical Reels/Shorts/TikTok and 16:9 horizontal) with visceral
  close-quarters fight choreography, strict Anti-Drone/Anti-Top-Down camera variety,
  seamless whip-pan and elemental transitions, 3D facial/body micro-expressions,
  lighting-coupled VFX + 4-layer SFX, and non-linear speed-ramping, hit-stop, and FPS
  control. Activate whenever planning, storyboarding, prompting, coding, or rendering
  any video scene, episode, animation, camera path, fight sequence, or transition.
---

# Cinematic 3D Combat & Storytelling Video Director

Use this skill whenever creating, editing, storyboarding, prompting, or coding video scenes (Three.js, React Three Fiber, Remotion, Blender `bpy`, WebGL, or AI Video pipelines such as Veo, Kling, Sora, Runway, Seedance).

## Core Mission: Eliminate "Full Drone / Top-Down Shot Syndrome"

Never default to lazy high-altitude bird's-eye views, 90° top-down overhead cameras looking at the tops of characters' heads, continuous orbital drone circles, linear keyframe interpolation, expressionless 3D faces, or jarring straight cuts across scene changes. Every sequence must feel physically grounded, emotionally legible, and kinetically edited like a high-intensity anime/3D fight sequence.

---

## Mandatory 6-Stage Production Workflow

Follow these stages in order before writing scene code or final video prompts:

### Stage 1: Beat & Narration Mapping
1. Split the script/voiceover into discrete **1.2s – 3.5s action/story beats** (up to 4.5s only for slow dramatic close-ups).
2. Reserve the **bottom 20%–25% of 9:16 frames** exclusively for narration subtitles and watermarks. Frame faces, eyes, hands, and impact points in the **35%–75% vertical height zone**.

### Stage 2: Camera Shot Matrix (Strict Anti-Drone Protocol)
Consult [`references/02-camera-angles-9x16.md`](references/02-camera-angles-9x16.md) and assign a deliberate camera rig to every shot:
- **Hard Quota on Aerial / Top-Down (`pitch < -45°`)**: Maximum **1 shot per video** (`<= 2.0s` or `<= 8%` of total video duration), allowed **only** as an opening geography establishment shot.
- **Forbidden Ending Move**: Never crane up into a steep bird's-eye/top-down shot during or at the end of an emotional beat or fight exchange. End emotional beats on a **Tight Close-Up (CU)**, **Over-the-Shoulder (OTS)**, or **Low-Angle Hero Frame** with shallow depth-of-field.
- **Mandatory Shot Rotation**: Never repeat the same `shot_size + camera_height` across 2–3 consecutive shots. Rotate aggressively across:
  1. `Ground-Level Low-Angle Tracking` (ankle/knee height tilted `+15° to +28°` up during dashes/leaps)
  2. `Tight Close-Up (CU) Foreground Fist/Weapon Wind-Up`
  3. `Extreme Close-Up (ECU) Eye-Glint Lock`
  4. `Over-the-Shoulder (OTS) Low-Angle Impact` (stacks attacker foreground & defender background vertically in 9:16)
  5. `Medium Two-Shot Close-Quarters Brawl / Back-to-Back Counter`
  6. `Dutch Angle (±15°–25° Roll) + Impact Micro-Shake`
  7. `Mid-Air Floating Debris Close-Up`
- **180-Degree Axis Rule**: Maintain consistent screen-left / screen-right spatial geography between opponents unless the camera visibly tracks across the line in a continuous shot.

### Stage 3: 3-Phase Combat Choreography
Consult [`references/01-combat-choreography-3d.md`](references/01-combat-choreography-3d.md):
- Animate every strike, dodge, and cast with three distinct physical phases:
  1. **Anticipation (Wind-Up)**: Weight drop, knee bend, torso coil, shoulder pullback, elemental charge glow.
  2. **Apex (Contact / Release)**: Full limb extension, hip/shoulder snap, clear contact point, immediate target recoil.
  3. **Recovery & Secondary Motion**: Stance settle, knockback slide, cape/coat/hair follow-through inertia.
- Mix close-quarters maneuvers: **floor-skimming gap-closing dash**, **duck/slip inside reach**, **rising uppercut / sweeping hook**, **back-to-back pivot counter**, **crossed-arm X-guard**, and **tethered/elemental lines of action** (chains, lightning arcs, fire trails).

### Stage 4: Transition Engineering ("Supaya Transisi Pas")
Consult [`references/03-transitions-flow.md`](references/03-transitions-flow.md). Every cut must declare its transition mechanism:
- **Within fast combat**: Use **Whip-Pan Motion Blur** (matching exit and entry camera swipe vectors), **Cut-on-Action** (cutting 1–2 frames *after* impact from Medium/OTS to Tight CU reaction), or **Foreground Occlusion Wipe** (cape, smoke, pillar, or flying rock crossing the lens).
- **Across time/location shifts (e.g., peaceful day village -> dark night elemental ambush)**: Never use an unmotivated hard cut. Bridge via **Elemental Impact Flash** (1–3 frames of lightning/fire filling the lens), **Gaze-to-Motion Match Cut**, or **Audio J-Cut** (`0.25s–0.40s` thunder/fire/whoosh audio lead before the visual cut).

### Stage 5: Facial/Body Expressions, Lighting-Coupled VFX, & 4-Layer SFX
- **Expressions** ([`references/05-expressions-body-acting.md`](references/05-expressions-body-acting.md)): Lock eye-lines onto targets; animate furrowed brows, wide focused eyes or pain-squint flinches, eye/glasses specular glints, gritted-teeth fierce grins or battle-cry shouts, forward torso lean, and heavy breathing.
- **VFX & Dynamic Lighting** ([`references/04-vfx-and-4layer-sfx.md`](references/04-vfx-and-4layer-sfx.md)): Couple every fire/lightning/energy VFX to dynamic flickering point/rim lights on characters and floors. Include blazing floor dash trails, drifting foreground embers, shattered floating stone debris, and 1–2 frame high-contrast **Impact Frames** on major hits.
- **4-Layer SFX**: Layer *(1) Anticipation foley/whoosh*, *(2) Crisp transient hit*, *(3) Sub-bass weight drop*, and *(4) 200–350ms pre-climax Micro-Silence + reverb tail* ducked cleanly beneath voiceover narration.

### Stage 6: Non-Linear Speed Ramping, Hit-Stop, & FPS
Consult [`references/06-speed-ramping-fps-math.md`](references/06-speed-ramping-fps-math.md) and reuse the math helpers in [`templates/camera-motion-presets.ts`](templates/camera-motion-presets.ts) or [`templates/camera_motion_presets.py`](templates/camera_motion_presets.py):
- **Ban linear interpolation** on combat motion and camera moves.
- Apply the **Combat Speed-Ramp Curve**: `100%` -> `200%–300% Fast Snap` -> `25%–35% Micro Slow-Mo (grazing dodge / pre-impact)` -> **`0% Hit-Stop (2–4 frames character freeze while camera shake & sparks continue)`** -> `160% Explosive Recoil` -> `100%`.
- Render narrative/cinematic action at **24 fps** (or **30 fps** for crisp vertical Reels) with **180° shutter motion blur enabled**. Reserve **60–120 fps** strictly as high-frame-rate source material to be slowed down for smooth slow-motion windows.

---

## Mandatory Validation Gate (Run Before Delivering Output)

Before finalizing any storyboard, code scene, or prompt list, verify **all 8 checks** pass (or run `validateShotPlan()` from `templates/`):

- [ ] **Check 1 (Anti-Drone Quota)**: Are aerial/top-down shots (`pitch < -45°`) `<= 1` shot total and `<= 8%` of video duration?
- [ ] **Check 2 (No Top-Down Crane-Out)**: Do all emotional and combat climaxes stay close/low rather than craning up above characters' heads?
- [ ] **Check 3 (Shot Variety)**: Do consecutive shots alternate shot size (`ECU/CU/MS/OTS/FS`) and camera elevation (`ground/low/eye`)?
- [ ] **Check 4 (9:16 Safe Zone)**: Is primary facial/combat action framed in the `35%–75%` vertical zone, clear of bottom subtitles?
- [ ] **Check 5 (Seamless Transitions)**: Does every scene/location jump and rapid fight cut specify an intentional transition (`whip-pan`, `impact-flash`, `cut-on-action`, `foreground-wipe`, `match-cut`, + `J/L-cut`)?
- [ ] **Check 6 (3-Phase Choreography & Expressions)**: Does every character action specify wind-up, contact, recoil, eye-line lock, and facial/jaw expression?
- [ ] **Check 7 (VFX Light Coupling & 4-Layer SFX)**: Do elemental effects drive interactive lighting on characters/floors, paired with 4-layer SFX + micro-silence?
- [ ] **Check 8 (Non-Linear Velocity & Hit-Stop)**: Are easing curves, `2–4 frame` hit-stops, FPS, and shutter motion blur explicitly configured?

If any check fails, revise the shot plan immediately before generating code or prompts.

---

## Reference & Template Index

- [`references/01-combat-choreography-3d.md`](references/01-combat-choreography-3d.md) — 3-phase strike biomechanics, dash/weave/uppercut/X-guard patterns, frame timing tables.
- [`references/02-camera-angles-9x16.md`](references/02-camera-angles-9x16.md) — 8 dynamic 3D camera rigs, exact FOV/pitch/height coordinates, 9:16 subtitle safe-zone, Anti-Drone rules.
- [`references/03-transitions-flow.md`](references/03-transitions-flow.md) — Whip-pan motion blur math, elemental flash wipes, impact cuts, foreground wipes, J/L-cuts.
- [`references/04-vfx-and-4layer-sfx.md`](references/04-vfx-and-4layer-sfx.md) — Floor trails, impact frames, eye-glint flares, floating debris, dynamic light coupling, 4-layer SFX.
- [`references/05-expressions-body-acting.md`](references/05-expressions-body-acting.md) — Stylized 3D facial rig/morph parameter recipes, eye-line lock, posture & fatigue progression.
- [`references/06-speed-ramping-fps-math.md`](references/06-speed-ramping-fps-math.md) — Easing curves, combat clock time-remapping, hit-stop decoupling, 24/30/60/120fps rules.
- [`templates/shot-list-storyboard.md`](templates/shot-list-storyboard.md) — Ready-to-fill shot-by-shot blueprint before coding or prompting.
- [`templates/camera-motion-presets.ts`](templates/camera-motion-presets.ts) — TypeScript/JS math utilities & Anti-Drone validator for Three.js / R3F / Remotion / WebGL.
- [`templates/camera_motion_presets.py`](templates/camera_motion_presets.py) — Python math utilities & Anti-Drone validator for Blender `bpy` / procedural pipelines.
- [`examples/kai-dlaga-combat-episode.md`](examples/kai-dlaga-combat-episode.md) — Full 12-shot 9:16 episode blueprint transforming narrative exposition into high-impact 3D combat.
