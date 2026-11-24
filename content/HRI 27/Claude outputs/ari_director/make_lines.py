#!/usr/bin/env python3
"""Generate Ari's scripted lines in Ari's live voice (Qwen3-TTS CustomVoice, same model family and
speaker the conversation app uses on the Hugging Face backend; the app's default speaker is "Aiden").

Runs locally on Apple Silicon with MLX. One-time install, in the same venv:
    pip install -U mlx-audio

    python make_lines.py                    # all lines in script.json, 3 takes each
    python make_lines.py --only F6 F12      # redo some lines
    python make_lines.py --takes 5 --instruct "warm, calm, clear, like a patient teacher"
    python make_lines.py --say "Hello there"   # quick test, plays nothing, writes lines/live/test.wav

Takes go to lines/takes/F6_take1.wav ...; the first take is copied to lines/F6.wav if none is chosen
yet. Pick a different take from the Director (Lines panel) or copy the file yourself.
TTS is random: listen to every take, the best one is often not the first.
"""

from __future__ import annotations

import argparse
import json
import os

os.environ.setdefault("HF_HUB_DISABLE_IMPLICIT_TOKEN", "1")  # an expired HF login on this Mac breaks public downloads
import shutil
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DEFAULT_MODEL = "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-6bit"
_model = None


def _get_model(model_id: str = DEFAULT_MODEL):
    global _model
    if _model is None:
        from mlx_audio.tts.utils import load_model
        print(f"loading {model_id} (first run downloads it)...")
        _model = load_model(model_id)
    return _model


def write_wav16(path: Path, audio: np.ndarray, sr: int):
    a = np.clip(np.asarray(audio, dtype=np.float32).reshape(-1), -1.0, 1.0)
    # 60 ms of silence at both ends so playback never clips the first syllable
    pad = np.zeros(int(0.06 * sr), dtype=np.float32)
    a = np.concatenate([pad, a, pad])
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(int(sr))
        w.writeframes((a * 32767).astype("<i2").tobytes())


def tts_to_wav(text: str, out: Path, voice: str = "Aiden", instruct: str | None = None,
               model_id: str = DEFAULT_MODEL) -> Path:
    model = _get_model(model_id)
    last_err = None
    for v in (voice, voice.lower()):
        try:
            chunks, sr = [], None
            for r in model.generate(text=text, voice=v, instruct=instruct, lang_code="english"):
                chunks.append(np.array(r.audio))
                sr = r.sample_rate
            if not chunks:
                raise RuntimeError("no audio generated")
            write_wav16(Path(out), np.concatenate([c.reshape(-1) for c in chunks]), sr)
            return Path(out)
        except ValueError as e:  # speaker name case
            last_err = e
    raise last_err


def serve(port: int, voice: str, instruct: str | None, model_id: str):
    """Tiny local server: GET /say?text=... -> generates a wav, returns its path. Model stays loaded."""
    import time
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from urllib.parse import parse_qs, urlparse

    _get_model(model_id)
    tts_to_wav("Ready.", HERE / "lines" / "live" / "warmup.wav", voice, instruct, model_id)  # warm up

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            q = parse_qs(urlparse(self.path).query)
            text = (q.get("text") or [""])[0].strip()
            if not text:
                self.send_response(400); self.end_headers(); return
            v = (q.get("voice") or [voice])[0]
            t0 = time.time()
            out = HERE / "lines" / "live" / f"live_{int(t0 * 1000)}.wav"
            try:
                tts_to_wav(text, out, v, instruct, model_id)
                body = json.dumps({"path": str(out), "secs": round(time.time() - t0, 2)}).encode()
                self.send_response(200)
            except Exception as e:
                body = json.dumps({"error": repr(e)}).encode()
                self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            print("[tts]", fmt % args)

    print(f"Ari TTS server ready on http://127.0.0.1:{port} (voice {voice}). Leave this window open.")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="Aiden", help="Aiden, Ryan, Dylan, Eric, Serena, Vivian, ...")
    ap.add_argument("--takes", type=int, default=3)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--instruct", default=None, help="optional style note (CustomVoice instruct)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--say", default=None)
    ap.add_argument("--serve", type=int, default=None, help="run a TTS server for the Director's type-to-say (e.g. 8766)")
    a = ap.parse_args()

    if a.serve:
        serve(a.serve, a.voice, a.instruct, a.model)
        return

    if a.say:
        p = tts_to_wav(a.say, HERE / "lines" / "live" / "test.wav", a.voice, a.instruct, a.model)
        print(f"wrote {p}")
        return

    lines = json.loads((HERE / "script.json").read_text())["lines"]
    ids = a.only or list(lines)
    for lid in ids:
        text = lines[lid]
        for n in range(1, a.takes + 1):
            out = HERE / "lines" / "takes" / f"{lid}_take{n}.wav"
            tts_to_wav(text, out, a.voice, a.instruct, a.model)
            print(f"{lid} take {n}: {text}")
        chosen = HERE / "lines" / f"{lid}.wav"
        if not chosen.exists() or a.only:
            shutil.copyfile(HERE / "lines" / "takes" / f"{lid}_take1.wav", chosen)
    print("done. Pick takes in the Director, Lines panel.")


if __name__ == "__main__":
    main()
