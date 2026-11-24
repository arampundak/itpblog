#!/usr/bin/env python3
"""Ari Director: run the shoot script, trigger poses/gestures/lines, puppeteer live, record takes.

    python director.py              # real robot, http://localhost:8765
    python director.py --mock       # rehearse without the robot
    python director.py --lan        # also reachable from your phone on the same Wi-Fi

Everything that moves the robot goes through common.Driver: the envelope from ari_limits.json,
then a speed limit. Freeze holds the pose; it never turns the motors off.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import socket
import threading
import time
import wave
from pathlib import Path

import uvicorn
from fastapi import Body, FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse, JSONResponse

from common import (KEYS, Driver, Envelope, connect, load_clip, make_clip, make_goto, make_keyframes,
                    save_clip)

HERE = Path(__file__).resolve().parent
LINES = HERE / "lines"
TAKES = LINES / "takes"
LIVE = LINES / "live"
CLIPS = HERE / "clips"
POSES_PATH = HERE / "poses.json"
SCRIPT_PATH = HERE / "script.json"
for d in (LINES, TAKES, LIVE, CLIPS):
    d.mkdir(parents=True, exist_ok=True)

app = FastAPI()
S: dict = {}  # global state, filled in main()


# =========================================================================== helpers
def wav_duration(path: Path) -> float | None:
    try:
        with wave.open(str(path)) as w:
            return w.getnframes() / float(w.getframerate())
    except Exception:
        return None


def make_silence():
    p = LINES / "_silence.wav"
    if not p.exists():
        with wave.open(str(p), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(16000)
            w.writeframes(b"\x00\x00" * 1600)
    return p


def log(msg):
    S["log"].append(f"{time.strftime('%H:%M:%S')}  {msg}")
    S["log"] = S["log"][-60:]
    print(msg)
    try:
        with open(HERE / "director.log", "a") as f:
            f.write(f"{time.strftime('%H:%M:%S')}  {msg}\n")
    except Exception:
        pass


def load_json(p: Path, default):
    return json.loads(p.read_text()) if p.exists() else default


def save_poses():
    POSES_PATH.write_text(json.dumps(S["poses_file"], indent=2))


# =========================================================================== actions
def play_line(line_id: str, path: Path | None = None) -> float:
    p = path or (LINES / f"{line_id}.wav")
    if not p.exists():
        log(f"line {line_id}: no file {p.name} (run make_lines.py)")
        return 0.0
    def _play():
        try:
            S["mini"].media.play_sound(str(p))
        except Exception as e:
            log(f"audio error: {e!r}")
    threading.Thread(target=_play, daemon=True).start()
    d = wav_duration(p) or 0.0
    S["speaking_until"] = time.monotonic() + d
    log(f"say {line_id} ({d:.1f}s)")
    return d


def stop_audio():
    def _stop():
        try:
            S["mini"].media.play_sound(str(make_silence()))
        except Exception as e:
            log(f"audio error: {e!r}")
    threading.Thread(target=_stop, daemon=True).start()
    S["speaking_until"] = 0


def start_motion(tick):
    drv: Driver = S["drv"]
    S["puppet"] = False
    drv.add_motion(tick)
    return getattr(tick, "duration", 0.0)


def go_pose(name: str, dur: float | None = None) -> float:
    pose = S["poses_file"]["poses"].get(name)
    if pose is None:
        log(f"no pose '{name}'")
        return 0.0
    tgt = {k: v for k, v in pose.items() if k in KEYS}
    drv: Driver = S["drv"]
    if dur is None:
        dur = S["poses_file"].get("durations", {}).get(name, 1.0)
    log(f"pose {name} ({dur:.1f}s)")
    return start_motion(make_goto(dict(drv.sent), tgt, dur, time.monotonic()))


def do_gesture(name: str, scale: float = 1.0) -> float:
    g = S["poses_file"]["gestures"].get(name)
    if g is None:
        log(f"no gesture '{name}'")
        return 0.0
    drv: Driver = S["drv"]
    log(f"gesture {name} x{scale}")
    return start_motion(make_keyframes(dict(drv.sent), g["frames"], time.monotonic(), relative=True, scale=scale))


def play_clip_frames(frames, label, relative, scale=1.0, speed=1.0) -> float:
    drv: Driver = S["drv"]
    log(f"clip {label} rel={relative} x{scale} speed {speed}")
    return start_motion(make_clip(frames, time.monotonic(), base=dict(drv.sent), relative=relative,
                                  scale=scale, speed=speed))


def play_clip(name, relative=True, scale=1.0, speed=1.0) -> float:
    p = CLIPS / f"{name}.json"
    if not p.exists():
        log(f"no clip {name}")
        return 0.0
    return play_clip_frames(load_clip(p), name, relative, scale, speed)


def play_emotion(name, scale=0.6, relative=True) -> float:
    lib = S.get("emotions")
    if lib is None:
        log("emotions library not loaded")
        return 0.0
    from common import head_to_params
    import numpy as np
    mv = lib.moves[name]
    frames = []
    for t, fr in zip(mv["time"], mv["set_target_data"]):
        p = head_to_params(np.array(fr["head"], dtype=float).reshape(4, 4))
        ant = fr.get("antennas", [-0.1745, 0.1745])
        p["ant_r"], p["ant_l"] = math.degrees(ant[0]), math.degrees(ant[1])
        p["body"] = 0.0  # never let a library move swing the body
        frames.append((float(t), p))
    return play_clip_frames(frames, f"emotion:{name}", relative, scale)


# =========================================================================== cue runner
def expand(steps: list, depth: int = 0) -> list:
    out = []
    for st in steps:
        if "macro" in st and depth < 5:
            m = next((m for m in S["poses_file"].get("macros", []) if m["name"] == st["macro"]), None)
            if m is None:
                log(f"no macro '{st['macro']}'")
                continue
            out.extend(expand(m["steps"], depth + 1))
        else:
            out.append(st)
    return out


def run_steps(steps: list, label: str):
    S["gen"] += 1
    my = S["gen"]
    steps = expand(steps)

    def alive():
        return S["gen"] == my

    def sleep(sec):
        end = time.monotonic() + sec
        while time.monotonic() < end:
            if not alive():
                return False
            time.sleep(0.01)
        return True

    def worker():
        S["running"] = label
        for st in steps:
            if not alive():
                return
            if "wait" in st and len(st) == 1:
                if not sleep(float(st["wait"])):
                    return
                continue
            if st.get("before"):
                if not sleep(float(st["before"])):
                    return
            d = 0.0
            block = True
            if "say" in st:
                d = play_line(st["say"])
                block = bool(st.get("block", False))
            elif "pose" in st:
                d = go_pose(st["pose"], st.get("dur"))
            elif "gesture" in st:
                d = do_gesture(st["gesture"], float(st.get("scale", 1.0)))
            elif "clip" in st:
                d = play_clip(st["clip"], st.get("relative", True), float(st.get("scale", 1.0)), float(st.get("speed", 1.0)))
            elif "emotion" in st:
                d = play_emotion(st["emotion"], float(st.get("scale", 0.6)))
            if st.get("async"):
                block = False
            if block and d > 0 and not sleep(d):
                return
        if alive():
            S["running"] = None

    threading.Thread(target=worker, daemon=True).start()


def current_scene():
    return S["script"]["scenes"][S["scene_i"]]


def run_cue(scene_i: int, cue_i: int):
    sc = S["script"]["scenes"][scene_i]
    if not (0 <= cue_i < len(sc["cues"])):
        return
    cue = sc["cues"][cue_i]
    S["scene_i"], S["cue_i"] = scene_i, cue_i
    log(f"CUE {sc['id']}.{cue_i + 1}: {cue.get('label', '')}")
    run_steps(cue["steps"], f"{sc['id']}.{cue_i + 1}")
    S["next_i"] = cue_i + 1


def reset_scene(scene_i: int):
    sc = S["script"]["scenes"][scene_i]
    S["scene_i"], S["cue_i"], S["next_i"] = scene_i, -1, 0
    stop_audio()
    log(f"SCENE {sc['id']} {sc['name']}: reset")
    run_steps(sc.get("start", []), f"{sc['id']} start")


# =========================================================================== API
@app.get("/")
def index():
    return FileResponse(HERE / "static" / "index.html")


@app.get("/api/state")
def state():
    drv: Driver = S["drv"]
    lines = {}
    for lid, text in S["script"]["lines"].items():
        p = LINES / f"{lid}.wav"
        takes = sorted(x.name for x in TAKES.glob(f"{lid}_take*.wav"))
        lines[lid] = {"text": text, "ready": p.exists(), "dur": wav_duration(p) if p.exists() else None,
                      "takes": takes}
    env: Envelope = drv.env
    return {
        "scenes": [{"id": s["id"], "name": s["name"], "cues": [c.get("label", "") for c in s["cues"]]}
                   for s in S["script"]["scenes"]],
        "scene_i": S["scene_i"], "cue_i": S["cue_i"], "next_i": S["next_i"],
        "running": S["running"],
        "poses": list(S["poses_file"]["poses"].keys()),
        "gestures": list(S["poses_file"]["gestures"].keys()),
        "macros": [{"key": m.get("key", ""), "name": m["name"]} for m in S["poses_file"].get("macros", [])],
        "lines": lines,
        "clips": sorted(p.stem for p in CLIPS.glob("*.json")),
        "emotions": sorted(S["emotions"].list_moves()) if S.get("emotions") else [],
        "sent": {k: round(v, 1) for k, v in drv.sent.items()},
        "clipped": drv.clipped, "frozen": drv.frozen, "error": drv.error,
        "recording": drv.recording is not None, "puppet": S["puppet"],
        "speed_scale": drv.speed_scale, "wobble": S["wobble"],
        "limits": env.axes, "calibrated": env.data.get("calibrated", False),
        "speaking": time.monotonic() < S.get("speaking_until", 0),
        "log": S["log"][-12:], "mock": S["mock"],
    }


@app.post("/api/next")
def api_next():
    sc = current_scene()
    if S["next_i"] < len(sc["cues"]):
        run_cue(S["scene_i"], S["next_i"])
    else:
        log("end of scene (pick the next scene)")
    return {"ok": True}


@app.post("/api/again")
def api_again():
    if S["cue_i"] >= 0:
        run_cue(S["scene_i"], S["cue_i"])
    return {"ok": True}


@app.post("/api/cue")
def api_cue(scene: int = Body(...), cue: int = Body(...)):
    run_cue(scene, cue)
    return {"ok": True}


@app.post("/api/scene")
def api_scene(scene: int = Body(..., embed=True)):
    reset_scene(scene)
    return {"ok": True}


@app.post("/api/pose")
def api_pose(name: str = Body(...), dur: float | None = Body(None)):
    S["gen"] += 1
    go_pose(name, dur)
    return {"ok": True}


@app.post("/api/pose/save")
def api_pose_save(name: str = Body(...), what: str = Body("auto")):
    drv: Driver = S["drv"]
    poses = S["poses_file"]["poses"]
    old = poses.get(name)
    if what == "head":
        keys = ["x", "y", "z", "roll", "pitch", "yaw", "body"]
    elif what == "antennas":
        keys = ["ant_r", "ant_l"]
    elif what == "all" or old is None:
        keys = KEYS
    else:  # keep the pose's existing key set
        keys = [k for k in old if k in KEYS]
    poses[name] = {k: round(drv.sent[k], 2) for k in keys}
    save_poses()
    log(f"saved pose {name}: {poses[name]}")
    return {"ok": True}


@app.post("/api/macro")
def api_macro(name: str = Body(..., embed=True)):
    run_steps([{"macro": name}], name)
    return {"ok": True}


@app.post("/api/gesture")
def api_gesture(name: str = Body(...), scale: float = Body(1.0)):
    S["gen"] += 1
    do_gesture(name, scale)
    return {"ok": True}


@app.post("/api/say")
def api_say(id: str = Body(..., embed=True)):
    play_line(id)
    return {"ok": True}


@app.post("/api/say_take")
def api_say_take(take: str = Body(..., embed=True)):
    play_line(take, TAKES / take)
    return {"ok": True}


@app.post("/api/line/select")
def api_line_select(id: str = Body(...), take: str = Body(...)):
    shutil.copyfile(TAKES / take, LINES / f"{id}.wav")
    log(f"{id} <- {take}")
    return {"ok": True}


@app.post("/api/stop_audio")
def api_stop_audio():
    stop_audio()
    return {"ok": True}


@app.post("/api/say_text")
def api_say_text(text: str = Body(..., embed=True)):
    """Type-to-say via the TTS server (make_lines.py --serve 8766, in the ari_tts venv)."""
    def worker():
        import urllib.parse
        import urllib.request
        try:
            log(f"TTS: '{text}' ...")
            url = "http://127.0.0.1:8766/say?" + urllib.parse.urlencode({"text": text, "voice": S["voice"]})
            with urllib.request.urlopen(url, timeout=60) as r:
                res = json.loads(r.read())
            if "path" not in res:
                log(f"TTS failed: {res}")
                return
            log(f"TTS ready in {res.get('secs')}s")
            play_line("live", Path(res["path"]))
        except Exception as e:
            log(f"TTS server not reachable ({e!r}). Start it: make_lines.py --serve 8766")
    threading.Thread(target=worker, daemon=True).start()
    return {"ok": True}


@app.post("/api/freeze")
def api_freeze():
    S["gen"] += 1
    S["puppet"] = False
    S["drv"].freeze()
    log("FREEZE")
    return {"ok": True}


@app.post("/api/unfreeze")
def api_unfreeze():
    S["drv"].unfreeze()
    log("unfrozen")
    return {"ok": True}


@app.post("/api/speed")
def api_speed(scale: float = Body(..., embed=True)):
    S["drv"].speed_scale = max(0.2, min(1.5, scale))
    return {"ok": True}


@app.post("/api/wobble")
def api_wobble(on: bool = Body(..., embed=True)):
    try:
        (S["mini"].enable_wobbling if on else S["mini"].disable_wobbling)()
        S["wobble"] = on
    except Exception as e:
        log(f"wobble: {e!r}")
    return {"ok": True}


@app.post("/api/clip")
def api_clip(name: str = Body(...), relative: bool = Body(True), scale: float = Body(1.0), speed: float = Body(1.0)):
    S["gen"] += 1
    play_clip(name, relative, scale, speed)
    return {"ok": True}


@app.post("/api/record/start")
def api_rec_start():
    S["drv"].recording = []
    log("REC started")
    return {"ok": True}


@app.post("/api/record/stop")
def api_rec_stop(name: str = Body(..., embed=True)):
    drv: Driver = S["drv"]
    frames, drv.recording = drv.recording, None
    if not frames or len(frames) < 5:
        log("REC: nothing recorded")
        return {"ok": False}
    safe = "".join(c for c in name if c.isalnum() or c in "-_") or f"take_{int(time.time())}"
    save_clip(CLIPS / f"{safe}.json", frames)
    log(f"REC saved clip {safe} ({frames[-1][0] - frames[0][0]:.1f}s)")
    return {"ok": True}


@app.post("/api/emotions/load")
def api_emotions_load():
    def worker():
        try:
            from reachy_mini.motion.recorded_move import RecordedMoves
            log("loading Pollen emotions library (first time downloads it)...")
            S["emotions"] = RecordedMoves("pollen-robotics/reachy-mini-emotions-library")
            log(f"emotions: {len(S['emotions'].list_moves())} moves")
        except Exception as e:
            log(f"emotions failed: {e!r}")
    threading.Thread(target=worker, daemon=True).start()
    return {"ok": True}


@app.post("/api/emotion")
def api_emotion(name: str = Body(...), scale: float = Body(0.6)):
    S["gen"] += 1
    play_emotion(name, scale)
    return {"ok": True}


@app.post("/api/reload")
def api_reload():
    S["script"] = load_json(SCRIPT_PATH, {"lines": {}, "scenes": []})
    S["poses_file"] = load_json(POSES_PATH, {})
    S["drv"].env = Envelope.load()
    log("reloaded script, poses, limits")
    return {"ok": True}


@app.websocket("/ws")
async def ws(sock: WebSocket):
    """Puppet stream: {"on": bool, "p": {key: value, ...}} at ~30 Hz."""
    await sock.accept()
    drv: Driver = S["drv"]
    try:
        while True:
            msg = await sock.receive_json()
            if msg.get("on"):
                if not S["puppet"]:
                    S["gen"] += 1
                    drv.clear_motions()
                    drv.unfreeze()
                    S["puppet"] = True
                drv.set_goal({k: v for k, v in msg.get("p", {}).items() if k in KEYS})
            elif S["puppet"]:
                S["puppet"] = False
    except WebSocketDisconnect:
        S["puppet"] = False


# =========================================================================== main
def patch_audio_leak():
    """SDK 1.12 on macOS: every play_sound() runs a Gst.DeviceMonitor to find the speaker and never
    stops it (stop() is skipped on macOS), leaking file handles until the process dies with
    'Too many open files'. Look the device up once and reuse it, and raise the open-file limit."""
    try:
        import resource
        soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
        resource.setrlimit(resource.RLIMIT_NOFILE, (min(max(soft, 10240), hard), hard))
    except Exception as e:
        print(f"(could not raise open-file limit: {e!r})")
    try:
        import reachy_mini.media.audio_gstreamer as ag
        orig = ag.get_audio_device
        cache = {}

        def cached(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            if key not in cache:
                cache[key] = orig(*args, **kwargs)
            return cache[key]

        ag.get_audio_device = cached
    except Exception as e:
        print(f"(audio leak patch not applied: {e!r})")


def main():
    patch_audio_leak()
    ap = argparse.ArgumentParser()
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--lan", action="store_true", help="listen on Wi-Fi too (phone remote)")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--voice", default="Aiden", help="Qwen3-TTS speaker for type-to-say")
    a = ap.parse_args()

    mini = connect(a.mock)
    env = Envelope.load()
    if not env.data.get("calibrated"):
        print("\n!! ari_limits.json not calibrated: using the small default envelope. Run ari_limits.py first.\n")
    S.update(mini=mini, drv=Driver(mini, env), mock=a.mock, voice=a.voice,
             script=load_json(SCRIPT_PATH, {"lines": {}, "scenes": []}),
             poses_file=load_json(POSES_PATH, {"poses": {}, "gestures": {}}),
             scene_i=0, cue_i=-1, next_i=0, gen=0, running=None, puppet=False, log=[], wobble=False,
             speaking_until=0)
    make_silence()
    try:
        mini.enable_wobbling()
        S["wobble"] = True
    except Exception as e:
        print(f"(speech wobble not available: {e!r})")

    host = "0.0.0.0" if a.lan else "127.0.0.1"
    print(f"\nAri Director: http://localhost:{a.port}")
    if a.lan:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            print(f"From your phone (same Wi-Fi): http://{s.getsockname()[0]}:{a.port}")
            s.close()
        except Exception:
            pass
    import faulthandler, traceback
    crash = open(HERE / "director_crash.log", "a")
    faulthandler.enable(crash)
    log("=== director started ===")
    try:
        uvicorn.run(app, host=host, port=a.port, log_level="warning")
    except BaseException as e:
        crash.write(time.strftime("%H:%M:%S ") + traceback.format_exc() + "\n")
        crash.flush()
        raise
    finally:
        log("=== director stopped ===")
        S["drv"].stop()


if __name__ == "__main__":
    main()
