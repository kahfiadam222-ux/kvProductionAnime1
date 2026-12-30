# 03 — Seamless Cinematic Transitions & Action Cutting ("Supaya Transisi Pas")

Unmotivated straight cuts between disparate scenes (e.g., bright village day -> dark elemental night -> sunset plaza) feel abrupt and amateurish. Every cut in an episode must use an explicit **visual vector bridge** and **audio lead/tail**.

---

## 1. Transition Decision Matrix

| From -> To Context | Recommended Primary Transition | Audio Companion |
| :--- | :--- | :--- |
| Fast punch / sword swing -> Target reaction or ECU eyes | **Whip-Pan Motion Blur** or **Double-Beat Cut-on-Action** | Sharp `whoosh` J-cut (`-4 frames`) into transient `impact crack` |
| Peaceful Day / Dialogue -> Dark Night / Elemental Threat | **Elemental Impact Flash Wipe** or **Foreground Shadow/Smoke Wipe** | `250ms` micro-silence + rising low rumble J-cut (`-0.35s`) |
| Character spots danger -> Threat revealed across arena | **Gaze-Lock Whip-Pan** (camera snaps along character's sightline) | Sharp breath intake + metallic/thunder sting |
| Wide dash launch -> Close-quarters collision | **Vector Match Cut** (matching screen-direction velocity) | Continuous uninterrupted floor-fire / wind roar across cut |
| Quiet emotional ending -> Next narrative chapter | **Foreground Occlusion Wipe** + **Audio L-Cut** | Voiceover/ambient tail trails `+0.5s` over darkened wipe |

---

## 2. Exact Frame-by-Frame Transition Recipes

### A. Whip-Pan / Swish-Pan Motion Blur (`whip_pan_blur`)
*(Signature transition in high-energy anime & 3D fight edits)*
- **Exit of Shot A (`last 4–6 frames`)**:
  - Accelerate camera yaw/pitch exponentially (`easeInExpo`) in the **exact direction of the character's punch, dash, or head turn** (e.g., rapid pan right `+65°` over `5 frames`).
  - Ramp directional horizontal/diagonal motion blur (`shutterAngle: 180° -> 360°`) and slight radial zoom (`fov * 0.92`).
- **Entry of Shot B (`first 4–6 frames`)**:
  - Start camera offset `-65°` on the incoming side, moving in the **same screen direction** (continuing left-to-right pan) and decelerating sharply (`easeOutExpo`) until locking onto the new subject (e.g., Magna/Kai's ECU eye-glint or airborne debris).
- **Golden Rule**: Never whip-pan right at the end of Shot A and enter Shot B panning left—opposing vectors collide visually and cause nausea.

### B. Double-Beat Cut-on-Action (`impact_action_cut`)
*(Classic Hong Kong / Jackie Chan / Sakuga punch impact editing)*
1. **Shot A (Medium / OTS Low-Angle)**: Show full wind-up and forward swing up to **`1 frame AFTER` fist/blade contacts the opponent**.
2. **Cut immediately to Shot B (Tight Close-Up / Dutch Recoil)**: Rewind action by **`2 frames`** so the viewer sees the final `2 frames` of collision *again* at close range, followed immediately by the **`3–4 frame` Hit-Stop**, explosion sparks, and violent head/body knockback.
- *Why it works*: The human eye registers both the spatial trajectory (Shot A) and the bone-rattling visceral impact (Shot B) without losing continuity.

### C. Elemental Impact Flash / Wipe (`elemental_flash_wipe`)
*(Ideal for bridging narrative exposition into supernatural/elemental scenes)*
- **Last `3 frames` of Shot A**: An approaching torch flame, lightning bolt, or shadow surge expands toward the camera, driving scene exposure up (`exposure: 1.0 -> 3.5` in fiery orange `#FF6A00` or electric cyan-white `#CCF6FF`).
- **Frame 0 of Shot B**: Cut at peak brightness (`1–2 frames` full elemental flare), then decay exposure (`3.5 -> 1.0` over `5 frames`) revealing the new nighttime/battle environment bathed in that exact elemental color.

### D. Foreground Occlusion Wipe (`foreground_wipe`)
- Pass a dark 3D object (`character's billowing cloak`, `stone pillar`, `billowing black smoke entity`, or `flying shattered rock chunk`) within `0.15m` of the virtual camera lens so it covers **100% of the frame for `2–3 frames`**.
- Swap the entire scene/camera rig while the lens is occluded, then let the foreground object clear the opposite edge of the frame to reveal the new shot smoothly.

### E. Vector & Shape Match Cut (`vector_match_cut`)
- Align the **screen position `(x, y)` and movement angle** of the outgoing subject in Shot A with the incoming subject in Shot B.
- *Examples*:
  - Falling red rose petals drifting downward-left in golden hour -> Match cut into glowing red fire embers drifting downward-left in the night siege!
  - Villager pulling wooden cart wheel rotating clockwise -> Match cut into circular elemental magic rune or spinning staff defense!

---

## 3. Audio J-Cuts & L-Cuts (The Invisible Glue)

Visual transitions feel 2x smoother when audio and video **do not cut on the exact same frame**:
- **J-Cut (Audio Leads Visual by `6–12 frames` / `0.25s–0.45s`)**: Start the incoming thunder crack, sword unsheathe, footsteps, or next narration breath *while still on the outgoing shot's final frames*—just before the camera whips or cuts.
- **L-Cut (Audio Trails Visual by `8–18 frames` / `0.30s–0.70s`)**: Let the outgoing explosion reverb, crackling fire tail, or final emotional voiceover word ring out over the opening frames of the newly revealed scene.
