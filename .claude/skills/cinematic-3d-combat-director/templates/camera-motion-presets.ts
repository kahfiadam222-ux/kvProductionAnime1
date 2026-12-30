/**
 * Cinematic 3D Combat Camera, Easing, Whip-Pan, Decoupled Hit-Stop, & Anti-Drone Validator
 * Zero-dependency TypeScript/ESM preset library for Three.js, React Three Fiber, Remotion, WebGL, & kartun-kisah.
 */

export type AspectRatio = '9:16' | '16:9' | '4:3' | '1:1';

export type CameraRigId =
  | 'establishing_aerial'
  | 'ground_low_track'
  | 'cu_fist_windup'
  | 'ecu_eye_glint'
  | 'ots_low_impact'
  | 'ms_two_shot_clash'
  | 'dutch_crisis_shake'
  | 'midair_debris_cu'
  | 'intimate_eye_push';

export type TransitionType =
  | 'whip_pan_blur'
  | 'impact_action_cut'
  | 'elemental_flash_wipe'
  | 'foreground_wipe'
  | 'vector_match_cut'
  | 'motivated_dissolve';

export interface AspectProfile {
  width: number;
  height: number;
  focalSweetSpotY: [number, number]; // normalized from bottom (0..1)
  subtitleSafeTopY: number;          // keep faces/impacts above this normalized Y
  fovScale: number;                  // multiplier on vertical FOV
}

export const ASPECT_PROFILES: Record<AspectRatio, AspectProfile> = {
  '9:16': { width: 1080, height: 1920, focalSweetSpotY: [0.38, 0.74], subtitleSafeTopY: 0.25, fovScale: 1.12 },
  '16:9': { width: 1920, height: 1080, focalSweetSpotY: [0.35, 0.70], subtitleSafeTopY: 0.15, fovScale: 1.00 },
  '4:3':  { width: 1440, height: 1080, focalSweetSpotY: [0.35, 0.72], subtitleSafeTopY: 0.16, fovScale: 1.04 },
  '1:1':  { width: 1080, height: 1080, focalSweetSpotY: [0.36, 0.72], subtitleSafeTopY: 0.18, fovScale: 1.06 },
};

// ---------- NON-LINEAR EASING PRIMITIVES (ANTI-LINEAR MOTION) ----------
const clamp01 = (u: number): number => Math.max(0, Math.min(1, u));

export const Easing = {
  /** Explosive wind-up / whip-pan exit acceleration */
  easeInExpo: (u: number): number => {
    const x = clamp01(u);
    return x === 0 ? 0 : Math.pow(2, 10 * (x - 1));
  },
  /** Instantaneous punch/slash snap & whip-pan arrival stop */
  snapOutQuart: (u: number): number => {
    const x = clamp01(u);
    return 1 - Math.pow(1 - x, 4);
  },
  /** Physical mass overshoot (~6%) for landings, blocks, and stance settles */
  stanceOutBack: (u: number): number => {
    const x = clamp01(u);
    const c1 = 1.70158;
    const c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  },
  /** Zero-jerk C2 quintic blend for intimate emotional push-ins */
  quinticSmooth: (u: number): number => {
    const x = clamp01(u);
    return x * x * x * (x * (x * 6 - 15) + 10);
  },
};

// ---------- DECOUPLED SPEED-RAMP + HIT-STOP COMBAT CLOCK ----------
export interface HitStopEvent {
  realTime: number;     // seconds in real output timeline
  freezeDuration: number; // e.g., 0.083s (2f @ 24fps) to 0.167s (4f @ 24fps)
  trauma: number;       // 0.5 (light) to 1.5 (finisher) camera shake intensity
}

export interface SlowMoWindow {
  realStart: number;
  realEnd: number;
  scale: number;        // e.g., 0.28 for grazing dodge / tornado spin apex
}

/**
 * Evaluates decoupled skeletal action time (`actionTime`) vs continuous real time (`realTime`)
 * so characters freeze during hit-stop while camera shake & VFX sparks keep vibrating!
 */
export function evaluateCombatClock(
  realTime: number,
  hitStops: HitStopEvent[] = [],
  slowWindows: SlowMoWindow[] = [],
  dt = 1 / 240,
): { actionTime: number; inHitStop: boolean; shakeOffset: { x: number; y: number; rollRad: number } } {
  let actionTime = 0;
  let inHitStop = false;

  for (let t = 0; t < realTime; t += dt) {
    const step = Math.min(dt, realTime - t);
    const mid = t + step * 0.5;
    const frozen = hitStops.some((h) => mid >= h.realTime && mid < h.realTime + h.freezeDuration);
    if (frozen) {
      if (realTime - mid <= dt) inHitStop = true;
      continue;
    }
    let scale = 1.0;
    for (const w of slowWindows) {
      if (mid >= w.realStart && mid < w.realEnd) scale = Math.min(scale, w.scale);
    }
    actionTime += step * scale;
  }

  // Real-time damped trauma shake continues even when skeletal actionTime is frozen!
  let sx = 0;
  let sy = 0;
  let sRoll = 0;
  for (const h of hitStops) {
    const elapsed = realTime - h.realTime;
    const decayWindow = Math.max(0.32, h.freezeDuration * 3.0);
    if (elapsed >= 0 && elapsed < decayWindow) {
      const amp = h.trauma * 0.035 * Math.pow(1 - elapsed / decayWindow, 2);
      sx += Math.sin(elapsed * 73 + h.realTime * 11) * amp;
      sy += Math.cos(elapsed * 89 + h.realTime * 7) * amp;
      sRoll += Math.sin(elapsed * 59) * amp * 0.22;
    }
  }

  return { actionTime, inHitStop, shakeOffset: { x: sx, y: sy, rollRad: sRoll } };
}

// ---------- WHIP-PAN TRANSITION CURVE ----------
export function evaluateWhipPanTransition(
  localTime: number,
  shotDuration: number,
  direction: 1 | -1 = 1,
  whipFrames = 5,
  fps = 24,
): { yawOffsetDeg: number; motionBlurStrength: number } {
  const whipSec = whipFrames / fps;
  // Incoming whip arrival (first N frames)
  if (localTime < whipSec) {
    const u = localTime / whipSec;
    const rem = 1 - Easing.snapOutQuart(u);
    return { yawOffsetDeg: -direction * 65 * rem, motionBlurStrength: rem };
  }
  // Outgoing whip exit (last N frames)
  const timeLeft = shotDuration - localTime;
  if (timeLeft < whipSec) {
    const u = 1 - Math.max(0, timeLeft) / whipSec;
    const k = Easing.easeInExpo(u);
    return { yawOffsetDeg: direction * 65 * k, motionBlurStrength: k };
  }
  return { yawOffsetDeg: 0, motionBlurStrength: 0 };
}

// ---------- 3D CAMERA RIG PRESETS ----------
export interface CameraRigPreset {
  id: CameraRigId;
  heightMeters: number;
  distanceMeters: number;
  pitchDeg: number; // positive = looking UP (heroic low angle), negative = looking DOWN
  rollDeg: number;
  baseVFovDeg: number;
  isAerialTopDown: boolean;
}

export const CAMERA_RIG_PRESETS: Record<CameraRigId, CameraRigPreset> = {
  establishing_aerial: { id: 'establishing_aerial', heightMeters: 14.0, distanceMeters: 18.0, pitchDeg: -48, rollDeg: 0, baseVFovDeg: 50, isAerialTopDown: true },
  ground_low_track:    { id: 'ground_low_track',    heightMeters: 0.24, distanceMeters: 1.45, pitchDeg: 22,  rollDeg: 4, baseVFovDeg: 58, isAerialTopDown: false },
  cu_fist_windup:      { id: 'cu_fist_windup',      heightMeters: 1.34, distanceMeters: 0.80, pitchDeg: 8,   rollDeg: 0, baseVFovDeg: 38, isAerialTopDown: false },
  ecu_eye_glint:       { id: 'ecu_eye_glint',       heightMeters: 1.42, distanceMeters: 0.42, pitchDeg: 0,   rollDeg: 0, baseVFovDeg: 26, isAerialTopDown: false },
  ots_low_impact:      { id: 'ots_low_impact',      heightMeters: 1.05, distanceMeters: 0.85, pitchDeg: 16,  rollDeg: -6, baseVFovDeg: 45, isAerialTopDown: false },
  ms_two_shot_clash:   { id: 'ms_two_shot_clash',   heightMeters: 1.15, distanceMeters: 2.00, pitchDeg: 6,   rollDeg: 0, baseVFovDeg: 43, isAerialTopDown: false },
  dutch_crisis_shake:  { id: 'dutch_crisis_shake',  heightMeters: 0.95, distanceMeters: 1.55, pitchDeg: 13,  rollDeg: 20, baseVFovDeg: 46, isAerialTopDown: false },
  midair_debris_cu:    { id: 'midair_debris_cu',    heightMeters: 1.80, distanceMeters: 1.15, pitchDeg: 14,  rollDeg: -8, baseVFovDeg: 42, isAerialTopDown: false },
  intimate_eye_push:   { id: 'intimate_eye_push',   heightMeters: 1.40, distanceMeters: 1.05, pitchDeg: 2,   rollDeg: 0, baseVFovDeg: 32, isAerialTopDown: false },
};

// ---------- AUTOMATED ANTI-DRONE SHOT PLAN VALIDATOR ----------
export interface PlannedShot {
  id: string;
  durationSec: number;
  rig: CameraRigId;
  pitchDeg?: number;
  endsWithTopDownCrane?: boolean;
  transitionOut?: TransitionType;
  isSceneLocationJump?: boolean;
  hasLinearCombatMotion?: boolean;
}

export function validateShotPlan(shots: PlannedShot[]): { valid: boolean; errors: string[] } {
  const errors: string[] = [];
  if (!shots.length) return { valid: false, errors: ['Shot plan is empty.'] };

  const totalDur = shots.reduce((acc, s) => acc + s.durationSec, 0);
  const aerialShots = shots.filter(
    (s) => CAMERA_RIG_PRESETS[s.rig]?.isAerialTopDown || (s.pitchDeg !== undefined && s.pitchDeg < -45),
  );
  const aerialDur = aerialShots.reduce((acc, s) => acc + s.durationSec, 0);

  if (aerialShots.length > 1) {
    errors.push(`Anti-Drone Violation: Found ${aerialShots.length} aerial/top-down shots (max allowed is 1 establishing shot).`);
  }
  if (totalDur > 0 && aerialDur / totalDur > 0.085) {
    errors.push(`Anti-Drone Violation: Aerial/top-down duration is ${((aerialDur / totalDur) * 100).toFixed(1)}% (max allowed is 8.0%).`);
  }

  shots.forEach((s, idx) => {
    if (s.endsWithTopDownCrane) {
      errors.push(`Shot ${s.id}: Forbidden crane-up to top-down bird's-eye ending. Use intimate_eye_push or ots_low_impact instead.`);
    }
    if (s.hasLinearCombatMotion) {
      errors.push(`Shot ${s.id}: Linear combat motion is banned. Use snapOutQuart / easeInExpo + Hit-Stop.`);
    }
    if (idx > 0 && shots[idx - 1].rig === s.rig) {
      errors.push(`Shot ${s.id}: Repeats identical camera rig '${s.rig}' back-to-back with Shot ${shots[idx - 1].id}.`);
    }
    if (s.isSceneLocationJump && !s.transitionOut) {
      errors.push(`Shot ${s.id}: Unmotivated hard cut across location/time jump; specify whip_pan_blur, elemental_flash_wipe, foreground_wipe, or vector_match_cut.`);
    }
  });

  return { valid: errors.length === 0, errors };
}
