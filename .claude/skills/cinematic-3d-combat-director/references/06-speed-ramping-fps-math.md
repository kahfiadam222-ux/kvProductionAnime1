# 06 — Character Velocity, Camera Speed, Speed Ramping, Hit-Stop, & FPS Mathematics

Great fight animation is **rhythm and contrast in velocity**. If a punch, dash, and camera move all travel at constant linear speed, even detailed 3D models feel weightless and slow.

---

## 1. Frame Rate (FPS) & Shutter Motion-Blur Strategy

| Target FPS | Best Use Case | Shutter Angle / Motion Blur Rule | Critical Warning |
| :--- | :--- | :--- | :--- |
| **24 fps** *(Recommended Default)* | Cinematic anime/3D storytelling & combat (`kartun-kisah` native standard) | **180° Shutter (`1/48s` integration / `kaburGerak: 1`) MANDATORY** on fast motion (`4–11` sub-samples per frame) | Rendering fast 24fps combat with `0°` shutter (`kaburGerak: 0`) causes harsh stroboscopic judder; do **not** enable 2-frame pose holds (`duaan: 1`) during rapid brawls. |
| **30 fps** | Crisp vertical social edits or UI-heavy Reels | **180° Shutter (`1/60s` blur)** | Keep hit-stops at `3–5 frames` (`0.10s–0.16s`) so impacts still register clearly. |
| **60 fps / 120 fps** | **High-Speed Source Capture ONLY** for smooth `25%–40%` slow-motion segments | Time-remap down to a `24fps` or `30fps` master timeline | **Never deliver an entire fight sequence at constant un-ramped 60fps**—it creates the "soap-opera / video-game cutscene effect" that strips punches of cinematic weight. |

---

## 2. Anti-Linear Easing Curves (Character vs. Camera)

Ban `linear` (`lurus`) interpolation on strikes, dodges, and camera pushes (use `linear` *only* for steady background walking cycles or constant-velocity airborne spin `r`).

### Mathematical Easing Primitives (`u in [0, 1]`)
- **Explosive Launch / Whip-Out (`easeInExpo` / `masuk`)**:
  `f(u) = u === 0 ? 0 : Math.pow(2, 10 * (u - 1))` *(or `u^3`)* — builds tension slowly, then rockets into the cut/impact.
- **Snap Strike / Whip-In Stop (`easeOutQuart` / `cepat`)**:
  `f(u) = 1 - Math.pow(1 - u, 4)` — covers **80% of the distance in the first 33% of frames**, snapping instantaneously into the target pose.
- **Elastic Stance Settle (`easeOutBack` / `pantul`)**:
  `f(u) = 1 + 2.70158 * Math.pow(u - 1, 3) + 1.70158 * Math.pow(u - 1, 2)` — overshoots by `~6%` and settles into guard, giving physical mass to landings and parries.
- **Smooth Cinematic Push (`quinticSmooth`)**:
  `f(u) = u^3 * (u * (u * 6 - 15) + 10)` — zero-jerk `C2`-continuous easing for emotional push-ins and `bidik` camera blends.

---

## 3. The 5-Stage Combat Speed-Ramp & Hit-Stop Envelope

Apply this time-scale curve (`timeScale = d(t_action) / d(t_real)`) around every major strike, dodge, or elemental clash:

```text
Action Speed (timeScale)
3.0x |          /\                  (Stage 2: Fast Snap Swing 2.0x–3.0x)
2.0x |         /  \                 (Stage 5: Explosive Knockback 1.6x -> 1.0x)
1.0x |________/    \               /‾‾‾‾‾‾‾‾‾‾‾
0.3x |              \____/‾\      /
0.0x |                   |__|____/
       Stage 1      Stage 3  Stage 4
      (Wind-up)   (Micro-Slow) (HIT-STOP 0.0x: 2–4 frames)
```

| Stage | Real-Time Window | `timeScale` (`laju`) | What Happens Visually | Native `kartun-kisah` Implementation |
| :--- | :--- | :--- | :--- | :--- |
| **1. Tense Wind-Up** | `0.15s – 0.30s` | `0.85x – 1.0x` | Shoulders coil, fist/blade ignites, sharp inhale | Pose key `ancang` / `kSelip` |
| **2. Fast Snap Acceleration** | `0.06s – 0.12s` (`2–3f`) | **`2.0x – 3.0x`** | Limb/blade whips across frame with crescent smear trail (`sapuan` / `jejak`) | `gerak: "cepat"` + `kaburGerak: 1` |
| **3. Grazing Dodge / Pre-Impact Micro-Slow** | `0.08s – 0.22s` (`2–5f`) | **`0.25x – 0.40x`** | Viewer savors fist grazing 2cm past nose, tornado kick mid-spin, or floating debris | `lakon.lambat: [[t0, t1, 0.30]]` |
| **4. Decoupled Hit-Stop** | `0.06s – 0.16s` (`2–4f`) | **`0.0x – 0.08x`** | **Attacker & defender freeze locked at contact**, **WHILE** real-time camera shake (`guncang`), impact flash (`kilat`), and sparks keep vibrating! | `lakon.henti: [[t_hit, 0.08]]` *(or `lambat` `0.12` for fluid heavy hits)* + real-time `guncang` |
| **5. Explosive Recoil** | `0.18s – 0.45s` | **`1.6x -> 1.0x`** | Defender blasts backward carving dust trenches; camera punch-zooms `-5.5%` FOV | `terpentalJauh` / `terbangPutar` |

> **Crucial Decoupling Rule**: During Stage 4 (Hit-Stop), **never freeze the whole video file into a dead still frame**. Only character skeletal action time (`lt`) pauses/crawls; **real-time clock (`ln0`)** must keep driving high-frequency camera shake (`55–85 Hz` damped sine) and glowing embers so the screen vibrates with pent-up force!

---

## 4. Character Speed vs. Camera Speed Contrast Matrix

Never move both character and camera erratically at the same time—one must anchor the eye while the other explodes:

| Character Velocity State | Required Camera Velocity Behavior | Why |
| :--- | :--- | :--- |
| **Ultra-Fast Flurry / Multi-Hit Combo (`rentet`)** | **Locked or Smooth Damped Lead (`ayun <= 0.3`, minimal pan)** | Keeps rapid limb trajectories readable instead of turning into chaotic blur. |
| **Slow-Motion Mid-Air Apex (`0.30x` speed)** | **Fast Dynamic Orbit / Push-In (`1.5x–2.2x` camera arc)** | Creates exhilarating *bullet-time* 3D parallax around floating debris and cape folds. |
| **Linear Gap-Closing Sprint (`2.9–5.5 m/s`)** | **Matched-Velocity Low-Angle Lead/Side Track + slight FOV widen** | Ground tiles rush past bottom edge at blazing speed while fighter's face stays sharp in upper-middle frame. |
| **Stationary Heavy Slam (`gelegar`)** | **Dead-Still Pre-Impact -> Violent Damped Trauma Shake (`0.20s` hold before cutting)** | Letting the stationary frame shudder violently sells earth-shattering weight. |
