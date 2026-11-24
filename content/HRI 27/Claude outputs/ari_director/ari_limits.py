#!/usr/bin/env python3
"""Ari limits: jog the new head slowly, find where it gets close to the body, save the envelope.

Run (robot on, daemon running, nothing else controlling the robot):
    python ari_limits.py            # real robot
    python ari_limits.py --mock     # dry run without the robot

Keys
  1 pitch  2 roll  3 yaw  4 z  5 x  6 y  7 antenna R  8 antenna L  9 body yaw
  c        cycle combo mode (pitch-down+roll, pitch-up+roll, pitch-down+z-down, roll+z-down)
  n        in combo mode: flip roll side
  . or ->  step +        , or <-  step -
  [ ]      smaller / bigger step (0.5, 1, 2, 5)
  s        SAVE: current position = limit for this axis side (backs off a little automatically)
           in combo mode: saves the combo limit (calibrate the single axes FIRST)
  0        bring this axis back to 0       h  home (everything to neutral)
  v        verify sweep, slow              V  verify sweep, show speed
  space    FREEZE / unfreeze (holds pose; never goes limp)
  p        print the envelope              w  write ari_limits.json now
  q        home, save, quit

Rule of thumb: stop at a visible gap of ~3 mm between head/visor and body, then press s.
Watch the camera and mic cables at every extreme.
"""

from __future__ import annotations

import argparse
import math
import os
import sys
import termios
import threading
import time
import tty

from common import HARD, KEYS, LIMITS_PATH, Driver, Envelope, connect, make_goto, zero_params

AXES = {"1": "pitch", "2": "roll", "3": "yaw", "4": "z", "5": "x", "6": "y", "7": "ant_r", "8": "ant_l", "9": "body"}
GROUP = {"pitch": "rot", "roll": "rot", "yaw": "rot", "x": "pos", "y": "pos", "z": "pos",
         "ant_r": "ant", "ant_l": "ant", "body": "body"}
MIN_BACKOFF = {"rot": 1.5, "pos": 1.0, "ant": 5.0, "body": 3.0}
STEPS = [0.5, 1.0, 2.0, 5.0]
NEUTRAL = {**zero_params(), "ant_r": -10.0, "ant_l": 10.0}
HEAD_KEYS = ["x", "y", "z", "roll", "pitch", "yaw", "body"]
HEAD_NEUTRAL = {k: NEUTRAL[k] for k in HEAD_KEYS}  # home never moves the antennas


def getch():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x1b":
            ch += sys.stdin.read(2)
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


def out(msg=""):
    sys.stdout.write("\r\x1b[K" + msg + "\r\n")
    sys.stdout.flush()


class Jog:
    def __init__(self, mock: bool):
        self.mini = connect(mock)
        self.env = Envelope.load()                    # the envelope being calibrated
        jog_env = Envelope({"axes": {k: list(v) for k, v in HARD.items()}, "combos": [],
                            "max_speed": {"rot_deg_s": 25, "pos_mm_s": 15, "ant_deg_s": 60, "body_deg_s": 20}})
        self.drv = Driver(self.mini, jog_env, clamp=True)   # jog obeys only the HARD ceiling, slowly
        self.axis = "pitch"
        self.combo = None   # index into env.data["combos"]
        self.roll_sign = 1.0
        self.step_i = 1
        self.pos = dict(self.drv.sent)
        self.abort = threading.Event()

    # ---------------------------------------------------------------- helpers
    @property
    def step(self):
        return STEPS[self.step_i]

    def goto(self, target, dur=None, block=True):
        target = {k: max(HARD[k][0], min(HARD[k][1], float(v))) for k, v in target.items()}
        start = dict(self.drv.sent)
        if dur is None:
            d = max(abs(target.get(k, start[k]) - start[k]) for k in KEYS)
            dur = max(0.8, d / 15.0)
        self.drv.add_motion(make_goto(start, target, dur, time.monotonic()))
        self.pos.update(target)
        if block:
            t_end = time.monotonic() + dur + 0.3
            while time.monotonic() < t_end and not self.abort.is_set():
                time.sleep(0.02)

    def nudge(self, sign):
        if self.combo is None:
            v = self.pos[self.axis] + sign * self.step
            lo, hi = HARD[self.axis]
            v = max(lo, min(hi, v))
            self.goto({self.axis: v}, dur=0.35, block=False)
        else:
            c = self.env.data["combos"][self.combo]
            tgt = {}
            for t in c["terms"]:
                ax = t.rstrip("+-")
                lo, hi = self.env.axes[ax]
                if t.endswith("+"):
                    d = hi
                elif t.endswith("-"):
                    d = lo
                else:
                    d = hi if self.roll_sign > 0 else lo
                # move along the diagonal: each step = step% of each side's limit
                tgt[ax] = self.pos[ax] + sign * d * self.step / 20.0
            self.goto(tgt, dur=0.35, block=False)
        self.status()

    def save_limit(self):
        if self.combo is not None:
            c = self.env.data["combos"][self.combo]
            val = self.env.combo_value(self.pos, c)
            new = round(min(2.0, max(0.5, val * 0.9)), 3)
            meas = c.setdefault("measured", [])
            meas.append(new)
            c["limit"] = min(meas)
            out(f"SAVED combo {c['name']}: limit {c['limit']} (measured {meas})")
            return
        v = self.pos[self.axis]
        if abs(v) < 0.5:
            out("Move away from 0 first (the side you move to is the side that gets saved).")
            return
        back = max(abs(v) * 0.08, MIN_BACKOFF[GROUP[self.axis]])
        saved = round(v - math.copysign(back, v), 2)
        side = 1 if v > 0 else 0
        self.env.axes[self.axis][side] = saved
        self.env.data["calibrated"] = True
        out(f"SAVED {self.axis} {'max' if side else 'min'} = {saved} (touched/stopped at {v:.1f})")

    def status(self):
        p = self.pos
        if self.combo is None:
            lo, hi = self.env.axes[self.axis]
            out(f"[{self.axis}] = {p[self.axis]:+7.2f}   step {self.step}   saved range [{lo}, {hi}]   "
                f"{'FROZEN' if self.drv.frozen else ''}")
        else:
            c = self.env.data["combos"][self.combo]
            terms = "  ".join(f"{t.rstrip('+-')}={p[t.rstrip('+-')]:+.1f}" for t in c["terms"])
            out(f"[combo {c['name']}{' roll' + ('+' if self.roll_sign > 0 else '-') if 'roll' in c['terms'] else ''}] "
                f"{terms}   value {self.env.combo_value(p, c):.2f} (limit {c['limit']})   step {self.step}")

    def print_env(self):
        for k in KEYS:
            out(f"  {k:6s} {self.env.axes[k]}")
        for c in self.env.data["combos"]:
            out(f"  combo {c['name']:20s} limit {c['limit']}")

    # ---------------------------------------------------------------- sweep
    def sweep(self, fast=False):
        self.abort.clear()
        env = self.env
        speed = 1.0 if fast else 0.4
        out("SWEEP: space to freeze. Targets are clamped by the SAVED envelope.")
        targets = []
        for ax in ["pitch", "roll", "yaw", "z", "x", "y"]:
            lo, hi = env.axes[ax]
            targets += [(f"{ax} max", {ax: hi}), ("home", {}), (f"{ax} min", {ax: lo}), ("home", {})]
        for c in env.data["combos"]:
            raw = dict(self.drv.sent)
            raw.update(HEAD_NEUTRAL)
            for t in c["terms"]:
                ax = t.rstrip("+-")
                lo, hi = env.axes[ax]
                raw[ax] = lo if t.endswith("-") else hi
            q, _ = env.clamp(raw)
            targets += [(f"corner {c['name']}", {k: q[k] for k in KEYS if k not in ("ant_r", "ant_l")}), ("home", {})]
            if "roll" in c["terms"]:
                raw["roll"] = env.axes["roll"][0]
                q, _ = env.clamp(raw)
                targets += [(f"corner {c['name']} (roll-)", {k: q[k] for k in KEYS if k not in ("ant_r", "ant_l")}), ("home", {})]
        for name, t in targets:
            if self.abort.is_set():
                out("sweep stopped")
                return
            goal = dict(self.drv.sent)
            goal.update(HEAD_NEUTRAL)
            goal.update(t)
            ant = (goal["ant_r"], goal["ant_l"])
            goal, _ = env.clamp(goal)
            goal["ant_r"], goal["ant_l"] = ant   # sweep never moves the antennas
            out(f"  -> {name}")
            d = max(abs(goal[k] - self.drv.sent[k]) for k in ("pitch", "roll", "yaw", "x", "y", "z"))
            self.goto(goal, dur=max(0.5, d / (40.0 * speed)))
            time.sleep(0.3 if fast else 0.8)
        out("sweep done")

    # ---------------------------------------------------------------- main loop
    def run(self):
        out(__doc__)
        out("Moving to neutral slowly...")
        self.goto(dict(HEAD_NEUTRAL), dur=3.0)
        self.status()
        sweep_thread = None
        while True:
            ch = getch()
            if ch in ("q", "\x03"):
                break
            if ch == " ":
                if self.drv.frozen:
                    self.drv.unfreeze()
                    out("unfrozen")
                else:
                    self.abort.set()
                    self.drv.freeze()
                    self.pos = dict(self.drv.sent)
                    out("FROZEN (holding). Space again to continue.")
                continue
            if sweep_thread and sweep_thread.is_alive():
                out("sweep running - space to stop it")
                continue
            if ch in AXES:
                self.axis, self.combo = AXES[ch], None
                self.status()
            elif ch == "c":
                n = len(self.env.data["combos"])
                self.combo = 0 if self.combo is None else (self.combo + 1) % n
                self.status()
            elif ch == "n":
                self.roll_sign *= -1
                self.status()
            elif ch in (".", "\x1b[C", "\x1b[A", "="):
                self.nudge(+1)
            elif ch in (",", "\x1b[D", "\x1b[B", "-"):
                self.nudge(-1)
            elif ch == "[":
                self.step_i = max(0, self.step_i - 1)
                self.status()
            elif ch == "]":
                self.step_i = min(len(STEPS) - 1, self.step_i + 1)
                self.status()
            elif ch == "s":
                self.save_limit()
            elif ch == "0":
                if self.combo is None:
                    self.goto({self.axis: NEUTRAL[self.axis] if self.axis in HEAD_KEYS else self.pos[self.axis]})
                self.status()
            elif ch == "h":
                self.goto(dict(HEAD_NEUTRAL))
                self.status()
            elif ch in ("v", "V"):
                sweep_thread = threading.Thread(target=self.sweep, kwargs={"fast": ch == "V"}, daemon=True)
                sweep_thread.start()
            elif ch == "p":
                self.print_env()
            elif ch == "w":
                self.env.save()
                out(f"wrote {LIMITS_PATH}")
        out("Going home and saving...")
        self.abort.set()
        time.sleep(0.1)
        self.abort.clear()
        self.drv.unfreeze()
        self.goto(dict(HEAD_NEUTRAL), dur=2.5)
        self.env.save()
        out(f"wrote {LIMITS_PATH}")
        self.drv.stop()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mock", action="store_true")
    a = ap.parse_args()
    if not sys.stdin.isatty():
        print("Run this in a Terminal window.")
        sys.exit(1)
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    Jog(a.mock).run()
