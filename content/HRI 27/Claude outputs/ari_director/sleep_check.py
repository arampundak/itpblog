#!/usr/bin/env python3
"""Hand check of Pollen's sleep pose. Motors OFF: move the head (and antennas) by hand
toward the sleep pose and watch the numbers. Nothing here moves the robot.

Stock sleep pose (SDK 1.12, same as the daemon's goto_sleep):
  head: x -21 mm, z -44 mm, pitch +24.4 deg (nose down); antennas: right -175, left +175 deg
"""
import time
from common import connect, read_current_params

SLEEP = {"x": -21.0, "y": 0.0, "z": -44.0, "roll": 0.0, "pitch": 24.4, "yaw": 0.0}
SLEEP_ANT = {"ant_r": -174.8, "ant_l": 174.8}

m = connect()
print("Ctrl+C to stop. Move the head toward the sleep pose by hand.\n")
while True:
    p = read_current_params(m)
    d = {k: p[k] - SLEEP[k] for k in SLEEP}
    da = {k: p[k] - SLEEP_ANT[k] for k in SLEEP_ANT}
    head_ok = abs(d["x"]) < 3 and abs(d["z"]) < 3 and abs(d["pitch"]) < 3 and abs(d["roll"]) < 3
    ant_ok = all(abs(v) < 8 for v in da.values())
    print(f"x {p['x']:6.1f} (go {-d['x']:+5.1f})  z {p['z']:6.1f} (go {-d['z']:+5.1f})  "
          f"pitch {p['pitch']:5.1f} (go {-d['pitch']:+5.1f})  roll {p['roll']:5.1f}  yaw {p['yaw']:5.1f} | "
          f"antR {p['ant_r']:6.1f}  antL {p['ant_l']:6.1f}  "
          f"{'HEAD AT SLEEP POSE' if head_ok else ''} {'ANTENNAS AT SLEEP' if ant_ok else ''}")
    time.sleep(0.3)
