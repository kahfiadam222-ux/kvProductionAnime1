"""
Cinematic 3D Combat Camera, Easing, Whip-Pan, Decoupled Hit-Stop, & Anti-Drone Validator.
Zero-dependency Python module for Blender (bpy),buat.py / sinema.py pipelines, and procedural 3D renderers.
"""

from __future__ import annotations
import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


ASPECT_PROFILES: Dict[str, Dict[str, object]] = {
    "9:16": {"width": 1080, "height": 1920, "focal_sweet_spot_y": (0.38, 0.74), "subtitle_safe_top_y": 0.25, "fov_scale": 1.12},
    "16:9": {"width": 1920, "height": 1080, "focal_sweet_spot_y": (0.35, 0.70), "subtitle_safe_top_y": 0.15, "fov_scale": 1.00},
    "4:3":  {"width": 1440, "height": 1080, "focal_sweet_spot_y": (0.35, 0.72), "subtitle_safe_top_y": 0.16, "fov_scale": 1.04},
    "1:1":  {"width": 1080, "height": 1080, "focal_sweet_spot_y": (0.36, 0.72), "subtitle_safe_top_y": 0.18, "fov_scale": 1.06},
}


def clamp01(u: float) -> float:
    return max(0.0, min(1.0, u))


def ease_in_expo(u: float) -> float:
    x = clamp01(u)
    return 0.0 if x == 0.0 else math.pow(2.0, 10.0 * (x - 1.0))


def snap_out_quart(u: float) -> float:
    x = clamp01(u)
    return 1.0 - math.pow(1.0 - x, 4.0)


def stance_out_back(u: float) -> float:
    x = clamp01(u)
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * math.pow(x - 1.0, 3.0) + c1 * math.pow(x - 1.0, 2.0)


def quintic_smooth(u: float) -> float:
    x = clamp01(u)
    return x * x * x * (x * (x * 6.0 - 15.0) + 10.0)


@dataclass
class HitStopEvent:
    real_time: float
    freeze_duration: float = 0.10  # ~2.5 to 4 frames at 24fps
    trauma: float = 1.0


@dataclass
class SlowMoWindow:
    real_start: float
    real_end: float
    scale: float = 0.30


def evaluate_combat_clock(
    real_time: float,
    hit_stops: Optional[List[HitStopEvent]] = None,
    slow_windows: Optional[List[SlowMoWindow]] = None,
    dt: float = 1.0 / 240.0,
) -> Dict[str, object]:
    """Decouples skeletal action_time (which freezes on Hit-Stop) from real_time camera trauma shake."""
    hit_stops = hit_stops or []
    slow_windows = slow_windows or []
    action_time = 0.0
    in_hit_stop = False
    t = 0.0

    while t < real_time:
        step = min(dt, real_time - t)
        mid = t + step * 0.5
        t += step
        if any(h.real_time <= mid < h.real_time + h.freeze_duration for h in hit_stops):
            if real_time - mid <= dt:
                in_hit_stop = True
            continue
        scale = 1.0
        for w in slow_windows:
            if w.real_start <= mid < w.real_end:
                scale = min(scale, w.scale)
        action_time += step * scale

    sx, sy, s_roll = 0.0, 0.0, 0.0
    for h in hit_stops:
        elapsed = real_time - h.real_time
        decay_win = max(0.32, h.freeze_duration * 3.0)
        if 0.0 <= elapsed < decay_win:
            amp = h.trauma * 0.035 * math.pow(1.0 - elapsed / decay_win, 2.0)
            sx += math.sin(elapsed * 73.0 + h.real_time * 11.0) * amp
            sy += math.cos(elapsed * 89.0 + h.real_time * 7.0) * amp
            s_roll += math.sin(elapsed * 59.0) * amp * 0.22

    return {
        "action_time": action_time,
        "in_hit_stop": in_hit_stop,
        "shake_offset": (sx, sy, s_roll),
    }


def evaluate_whip_pan_transition(
    local_time: float,
    shot_duration: float,
    direction: int = 1,
    whip_frames: int = 5,
    fps: int = 24,
) -> Tuple[float, float]:
    """Returns (yaw_offset_deg, motion_blur_strength) for matching incoming/outgoing whip-pans."""
    whip_sec = whip_frames / float(fps)
    if local_time < whip_sec:
        rem = 1.0 - snap_out_quart(local_time / whip_sec)
        return (-direction * 65.0 * rem, rem)
    time_left = shot_duration - local_time
    if time_left < whip_sec:
        k = ease_in_expo(1.0 - max(0.0, time_left) / whip_sec)
        return (direction * 65.0 * k, k)
    return (0.0, 0.0)


AERIAL_RIGS = {"establishing_aerial"}


@dataclass
class PlannedShot:
    shot_id: str
    duration_sec: float
    rig: str
    pitch_deg: Optional[float] = None
    ends_with_top_down_crane: bool = False
    transition_out: Optional[str] = None
    is_scene_location_jump: bool = False
    has_linear_combat_motion: bool = False


def validate_shot_plan(shots: List[PlannedShot]) -> Tuple[bool, List[str]]:
    errors: List[str] = []
    if not shots:
        return False, ["Shot plan is empty."]

    total_dur = sum(s.duration_sec for s in shots)
    aerial = [s for s in shots if s.rig in AERIAL_RIGS or (s.pitch_deg is not None and s.pitch_deg < -45.0)]
    aerial_dur = sum(s.duration_sec for s in aerial)

    if len(aerial) > 1:
        errors.append(f"Anti-Drone Violation: {len(aerial)} aerial/top-down shots found (max allowed is 1).")
    if total_dur > 0 and (aerial_dur / total_dur) > 0.085:
        errors.append(f"Anti-Drone Violation: Aerial duration is {(aerial_dur / total_dur) * 100:.1f}% (max 8.0%).")

    for i, s in enumerate(shots):
        if s.ends_with_top_down_crane:
            errors.append(f"Shot {s.shot_id}: Forbidden crane-up to top-down bird's-eye ending.")
        if s.has_linear_combat_motion:
            errors.append(f"Shot {s.shot_id}: Linear combat motion is banned.")
        if i > 0 and shots[i - 1].rig == s.rig:
            errors.append(f"Shot {s.shot_id}: Repeats identical camera rig '{s.rig}' consecutively.")
        if s.is_scene_location_jump and not s.transition_out:
            errors.append(f"Shot {s.shot_id}: Missing transition bridge across scene/location jump.")

    return (len(errors) == 0, errors)
