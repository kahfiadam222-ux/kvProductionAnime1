# 05 — 3D Facial Micro-Expressions, Eye-Line Locking, & Physical Acting

Stylized 3D characters lose all emotional punch if their face stays frozen in a default neutral smile while fighting, grieving, or strategizing. Every shot where a face is visible (`ECU`, `CU`, `MCU`, `MS`, `OTS`) must specify **eye state, brow tension, mouth/jaw tension, head tilt, and posture**.

---

## 1. Facial Parameter Recipes (Universal 3D Rig + `kartun-kisah` Keys)

Use these exact parameter targets (mapped directly to `alis`, `mata`, `mulut`, `kp` head pitch, `toleh` head yaw, and `jenisMata` in `watak.js` / blendshapes):

| Emotional / Combat State | Brow (`alis`) | Eye Aperture (`mata`) & Preset (`jenisMata`) | Mouth / Jaw (`mulut`) | Head & Neck (`kp`, `toleh`) | When to Apply |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Calm Strategist / Reading Enemy** | `+0.25` to `+0.45` (focused) | `mata: 0.85`, `jenisMata: "tajam"` or `"dingin"` | `0.0` (closed, composed) | `kp: -0.08` (chin slightly tucked, glasses glint) | Kai analyzing enemy banners or baiting troops |
| **Explosive Wind-Up / Fierce Grit** *(Magna Brawl Look)* | `+0.85` to `+1.0` (deeply furrowed) | `mata: 1.15` (wide intense lock, shrunken iris feel), `jenisMata: "berani"` / `"buas"` | `0.55–0.75` (gritted teeth / fierce battle grin) | `kp: +0.12` (brow lowered, eyes glaring up) | Winding up fiery hook, charging dash, blade clash |
| **Apex Battle-Cry / Finisher Release** | `+1.0` | `mata: 1.20` | `0.90–1.0` (full open shout / *kiai* exhale) | `kp: +0.20` to `+0.35` following strike vector | Frame of uppercut, tornado kick (`dolkeChagi`), elemental burst |
| **Shock / Ambush Realization** | `-0.55` (raised in alarm) | `mata: 1.25` (widened pupils) | `0.35–0.50` (sharp gasp) | Snap `toleh` toward threat in `0.12s` (`gerak: "cepat"`) | Spotting encirclement torches, sudden sword draw |
| **Impact Pain / Heavy Flinch** | `-0.75` (knitted pain) | `mata: 0.15–0.30` (wincing/one-eye squint) | `0.80–1.0` (wind knocked out) | Violent snap backward (`kp: +0.45`) | First `3–8 frames` of taking a hit (`pLipat` / `terhuyung`) |
| **Exhausted Defiance / Wounded** | `-0.35` to `+0.60` (asymmetric strain) | `mata: 0.65`, `jenisMata: "sayu"` -> shifts to `"tajam"` | `0.25–0.40` (heavy panting breaths) | Shoulders heaving (`hy` breathing `±1.4cm`), chin rises slowly | Standing back up after knockback, X-guard recovery |
| **Heartbreak / Quiet Rejection** | `-0.45` (`jenisMata: "sendu"`) | `mata: 0.75` -> slow blink `0.1` for `0.18s` | `0.05` (faint faltering smile) | Gentle downward nod `kp: +0.18`, **camera stays eye-level CU** | Emotional dialogue beats (`"kandas."`, farewells) |

---

## 2. The 4 Golden Rules of Physical Acting

1. **Eyes Lead the Body by 2–4 Frames (`Eye-Line Lock`)**:
   - Before a character turns, dashes, or parries, rotate the **head/eyes (`toleh`) toward the target `0.08s–0.15s` earlier** than the torso (`hadap`) and feet. Moving torso and head together as one rigid block makes 3D characters look robotic.
2. **Never Obscure the Face in Front/3-Quarter Close-Ups**:
   - When `hadap` is between `40°` and `110°` (facing camera), offset raised hands/weapons laterally (`zl / zr >= 20 cm`) so fists, sword guards, or props frame the cheek/chin instead of blocking the eyes.
3. **5-Finger Hand Acting (`jl` / `jr`)**:
   - Match finger tension to emotion: relaxed `lemas` during calm speech -> `siap` / `cakar` when sensing danger -> tight `kepal` or `genggam` three frames before striking -> `tumpu` when skidding on stone -> `tunjuk` when adjusting glasses (`kKacamata`) after victory.
4. **Progressive Stance & Breathing Evolution**:
   - Increase breathing amplitude and torso forward lean (`cd: 0.05 -> 0.28`) across a fight so characters visibly expend stamina rather than resetting to a pristine idle statue between exchanges.
