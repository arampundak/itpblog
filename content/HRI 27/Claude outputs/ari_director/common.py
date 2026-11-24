"""Shared core for Ari's shoot tools: pose parameters, the safety envelope,
and a rate-limited driver that is the ONLY thing that sends targets to the robot.

Units everywhere in this file:
  x, y, z        millimetres (head translation, SDK head frame: +x forward, +y robot's left, +z up)
  roll/pitch/yaw degrees     (SDK convention: euler "xyz" extrinsic, same as create_head_pose)
                             +pitch = nose DOWN, +yaw = turn to robot's left, +roll = see jog tool
  ant_r, ant_l   degrees     (right, left antenna; stock "up" is about -10 / +10, stock sleep is -175 / +175)
  body           degrees     (body yaw)
"""

from __future__ import annotations

import json
import math
import threading
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LIMITS_PATH = HERE / "ari_limits.json"

KEYS = ["x", "y", "z", "roll", "pitch", "yaw", "ant_r", "ant_l", "body"]
HEAD_ROT = ("roll", "pitch", "yaw")
HEAD_POS = ("x", "y", "z")
ANT = ("ant_r", "ant_l")

# Hard ceiling = Pollen's documented limits for the STOCK head (pitch/roll +-40, head-body yaw 65).
# Nothing may ever exceed these, calibrated or not.
HARD = {
    "x": (-20, 20), "y": (-20, 20), "z": (-40, 25),
    "roll": (-40, 40), "pitch": (-40, 40), "yaw": (-60, 60),
    "ant_r": (-60, 178), "ant_l": (-178, 60), "body": (-120, 120),
}

# Conservative defaults used until you calibrate with ari_limits.py.
DEFAULT_LIMITS = {
    "axes": {
        "x": [-4, 4], "y": [-4, 4], "z": [-6, 6],
        "roll": [-12, 12], "pitch": [-12, 12], "yaw": [-35, 35],
        # Antennas default to a SMALL range on purpose: on the new head the antenna
        # motors may sit inside the shell. Calibrate them before allowing "antennas down".
        "ant_r": [-30, 20], "ant_l": [-20, 30],
        "body": [-30, 30],
    },
    # Combined-axis constraints ("diamonds"). Each term is an axis side normalised by
    # that side's limit; the sum must stay <= limit. 1.0 = straight line between the
    # two single-axis limits (conservative). Calibrate in ari_limits.py combo mode.
    "combos": [
        {"name": "pitch_down+roll", "terms": ["pitch+", "roll"], "limit": 1.0},
        {"name": "pitch_up+roll", "terms": ["pitch-", "roll"], "limit": 1.0},
        {"name": "pitch_down+z_down", "terms": ["pitch+", "z-"], "limit": 1.0},
        {"name": "roll+z_down", "terms": ["roll", "z-"], "limit": 1.0},
    ],
    "max_speed": {"rot_deg_s": 90.0, "pos_mm_s": 60.0, "ant_deg_s": 300.0, "body_deg_s": 45.0},
    "calibrated": False,
}


def zero_params() -> dict:
    return {k: 0.0 for k in KEYS}


# --------------------------------------------------------------------------- conversions
def rot_xyz(roll, pitch, yaw):
    """Extrinsic xyz euler (degrees) -> 3x3. Same as scipy R.from_euler('xyz', ...)."""
    r, p, y = (math.radians(roll), math.radians(pitch), math.radians(yaw))
    cr, sr, cp, sp, cy, sy = math.cos(r), math.sin(r), math.cos(p), math.sin(p), math.cos(y), math.sin(y)
    Rx = np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])
    Ry = np.array([[cp, 0, sp], [0, 1, 0], [-sp, 0, cp]])
    Rz = np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def euler_xyz(Rm):
    """3x3 -> (roll, pitch, yaw) degrees, extrinsic xyz."""
    pitch = -math.asin(max(-1.0, min(1.0, Rm[2, 0])))
    roll = math.atan2(Rm[2, 1], Rm[2, 2])
    yaw = math.atan2(Rm[1, 0], Rm[0, 0])
    return math.degrees(roll), math.degrees(pitch), math.degrees(yaw)


def params_to_head(p: dict) -> np.ndarray:
    T = np.eye(4)
    T[:3, :3] = rot_xyz(p["roll"], p["pitch"], p["yaw"])
    T[:3, 3] = [p["x"] / 1000.0, p["y"] / 1000.0, p["z"] / 1000.0]
    return T


def head_to_params(T, out: dict | None = None) -> dict:
    T = np.asarray(T, dtype=float).reshape(4, 4)
    out = dict(out) if out else zero_params()
    out["roll"], out["pitch"], out["yaw"] = euler_xyz(T[:3, :3])
    out["x"], out["y"], out["z"] = (float(v) * 1000.0 for v in T[:3, 3])
    return out


# --------------------------------------------------------------------------- envelope
class Envelope:
    """Box limits + combined-axis diamonds + hard ceiling. clamp() never raises."""

    def __init__(self, data: dict | None = None):
        self.data = json.loads(json.dumps(data or DEFAULT_LIMITS))
        for k in KEYS:
            self.data["axes"].setdefault(k, DEFAULT_LIMITS["axes"][k])
        self.data.setdefault("combos", DEFAULT_LIMITS["combos"])
        self.data.setdefault("max_speed", DEFAULT_LIMITS["max_speed"])

    @classmethod
    def load(cls, path: Path = LIMITS_PATH) -> "Envelope":
        if path.exists():
            return cls(json.loads(path.read_text()))
        return cls()

    def save(self, path: Path = LIMITS_PATH):
        path.write_text(json.dumps(self.data, indent=2))

    @property
    def axes(self):
        return self.data["axes"]

    @property
    def speed(self):
        return self.data["max_speed"]

    def _term(self, p, term):
        """Normalised 0..inf closeness for one term like 'pitch+', 'z-', 'roll' (abs)."""
        ax = term.rstrip("+-")
        lo, hi = self.axes[ax]
        v = p[ax]
        if term.endswith("+"):
            return max(0.0, v) / hi if hi > 0 else 0.0
        if term.endswith("-"):
            return max(0.0, -v) / -lo if lo < 0 else 0.0
        return (max(0.0, v) / hi if hi > 0 else 0.0) + (max(0.0, -v) / -lo if lo < 0 else 0.0)

    def combo_value(self, p, combo):
        return sum(self._term(p, t) for t in combo["terms"])

    def clamp(self, p: dict) -> tuple[dict, bool]:
        q = dict(p)
        clipped = False
        for k in KEYS:
            lo, hi = self.axes[k]
            hlo, hhi = HARD[k]
            lo, hi = max(lo, hlo), min(hi, hhi)
            v = min(max(q[k], lo), hi)
            if abs(v - q[k]) > 1e-6:
                clipped = True
            q[k] = v
        # head yaw relative to body (stock mechanical rule)
        rel = q["yaw"] - q["body"]
        if abs(rel) > 60:
            q["yaw"] = q["body"] + math.copysign(60, rel)
            clipped = True
        for _ in range(3):
            changed = False
            for c in self.data["combos"]:
                s = self.combo_value(q, c)
                if s > c["limit"] + 1e-9:
                    f = c["limit"] / s
                    for t in c["terms"]:
                        ax = t.rstrip("+-")
                        if t.endswith("+") and q[ax] > 0 or t.endswith("-") and q[ax] < 0 or t[-1] not in "+-":
                            q[ax] *= f
                    clipped = changed = True
            if not changed:
                break
        return q, clipped


# --------------------------------------------------------------------------- robot connection
class MockMini:
    """Stands in for ReachyMini when run with --mock (rehearse the UI without the robot)."""

    def __init__(self):
        self._head = np.eye(4)
        self._ant = [math.radians(-10), math.radians(10)]
        self._body = 0.0
        self.media = self

    def enable_motors(self, ids=None):
        pass

    def disable_motors(self, ids=None):
        pass

    def enable_wobbling(self):
        pass

    def disable_wobbling(self):
        pass

    def set_target(self, head=None, antennas=None, body_yaw=None):
        if head is not None:
            self._head = head
        if antennas is not None:
            self._ant = list(antennas)
        if body_yaw is not None:
            self._body = body_yaw

    def get_current_head_pose(self):
        return self._head

    def get_present_antenna_joint_positions(self):
        return self._ant

    def get_current_joint_positions(self):
        return [self._body, 0, 0, 0, 0, 0, 0], self._ant

    def play_sound(self, path):
        print(f"[mock] play {path}")

    def close(self):
        pass


def connect(mock: bool = False):
    if mock:
        return MockMini()
    from reachy_mini import ReachyMini  # noqa: import here so --mock works without the SDK

    mini = ReachyMini()
    return mini


def read_current_params(mini) -> dict:
    p = head_to_params(mini.get_current_head_pose())
    try:
        a = mini.get_present_antenna_joint_positions()
        p["ant_r"], p["ant_l"] = math.degrees(a[0]), math.degrees(a[1])
    except Exception:
        pass
    try:
        head_j, _ = mini.get_current_joint_positions()
        p["body"] = math.degrees(head_j[0])
    except Exception:
        pass
    return p


# --------------------------------------------------------------------------- driver
class Driver:
    """50 Hz loop. Each tick: goal (from whoever owns it) -> envelope clamp -> speed limit -> set_target.

    Nothing else in the tools talks to the motors. freeze() holds the last sent pose
    (it does NOT turn motors off: a limp head would drop onto the body).
    Motions run concurrently if they touch different keys (e.g. head + antennas).
    """

    HZ = 50.0

    def __init__(self, mini, envelope: Envelope, clamp: bool = True, speed_scale: float = 1.0):
        self.mini = mini
        self.env = envelope
        self.clamp_enabled = clamp
        self.speed_scale = speed_scale
        self.lock = threading.RLock()
        start = read_current_params(mini)
        self.sent = dict(start)          # last pose actually sent
        self.goal = dict(start)          # what we want right now
        self.clipped = False
        self.frozen = False
        self.motions = []                # [(keys, fn)]: fn(now) -> partial goal dict, or None when done
        self.recording = None            # list of (t, params) while recording
        self.error = None
        self._stop = threading.Event()
        self._t0 = time.monotonic()
        mini.enable_motors()             # pins targets to present pose first (SDK behaviour)
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    # ---- public
    def set_goal(self, p: dict):
        with self.lock:
            self.goal.update({k: float(v) for k, v in p.items() if k in KEYS})

    def add_motion(self, fn):
        """Start a motion. Any running motion that touches the same keys is replaced,
        so a head move and an antenna move can run at the same time."""
        keys = set(getattr(fn, "keys", KEYS))
        with self.lock:
            self.motions = [(k, f) for k, f in self.motions if not (k & keys)]
            self.motions.append((keys, fn))
            self.frozen = False

    def clear_motions(self):
        with self.lock:
            self.motions = []

    def freeze(self):
        with self.lock:
            self.motions = []
            self.goal = dict(self.sent)
            self.frozen = True

    def unfreeze(self):
        with self.lock:
            self.frozen = False

    def stop(self):
        self._stop.set()
        self.thread.join(timeout=1.0)

    # ---- loop
    def _limit_speed(self, target: dict, dt: float) -> dict:
        s = self.env.speed
        k = self.speed_scale
        if time.monotonic() - self._t0 < 4.0:   # first seconds after connecting: move gently
            k *= 0.25
        caps = {}
        for a in HEAD_ROT:
            caps[a] = s["rot_deg_s"] * k * dt
        for a in HEAD_POS:
            caps[a] = s["pos_mm_s"] * k * dt
        for a in ANT:
            caps[a] = s["ant_deg_s"] * k * dt
        caps["body"] = s["body_deg_s"] * k * dt
        out = {}
        for a in KEYS:
            d = target[a] - self.sent[a]
            out[a] = self.sent[a] + max(-caps[a], min(caps[a], d))
        return out

    def _run(self):
        period = 1.0 / self.HZ
        last = time.monotonic()
        while not self._stop.is_set():
            now = time.monotonic()
            dt = min(0.1, now - last)
            last = now
            try:
                with self.lock:
                    if not self.frozen:
                        alive = []
                        for keys, fn in self.motions:
                            g = fn(now)
                            if g is not None:
                                self.goal.update(g)
                                alive.append((keys, fn))
                        self.motions = alive
                    goal = dict(self.goal)
                    if self.clamp_enabled:
                        goal, self.clipped = self.env.clamp(goal)
                    else:
                        self.clipped = False
                    nxt = self._limit_speed(goal, dt)
                    self.sent = nxt
                    if self.recording is not None:
                        self.recording.append((now, dict(nxt)))
                self.mini.set_target(
                    head=params_to_head(nxt),
                    antennas=[math.radians(nxt["ant_r"]), math.radians(nxt["ant_l"])],
                    body_yaw=math.radians(nxt["body"]),
                )
                self.error = None
            except Exception as e:  # keep looping; surface the error to the UI
                self.error = repr(e)
            time.sleep(max(0.0, period - (time.monotonic() - now)))


# --------------------------------------------------------------------------- motion players
def ease(u: float) -> float:
    """min-jerk 0..1"""
    u = min(1.0, max(0.0, u))
    return u * u * u * (10 - 15 * u + 6 * u * u)


def make_goto(start: dict, target: dict, duration: float, t0: float):
    """on_tick fn moving only the keys present in target, min-jerk over duration."""
    keys = [k for k in target if k in KEYS]
    s = {k: start[k] for k in keys}
    final = {k: float(target[k]) for k in keys}
    duration = max(0.05, duration)

    def tick(now):
        u = (now - t0) / duration
        if u >= 1.0:
            if tick.sent_final:
                return None
            tick.sent_final = True
            return final
        e = ease(u)
        return {k: s[k] + (final[k] - s[k]) * e for k in keys}

    tick.sent_final = False
    tick.duration = duration
    tick.keys = set(keys)
    return tick


def make_keyframes(base: dict, frames: list, t0: float, relative: bool = True, scale: float = 1.0):
    """frames: [{"t": sec, "roll": .., ...}] offsets (relative=True) or absolute values.
    Missing keys in a frame = 0 offset (relative) or base value (absolute). Smooth between frames."""
    frames = sorted(frames, key=lambda f: f["t"])
    keys = sorted({k for f in frames for k in f if k in KEYS})
    dur = frames[-1]["t"]

    def val(f, k):
        if relative:
            return base[k] + scale * f.get(k, 0.0)
        return base[k] + scale * (f.get(k, base[k]) - base[k])

    def tick(now):
        t = now - t0
        if t >= dur:
            if tick.sent_final:
                return None
            tick.sent_final = True
            return {k: val(frames[-1], k) for k in keys}
        i = 0
        while i + 1 < len(frames) and frames[i + 1]["t"] <= t:
            i += 1
        a, b = frames[i], frames[min(i + 1, len(frames) - 1)]
        span = max(1e-6, b["t"] - a["t"])
        u = ease((t - a["t"]) / span)
        return {k: val(a, k) + (val(b, k) - val(a, k)) * u for k in keys}

    tick.sent_final = False
    tick.duration = dur
    tick.keys = set(keys)
    return tick


def make_clip(frames: list, t0: float, base: dict | None = None, relative: bool = False,
              scale: float = 1.0, speed: float = 1.0):
    """frames: [(t, params)] absolute recorded poses. relative=True plays the clip's motion
    as offsets from its first frame, added to `base` (keeps the current eyeline)."""
    ts = [f[0] - frames[0][0] for f in frames]
    ps = [f[1] for f in frames]
    first = ps[0]
    dur = ts[-1] / speed

    def at(i):
        p = ps[i]
        if relative and base is not None:
            return {k: base[k] + scale * (p[k] - first[k]) for k in KEYS}
        if scale != 1.0:
            return {k: scale * p[k] for k in KEYS}
        return dict(p)

    def tick(now):
        t = (now - t0) * speed
        if t >= ts[-1]:
            if tick.sent_final:
                return None
            tick.sent_final = True
            return at(len(ps) - 1)
        # binary search
        lo, hi = 0, len(ts) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if ts[m] <= t:
                lo = m
            else:
                hi = m
        u = (t - ts[lo]) / max(1e-6, ts[hi] - ts[lo])
        a, b = at(lo), at(hi)
        return {k: a[k] + (b[k] - a[k]) * u for k in KEYS}

    tick.sent_final = False
    tick.duration = dur
    tick.keys = set(KEYS)
    return tick


# --------------------------------------------------------------------------- clip IO
def load_clip(path: Path):
    """Reads our own clip format or Pollen/Marionette emotions format -> [(t, params)]."""
    d = json.loads(Path(path).read_text())
    if "frames" in d:  # ours
        return [(f["t"], {k: float(f["p"].get(k, 0.0)) for k in KEYS}) for f in d["frames"]]
    if "set_target_data" in d:  # Pollen emotions / Marionette
        out = []
        for t, fr in zip(d["time"], d["set_target_data"]):
            p = head_to_params(np.array(fr["head"], dtype=float).reshape(4, 4))
            ant = fr.get("antennas", [math.radians(-10), math.radians(10)])
            p["ant_r"], p["ant_l"] = math.degrees(ant[0]), math.degrees(ant[1])
            p["body"] = math.degrees(fr.get("body_yaw", 0.0) or 0.0)
            out.append((float(t), p))
        return out
    raise ValueError(f"Unknown clip format: {path}")


def save_clip(path: Path, frames, description=""):
    t0 = frames[0][0]
    d = {"description": description, "frames": [{"t": round(t - t0, 4), "p": {k: round(p[k], 3) for k in KEYS}} for t, p in frames]}
    Path(path).write_text(json.dumps(d))
