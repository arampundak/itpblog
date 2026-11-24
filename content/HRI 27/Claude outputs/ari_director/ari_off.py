#!/usr/bin/env python3
"""Put Ari to sleep (the new-head sleep pose) and let the motors go, so you can
stop the daemon and unplug. Run with nothing else controlling the robot."""
import time
from reachy_mini import ReachyMini

with ReachyMini() as m:
    m.enable_motors()
    m.goto_sleep()          # patched pose: head 34 mm down, level; antennas folded
    time.sleep(0.5)
    m.disable_motors()      # head settles the last few mm onto the body
    print("Ari is asleep and limp. Now: Ctrl+C the daemon (Terminal 1), unplug power, then USB.")
