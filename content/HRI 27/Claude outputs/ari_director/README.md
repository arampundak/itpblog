# Ari shoot tools (16/11)

Three scripts, one safety rule: **everything that moves Ari goes through `common.Driver`**, which
clamps each target to the envelope you measured (`ari_limits.json`) and then to a speed limit.
FREEZE holds the pose. Nothing here ever turns the motors off (a limp head drops onto the body).

| File | What it is |
|---|---|
| `ari_limits.py` | Terminal jog tool. Measure where the new head gets close to the body, save the envelope, run a sweep test |
| `director.py` | Web page for the shoot: Brief 9 as cues, poses, gestures, lines, puppet pad / gamepad, record takes, Pollen emotions |
| `make_lines.py` | Generates F1–F16 in Ari's voice (Qwen3-TTS CustomVoice, speaker "Aiden" by default), 3 takes each |
| `script.json` | Scenes and cues (Brief 9). Edit freely, press **Reload files** in the Director |
| `poses.json` | Poses, gestures, macros (cue sheet keys 0–8). Poses are placeholders until you teach them on set |

## 0. Setup (5 min)
Use the venv that already has `reachy_mini` (your conversation app venv):
```bash
cd ~/"Documents/NYU/itpblog/content/HRI 27/Claude outputs/ari_director"
source ~/dev/aaram-v1/.venv/bin/activate
python director.py --mock          # rehearse the UI with no robot: http://localhost:8765
```
Only one program may drive the robot. Quit the conversation app and Marionette before running these.

## 1. Before power: by hand (10 min)
- Motors off, hold the head and move it through every extreme: full tilt each way, nose down, nose up, lowest position. Feel where the visor or shell touches the body.
- **Lowest position = the stock sleep pose.** Stock `goto_sleep` (the daemon runs it when the robot is turned off in the desktop app) drops the head 44 mm, pulls it back 21 mm and pitches ~24 deg nose down, antennas to about ±175 deg. If the new head can't sit there freely, **do not press Off in the desktop app**. Use the Director's *Sleep* button, or run the daemon from Terminal with:
  `reachy-mini-daemon --no-wake-up-on-start --no-goto-sleep-on-stop` (desktop app closed).
- Cables: camera and mic flex must have slack at every extreme.
- Antennas: if the motors now sit inside the head, check what they can hit. The default envelope keeps them within -30..+30 deg until you calibrate keys 7 and 8.

## 2. Measure the envelope (20–30 min)
```bash
python ari_limits.py
```
- One axis at a time (1 pitch, 2 roll, 3 yaw, 4 z, 5 x, 6 y, 7/8 antennas, 9 body). `.`/`,` step, `[` `]` step size.
- Stop at a visible ~3 mm gap, press `s`. It backs off a little more by itself. Do both sides of each axis.
- Then the corners: `c` cycles the combos (nose-down + tilt, nose-up + tilt, nose-down + lower, tilt + lower), `n` flips the tilt side. Step until the gap, `s`. **Single axes first**, combos second.
- `v` = slow sweep through every limit and corner, `V` = same at show speed. Space freezes. `q` saves and quits.

## 3. Lines (15 min, can run in parallel on another Mac)
```bash
pip install -U mlx-audio
python make_lines.py --voice Aiden          # use the voice Ari is set to in the conversation app
python make_lines.py --only F6 --takes 5    # redo one
```
Pick takes in the Director (Lines panel: play through Ari, then **use**). The fallback is the Qwen3-TTS demo on Hugging Face (CustomVoice tab, same speaker), saving the files as `lines/F1.wav` etc.

## 4. On set
```bash
python director.py --lan     # prints a URL for your phone (same Wi-Fi)
```
1. **Teach the poses at the tape marks**: Puppet ON, put the head where Ari should look at D's mark, choose `look_D`, **Save pose**. Repeat for `look_bed`, `look_computer`, `look_friend`, `sleep_head`, `neutral`.
2. Pick a scene, **Reset scene** (goes to its start pose), then **Space** on each line of dialogue. The cue list shows what each press does.
3. Keys: Space next cue · r again · Esc FREEZE · 0–8 moves · t tilt · n nod · p puppet · s stop audio.
4. Gamepad (Puppet ON): left stick look, right stick tilt/height, LB/RB antennas, A next cue, B freeze, X nod, Y tilt.
5. Record a puppeteered take (REC → STOP + SAVE), then use it in `script.json` as `{"clip": "name"}`. Marionette recordings (JSON) go into `clips/` and play the same way.
6. LIMIT lights up when a move is being clamped. That's fine, but if it shows on a hero move, teach that pose a bit closer to center.

## Notes
- Default envelope before calibration is small (pitch/roll ±12 deg, yaw ±35, z ±6 mm). The Director shows "not calibrated" until you've saved limits.
- Speech wobble (the SDK's audio-reactive head motion) is on by default; toggle it in the header.
- Pollen's emotion moves were made for the stock head: they play relative to the current pose, scaled 0.6, and clamped.

## Startup at the shop (tested 16/11)
Desktop app closed. Every new Terminal window: `source ~/dev/aaram-v1/.venv/bin/activate` first.
1. Power, then USB.
2. **Terminal 1 (daemon):** `reachy-mini-daemon --no-wake-up-on-start --no-goto-sleep-on-stop` → wait for "Daemon started successfully".
3. **Terminal 3 (voice, optional for type-to-say):** `source ~/ari_tts/bin/activate`, `cd` here, `python make_lines.py --serve 8766`.
4. **Terminal 2 (director):** `cd` here, `python director.py` (add `--lan` for the phone). Open http://localhost:8765, press 1 (Wake).
5. Live Ari instead: stop the Director, then `cd ~/dev/aaram-v1 && reachy-mini-conversation-app --no-camera`. Never both at once.

## Shutting down to move Ari

**Dec 1, 2026: the sleep-pose patch is GONE from `~/dev/aaram-v1/.venv` (no `*.orig_pollen` files), so `ari_off.py` now runs Pollen's stock sleep and can drive the visor head into the body. Don't use it until the patch is restored. Shut down instead: Director **Sleep (0)** -> Ctrl+C the Director -> Ctrl+C the daemon -> hold the head while you unplug power, then USB.**
Stop the Director / conversation app, then `python ari_off.py` (sleeps, motors off), then Ctrl+C the daemon, unplug power, then USB.
Never use the desktop app's Off: it still has Pollen's stock sleep, which drives this head into the body.

## What was changed in Ari's venv (16/11)
Sleep pose patched for the new head in `reachy_mini/reachy_mini.py` and `reachy_mini/daemon/backend/abstract.py`
(head z -34 mm level; antennas right +175, left -175). Originals: `*.orig_pollen`. `uv sync` / reinstall undoes it.
