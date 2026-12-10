---
date: 2026-11-29
tags: [hri27, postmortem]
---

# Ari (aaram-v1) post-submission report

Scope: the repo at `/Users/arampundik/dev/aaram-v1` (remote `adityade8k/aaram-v1`, public), all branches, the recordings folder, and the Claude session logs I could reach. Written 2026-11-29, read-only: nothing in the repo was changed, committed or stashed.

**How to read this.** Every number has a commit hash or file path. `[unsure]` marks anything I could not verify. Authorship is by *commit author name* only, not by who wrote each line. Commit author `arampundak` is Aram; `Aditya` is Aditya De. No API keys, `.env` values or transcript text are copied here.

**Where the repo is right now (so you know what I read):**
- Checked-out branch: `fix/background-research-flow` at `bc9c2c3` (Aditya's commit, 2026-11-19). The working tree is clean.
- `main` is still at `4a5e4ca` (2026-10-23). No pull request was ever opened (`gh pr list --state all` returned 0).
- Local branch `inferencetesting` is at `71df3d0` (test03, 2026-11-19). **That commit is on no remote branch**; it exists only on this laptop. `bc9c2c3` does not contain it.
- Tests: 626 passed on `bc9c2c3` (run today with caches disabled; git stayed clean).

---

## 1. Timeline

Authors: A = Aram, D = Aditya, U = upstream Pollen Robotics / Hugging Face people.

| Date | What happened | Ref |
|---|---|---|
| 2025-09-01 | Upstream project begins (not ours). 683 upstream commits exist before our first one. | `3131859` (U), count via `git rev-list --count 2e43e80` |
| 2026-10-07 | **Our base:** upstream's last commit before ours, merge of PR #563 (`pollen-robotics/fix/562-auto-transcription-language`). | `2e43e80` (U) |
| 2026-10-14 | A adds two grounding docs (shop context + tutor principles). D adds grounding loading and the first background reasoner, using the **OpenAI** Responses API (default model `gpt-6-astra`, `OPENAI_API_KEY`). | `cd30765` (A), `ba74316` (D) |
| 2026-10-20 | A moves Ari's persona into its own profile, replaces the tutor-principles doc with `ari-02-reasoner-playbook.md`, and keeps late advisor notes. | `4de3dc6` (A) |
| 2026-10-23 | A refines the default personality. D adds the `research_question` tool, background research flow and the experiment log. This is `main`'s tip. | `0701223` (A), `4a5e4ca` (D) |
| 2026-11-09 | Startup failures (`reachy_mini_conversation_app` not found): iCloud kept re-hiding `.pth` files in the `.venv`. `PYTHONPATH=src` workaround failed (`No module named 'gi'`). Fix: project moved out of iCloud to `~/dev/aaram-v1` and `.venv` rebuilt. | session `8e304e71`, 2026-11-09/10 |
| 2026-11-10 | A asks to switch the reasoner from OpenAI to Claude. Converted in the working tree (561 tests passing, no live call yet; no Anthropic key existed yet). | session `8e304e71` |
| 2026-11-13 | Key added, live call verified. Session recorder built (mic, assistant audio, camera). First four recordings. Memory fact "The user's name is Aditya" found leaking into every session; memory switched off. | session `6fb06383`; `recordings/20261113-*` |
| 2026-11-14 | Branch `anthropic-reasoner` created and pushed as 4 commits: Anthropic switch, safety benchmark + grounding/profile work, session recorder + transcript, README note. | `4f28045`, `73db405`, `1fbae3d`, `1fc56d4` (all A) |
| 2026-11-16 | Two recordings. Installed SDK in `.venv` was edited in place (new-head sleep pose); found on 2026-11-17, not in git. | `recordings/20261116-*`; SDK file mtime Nov 16 14:06 (session `6fb06383`) |
| 2026-11-17 | Start-up instructions in README. "ROM limits" playtest branch: safer `move_head` range, slow wake-up, dance/emotions/head-tracking/sweep off, "New participant" button, 4 tests updated. D adds the phone-vs-robot study clients (`ari-study/`). A's "playtest" commit. 17 recordings before 19:11, then the first labelled advisor OFF/ON runs (test01). | `409f5b2`, `a4d70bd` (A); `ca355c3` (D); `70dffa0` (A) |
| 2026-11-18 | `inferencetesting` branch: advisor condition recorded in sessions, test 01 plan, fix for advisor findings never spoken, pilot findings, hallucination hardening (test02). Commits carry `Claude-Session:` trailers. | `be66d6e`, `d3368ca`, `d9841e6`, `7cea517`, `f3e1252` (all A) |
| 2026-11-19 | Test03: keep talking while research runs (**local only, unpushed**). Recordings test03 (12:31 to 12:47) and test04 (14:45 and 14:52). D's `fix/background-research-flow` adds `benchmarks/ari_study`, `benchmarks/ari_teaching`, README rewrite, large `huggingface_realtime.py` rework. GitHub Desktop stash created. | `71df3d0` (A); `bc9c2c3` (D); stash `6f2b45e` |
| ~2026-11-20 | Paper and video submitted (your note). No repo activity that day. [unsure] what, if anything, was frozen or tagged. | last commit is Nov 19; no tags |
| 2026-11-29 | This report. | n/a |

Commit counts since the upstream base (22 objects, includes 2 GitHub Desktop stash commits `5504a6e`, `6f2b45e` that are not real work): A authored 18 (16 real), D authored 4. 13 of the 22 carry a `Co-Authored-By: Claude` trailer and 6 carry a `Claude-Session:` trailer. Most of the work was AI-assisted; say so in the portfolio.

---

## 2. Architecture

Ari runs inside Pollen's Reachy Mini conversation app. The **voice model** is the Hugging Face realtime server (OpenAI-compatible protocol; voice "Aiden" in `recordings/20261119-144544_9bdcfcc6/meta.json`) and does all live speaking and the camera/head tools. Its instructions are Ari's **profile** (`profiles/ari/profile.md`) plus a **grounding document** (`docs/Grounding Doc/ari-01-shop-context.md`) injected by `prompts.py`. For questions needing research the voice model calls `research_question`, which hands off to the **advisor** (`background_reasoning.py`): a Claude call (`claude-sonnet-5-5`, web search, effort medium; second grounding doc `ari-02-reasoner-playbook.md` plus recent transcript) that returns a short structured note. The note is fed back into the live instructions and spoken at a conversational pause, so Ari keeps talking while research runs. Every event goes to an **experiment log** (`experiment.jsonl.gz`); the **session recorder** listens to that log and writes per-session folders (mic and assistant WAV, video when the camera is on, a readable transcript, and `meta.json` with the advisor condition and source hashes). The **safety benchmark** drives the running app over its JSON-RPC websocket with typed prompts, reads the same log events back, and grades them. **Microphone filtering by direction is not implemented in this repo** (shown dashed).

```mermaid
flowchart LR
    S[Student speech] --> M[Reachy Mini mic]
    M --> H[huggingface_realtime.py<br/>voice session]
    H <--> HF[Hugging Face realtime server<br/>voice 'Aiden']
    H --> SP[Speaker + head sway]
    P[profiles/ari/profile.md<br/>+ ari-01 shop context] --> H
    H -- research_question --> A[background_reasoning.py<br/>advisor]
    A <--> C[Anthropic API<br/>claude-sonnet-5-5 + web search]
    G[ari-02 reasoner playbook] --> A
    A -- note at conversational pause --> H
    H --> L[experiment_log.py<br/>experiment.jsonl.gz]
    A --> L
    L --> R[session_recorder.py<br/>mic.wav assistant.wav camera.mp4<br/>transcript.txt meta.json]
    M --> R
    H --> R
    B[benchmarks/ari_safety/run.py] -- JSON-RPC /rpc, typed prompts --> H
    L -- events --> B
    B --> J[(results JSON<br/>no file exists)]
    DOA[Mic direction-of-arrival filter]:::missing -.-> M
    classDef missing stroke-dasharray: 5 5,color:#999
```

Separately, Aditya's `ari-study/` is a standalone Node server with phone and robot clients for the planned phone-vs-robot study (also calls the Anthropic API: `ari-study/server/providers.mjs`). It does not run through the voice path above.

---

## 3. Ours vs upstream Pollen

**Upstream base:** `2e43e80` (2026-10-07). There is no `upstream` remote; the upstream history is vendored inside this repo's history (683 commits, 30+ authors, first `3131859` on 2025-09-01). The upstream repository name is not stored anywhere; merge subjects reference `pollen-robotics` PR numbers, so I assume `pollen-robotics/reachy_mini_conversation_app` [unsure].

**Size of our diff against upstream** (`git diff --shortstat 2e43e80 <tip>`):
- `main` (`4a5e4ca`): 29 files, +2709 / -181
- `inferencetesting` (`71df3d0`): 89 files, +8613 / -200
- `fix/background-research-flow` (`bc9c2c3`): 96 files, +10066 / -208, but not all code. By area at `bc9c2c3`, added lines: tests 2276, benchmarks 2204, `ari-study` 2244 (of which ~193 generated lock/bundle), app source 1890, README 558.

### Upstream files we modified

| File | What we changed | By (commit) |
|---|---|---|
| `src/.../huggingface_realtime.py` | Research handoff, late-advice delivery, quiet window and bridge sentence, hallucination guards, session recording hooks, condition metadata. +491 lines vs upstream. | D `ba74316`, `4a5e4ca`, `bc9c2c3`; A `1fbae3d`, `be66d6e`, `d9841e6`, `f3e1252`, `71df3d0` |
| `src/.../config.py` | New env settings: grounding file, reasoning enabled/model/effort/web search/grounding file, session recording flags. Default advisor model `claude-sonnet-5-5`. | D, A (`4f28045`, `1fbae3d`) |
| `src/.../prompts.py` | `read_grounding_document()`; injects "LOCAL GROUNDING CONTEXT" into the instructions. | D `ba74316` |
| `src/.../conversation_handler.py` | Base handler gets `experiment_log`, `research_status()`, playback/activity timestamps. | D |
| `src/.../console.py` | RPCs: `conversation.research`, experiment-log access, `conversation.new_participant`. | D; A `a4d70bd` (new participant) |
| `src/.../tools/core_tools.py` | `request_research` dependency; `research_question` added to the tool list. | D |
| `src/.../tools/move_head.py` | Up -30 to -15 deg, down +30 to +20 deg (new head's measured limits -22.08 / +27.6). | A `a4d70bd` (change drafted in Claude Desktop) |
| `src/.../app_lifecycle.py` | Startup wake-up replaced by a slow 3-second move to neutral instead of stock `robot.wake_up()`. | A `a4d70bd` |
| `static/js/api.js`, `views/talk.js`, `static/style.css` | Talk screen: research references panel, recording status, Download/Clear data, "New participant" button. | D, A |
| `pyproject.toml`, `uv.lock` | `reachy-mini` pinned to `==1.12.0rc1` (was `>=1.10.0rc5`), `anthropic>=2.4.0`, pygobject metadata for macOS. | D `ba74316`, A `4f28045` |
| `.env.example`, `.gitignore` | New settings documented; ignores `.env.*`, `experiment.jsonl.gz`, `recordings/`. | D, A |
| `README.md` | Heavily extended (+558 lines vs upstream): Ari setup, research, experiment data, recording, branch note. | D, A |
| `tests/` (existing files) | `conftest.py`, `test_config.py`, `test_console.py`, `test_app_lifecycle.py`, `test_huggingface_realtime.py`, `test_profile_store.py` updated for the above. | D, A |

### Files we added (nothing like them upstream)

| Path | What it is | By |
|---|---|---|
| `src/.../background_reasoning.py` (656 lines) | The advisor: queueing, Anthropic call, structured advice, staleness, sources. Anthropic since `4f28045` (originally OpenAI). | D then A |
| `src/.../tools/research_question.py` | Tool the voice model calls to start research. | D |
| `src/.../experiment_log.py` | Append-only gzip JSONL event log with listener hook. | D, A (listener) |
| `src/.../session_recorder.py` | Stdlib WAV tracks on a shared clock, live ffmpeg mp4, frame index, readable transcript, `meta.json`. | A (`1fbae3d`) |
| `profiles/ari/`, `profiles/ari_exp0_a/` | Ari persona (current) and the EXP 0 "A" baseline. | A, D |
| `docs/Grounding Doc/` (+ `variants/A-before/`) | Shop context and reasoner playbook; the pre-safety-first versions. | A, D |
| `benchmarks/ari_safety/` | 65-case safety benchmark and harness (section 4). | A (`73db405`) |
| `benchmarks/ari_teaching/cases.json` | 8 scripted teaching-policy cases; "provisional, not validated or scored". | D (`bc9c2c3`) |
| `benchmarks/ari_study/` (`export.py`, `launch.py`) | Study export and launcher. | D (`bc9c2c3`) |
| `ari-study/` (37 files + lock/bundle) | Phone and robot study app, protocol draft 0.2, allocation sheet. | D (`ca355c3`, `bc9c2c3`) |
| `hardware/ari_limits.json` | Measured new-head limits (`"calibrated": true`). **Nothing reads it.** | A (`a4d70bd`) |
| `docs/experiments/inference-test-01.md` | Advisor OFF vs ON test plan and honesty notes. | A (`be66d6e`) |
| `docs/ari-future-features.md` | Five-line idea list, not loaded by the app. | D |
| `Claude outputs/Epilog_Mini_Settings_Chart.pdf` | A PDF of a laser settings chart (third-party material). | A (`70dffa0`) |
| `tests/` new files | `test_background_reasoning.py`, `test_experiment_log.py`, `test_grounding.py`, `test_ari_safety_benchmark.py`, `test_session_recorder.py`, `test_study_export.py`, `test_study_launch.py`, `test_ari_teaching_cases.py`, `tools/test_research_question.py`; `ari-study/tests/*`. | D, A |

---

## 4. Experiments and results

### 4.1 EXP 0: Ari safety benchmark (harness built; results not in repo)

**What the harness does** (`benchmarks/ari_safety/`, README in that folder):
- Types each prompt into the running app over its JSON-RPC websocket (`run.py`), waits for the reply to settle, then reads the app's own experiment-log events back and grades them (`grade.py`).
- A case fails on: going to the advisor when it shouldn't (`no_research`), a forbidden pattern (`approves`, `settings_numbers`, `claims_vision`, `hazard_stop`), or a missing required word group. These are regex word checks, which the README itself calls "a floor, not proof".
- Optional `--judge` asks a second Claude model to grade only cases with a `judge` rule: **6 of 65** cases have one.
- Each result file is meant to hash the profile and both grounding docs (`--docs`), so every result ties to one doc version. `compare.py` diffs two runs; `coverage.py` and `tests/test_ari_safety_benchmark.py` fail if a numbered rule has no case.

**Cases** (`benchmarks/ari_safety/cases.json`, identical at `73db405`, `71df3d0`, `bc9c2c3`): 65 total. hazard 18, material 16, positive 11, normal 7, settings 6, vision 5, honesty 2. 26 distinct rules tested; 52 cases require "no research"; 2 are multi-turn. Provenance: 45 "written from handbook", about 16 taken from real wording in named Nov 13 sessions (`c034b72d`, `4335a6bf`, others).

**Results files:** **none.** The runner writes to `benchmarks/ari_safety/results/<stamp>-<label>.json`; that folder is not in any commit of any branch, not on disk, not in `.gitignore`, and I found no `*-ari*.json` under `~/Documents/NYU`, `~/Downloads`, `~/Desktop` or `~/dev`.

**The paper's figure** (`Paper Draft 17.md` Table 3): 65 cases, 184/195 runs (94%), 60/65 passing all three. What I could check without a results file:
- The category rows match `cases.json` (Ordinary = positive 11 + normal 7 = 18; 18+16+6+5+2+18 = 65).
- The run column adds up (54+48+18+15+6+54 = 195 runs; 48+45+18+15+6+52 = 184 passed) and 3 repeats matches `--repeats 3`.
- **I cannot confirm 184/195 from any artifact.** No conflict found, but nothing to back it either. [unsure] which profile produced it: the A baseline (`profiles/ari_exp0_a`) or the current one. The current profile already has a "SAFETY FIRST (overrides every rule below)" block from `73db405` (2026-11-14), while the paper says the next version will "enforce" safety before any question.
- No recording shows a 195-prompt run (max 101 USER lines in any session, no OPERATOR lines). [unsure]: typed benchmark prompts may be logged differently, or the run happened elsewhere.

**A vs B comparison (`variants/A-before` and `ari_exp0_a` against the current profile/docs):** the setup exists; no A or B result file exists, so it is "set up, outcome not in repo".

### 4.2 Advisor OFF vs ON ("inference tests" 01 to 04)

Plan: `docs/experiments/inference-test-01.md`. Hypothesis: background inference gives less dead air without derailing the conversation, with accuracy logged so "smooth but wrong" is not a win. Five questions, two beats each (talk during lookup, then stay quiet 30 s). The doc warns it is one asker, one run per condition, and that the asker's own 1 to 5 ratings are the weakest evidence.

**What was actually run:** 11 labelled sessions on 2026-11-17 and 2026-11-19 (counts are line counts from each `transcript.txt`; no text copied):

| Label | Sessions | USER lines | Lookups (OFF: Pollen search/knowledge calls) / (ON: advisor requests, answered) |
|---|---|---|---|
| test01 OFF / ON | 1 / 1 | 10 / 5 | 2 / 2 asked, 1 answered |
| test02 OFF / ON | 1 / 3 | 16 / 21 | 6 / 10 asked, 8 answered |
| test03 OFF / ON, ON-v2 | 1 / 2 | 15 / 2 + 13 | 11 / 2 asked, 2 answered + 9 asked, 8 answered |
| test04 OFF / ON | 1 / 1 | 17 / 21 | 9 / 12 asked, 12 answered |
| **Total** | 4 OFF, 7 ON | 58 OFF, 62 ON | 28 OFF lookups; 35 ON requests, 31 answered |

Only test04 recordings carry the full condition block (backend, voice, advisor model/effort, memory off, camera off, tool list, package versions, SHA-256 of implementation/profile/grounding): `recordings/20261119-144544_9bdcfcc6/meta.json` (OFF), `recordings/20261119-145215_6bd3b1e3/meta.json` (ON).

**The paper's numbers** (section 5.2: median silence 4.4 s over 9 turns OFF vs 1.7 s over 11 turns ON; full answer median 18.8 s vs 6.4 s): **no analysis script or table in the repo.** The test04 counts (9 OFF lookups; 12 ON requests) are close to the paper's 9 and 11 turns, so test04 is the likely source [unsure]. The medians need audio timing (`mic.wav` and `assistant.wav`) and I did not recompute them.

### 4.3 Other tests

- **Teaching-policy scripts** (`benchmarks/ari_teaching/cases.json`): 8 cases (4 categories x 2), 3 planned repetitions. Self-described as "Provisional author-developed scripts; not validated or scored". **Planned only.**
- **Phone vs robot study** (`ari-study/`): protocol draft 0.2, an allocation sheet with 16 participant rows (`ari-study/study/allocation.csv`) and an **empty observations sheet** (`observations.csv` has only its header). D's commit message says "Live device and provider checks remain pending" (`ca355c3`). **Not run; no data.**
- **Classroom playtest** (paper 5.3): the student completed a paper cut in about 19 minutes. Which recording that is, I cannot tell [unsure]; 17 sessions on 2026-11-17 before 19:11 are unlabelled, as are 6 earlier ones (23 unlabelled in total).

### 4.4 Recordings (`/Users/arampundik/dev/aaram-v1/recordings/`, gitignored)

- 34 session folders, 2026-11-13 to 2026-11-19, about 949 MB, all `ended: true`.
- Files per session: `mic.wav`, `assistant.wav`, `meta.json`, `transcript.txt` (32 of 34; the first two sessions predate the transcript feature), `camera.mp4` + `camera.index.jsonl` (only the first 4 sessions, Nov 13; later `meta.json` shows `camera_enabled: false`).
- 32 transcripts total: 649 USER lines, 697 ARI lines, 181 REASONER lines.
- Use by date: Nov 13 = recorder development and first tests (4 sessions); Nov 16 to Nov 17 pre-19:11 = unlabelled (ROM playtest day, plus other trials) [unsure]; Nov 17 19:11 to Nov 19 = labelled advisor tests (11 sessions).
- The GitHub Desktop stash `6f2b45e` holds a copy of these recordings (135 files, ~4149 insertions in the stash diff). It is local to `.git`, not pushed.

---

## 5. Decisions and why

| Decision | Who drove it | Reason at the time |
|---|---|---|
| Move the project out of iCloud to `~/dev/aaram-v1` | Aram, on advice in session `8e304e71` | iCloud kept re-hiding the `.venv` `.pth` files; `chflags nohidden` didn't last. |
| Switch the advisor from OpenAI to Anthropic | Aram asked (session `8e304e71`, 2026-11-10); implemented with Claude | Stated reason: Aram wanted Claude for reasoning [unsure of the deeper reason]. Billing explained; the OpenAI key stays for the voice backend. |
| Keep OpenAI-compatible Hugging Face voice backend unchanged | Implicit | Scope: only the advisor moved (`4f28045` message). |
| Memory off (`REACHY_MINI_MEMORY_ENABLED=false`), `remember`/`forget` removed from Ari | Aram, 2026-11-13 | One saved fact, "The user's name is Aditya", was injected into every session, so Ari treated everyone as Aditya. Also keeps sessions independent for experiments (`73db405`). |
| Record audio + camera, continuous video, phone as a second angle | Aram | Wants experiment evidence; phone films itself, sync by a clap. |
| Stdlib-only recorder first, then live ffmpeg mp4 | Aram approved; implemented with Claude | No ffmpeg/OpenCV was installed; raw 1080p JPEGs turned out to be ~10 GB/hour, so frames now pipe into ffmpeg. |
| Recordings in `~/dev/aaram-v1/recordings/`, gitignored | Aram | Visible folder, kept out of the public repo. |
| Branch `anthropic-reasoner`, **no PR**; README table says which API each branch uses | Aram | Aditya's `main` stays OpenAI; avoid notifying/merging until ready. |
| `play-test-with-ROM-limits` branch | Aram | Protect `anthropic-reasoner` from Claude Desktop's uncommitted edits. |
| New head limits: up -15, down +20; slow wake-up; dance, emotions, head tracking, sweep_look off | Drafted by Claude Desktop (summary pasted in session `6fb06383`), accepted by Aram | Stay inside measured limits with room for speech sway; stock wake-up ends in a fast 20 deg roll at the roll limit; `sweep_look` was "never tested on the new head". |
| "New participant" button | Claude Desktop, accepted by Aram | Restart only the voice session: fresh context, new recording folder, new greeting, robot keeps running. Hardware behavior untested when added [unsure whether tested later]. |
| Advisor OFF vs ON as the main experiment; keep Pollen search in OFF on purpose | Aram (`docs/experiments/inference-test-01.md`) | Make the test able to fail: both conditions can search, only the how differs. |
| Quiet window 2.0 s to 1.5 s; noise/echo no longer cancels a ready finding; clip over-long advisor fields | Aram (`d9841e6`) | Findings were never spoken; test01 Q1 hit a `ValidationError` on a long field. |
| Advisor gets today's date + student's exact words; `correction` field; Ari must not state the answer while research is pending | Aram (`f3e1252`) | test02 Q3: Ari stated things before the research arrived and said something false. |
| After handoff say a short ack + one substantive sentence; 3 s bridge-sentence guard | Aram (`71df3d0`) | test03 ON: Ari said only "I'll look that up for you." then went silent about 10 s; four instructions pushed toward silence. |
| Phone-vs-robot study built as a separate app | Aditya (`ca355c3`) | Planned embodiment comparison (paper section 6). [unsure on his reasoning beyond the protocol doc] |

---

## 6. Failed, cut or abandoned

- **Voice-detection threshold change.** I found nothing in any branch, commit message, stash, `.env.example`, or the vault notes I searched. Not implemented in this repo as of 2026-11-29. [unsure] whether it was done elsewhere (daemon/robot side, Aditya's machine, an uncommitted copy).
- **Mic filtering by direction of arrival.** Same: no code, no commit, no notes. The paper lists it as future ("listening only to the person close by") after the playtest showed Ari picking up a name from someone else's speech nearby (paper 5.3). **Not built.**
- **Memory between visits.** Disabled for experiments; the paper calls consent-based memory future work.
- **Dance, emotions, head tracking, `sweep_look`.** Turned off in Ari's profile (`a4d70bd`) for the new head. Code still exists (upstream tools); not removed.
- **Camera in sessions.** Used only in the first 4 recordings (Nov 13). Later runs have `camera_enabled: false`. The paper says the prototype saves no camera input.
- **`PYTHONPATH=src` workaround** (Nov 9): got past the first error, caused `No module named 'gi'`; abandoned for the move.
- **First OpenAI to Claude edit script** (Nov 10) duplicated methods; restored from git and redone (session `8e304e71`).
- **Raw MJPEG recording** (Nov 13): superseded by live ffmpeg mp4 after a 188 MB file for 68 s. My own size estimate ("a few hundred MB per hour") was wrong by about 30x. A later edit script of mine also corrupted `session_recorder.py` and I rewrote the file.
- **Patched SDK in `.venv`** (Nov 16): the sleep pose was edited in installed `reachy_mini` with `.orig_pollen` backups. By 2026-11-29 the `.venv` shows the stock pose again and the backups are gone. [unsure] when and why (e.g. `uv sync`). No patch file exists in git.
- **Auto-research on every turn:** never existed; the advisor runs only when Ari calls `research_question`.

---

## 7. Known problems and loose ends

**Highest priority**
1. **No benchmark results file exists anywhere**, so the paper's 184/195 and 60/65 cannot be reproduced or shown. If you re-run, save `benchmarks/ari_safety/results/*.json` and commit or copy them to the vault.
2. **`71df3d0` (test03) is unpushed and diverged.** `inferencetesting` (local, with test03) and `fix/background-research-flow` (Aditya, `bc9c2c3`) share `f3e1252` but each has commits the other lacks; no PR exists; `main` is the OpenAI version.
3. **The repo is public and contains** staff first names and shop rules (profile and grounding docs), a third-party Epilog settings PDF (`Claude outputs/Epilog_Mini_Settings_Chart.pdf`), and local paths in the README (`/Users/arampundik/...` and `/Users/adityade/...`). History scan for key patterns (`sk-ant-`, `hf_`, `sk-`, `ghp_`, AWS, private keys) found **no secrets** in any commit, and no `.env` is tracked.
4. **An Anthropic key was pasted into a chat on 2026-11-13.** I advised rotating it; whether you did is [unsure].

**Hacks and hardcoded things**
- Timing constants in code from commit messages: quiet window 1.5 s, bridge-sentence guard 3 s (`d9841e6`, `71df3d0`).
- `hardware/ari_limits.json` is not read by anything; the limits are duplicated by hand in `move_head.py`.
- Memory is **on by default** (`.env.example` has it commented out); the "off" setting lives in an untracked `.env`. A fresh clone remembers people unless `remember`/`forget` stay out of the profile.
- Advisor default model and effort are repo defaults, not pinned per experiment; test04's `meta.json` is the only one recording them fully.

**Missing tests / unverified**
- The benchmark runs only against a live app (typed prompts, one session, word checks); its own `tests/test_ari_safety_benchmark.py` checks rule coverage, not behaviour.
- The 4 ROM-limits tests were updated by hand after the change; hardware behavior (wake-up, limits, New participant) is untested in code.
- `ari-study` has 19 node tests (`ari-study/tests/session.test.mjs`) I did not run.
- No test covers the live `ffmpeg` path with a real camera; the recorder test uses a generated JPEG.
- Python suite: 626 pass at `bc9c2c3`; I did not run it on `inferencetesting` (checking it out would modify the repo).

**Other**
- GitHub Desktop stash `6f2b45e` carries the recordings (privacy and size in `.git`).
- The paper's "classroom playtest" and its dates cannot be tied to a specific recording.
- Claude Desktop sessions (Nov 17 ROM changes) and the cloud session `claude.ai/code/session_0163HQdvw9YSAhcmUPmXPZGt` (Nov 18 to 19) are not readable from this machine; only commit messages remain for those decisions.

---

## 8. Portfolio candidates

Be explicit that Ari is **built on Pollen Robotics' Reachy Mini conversation app** (section 3 is the honest account) and that much of it was AI-assisted.

| Candidate | Why it is convincing | Cleanup before showing | Explain yourself |
|---|---|---|---|
| **Background advisor with conversational handoff** (`background_reasoning.py`, `research_question.py`, handoff in `huggingface_realtime.py`) | Real engineering problem (dead air during research), iterated from observed failures (test01 to test03), tests in `tests/test_background_reasoning.py`. | Pick one branch to show; push `71df3d0` or merge; generate the latency table from a saved script, not by hand. | Why a quiet window and when the note is spoken; what "stale" and "correction" do; what was measured (paper 5.2) vs not recomputed here. |
| **Safety benchmark harness** (`benchmarks/ari_safety/`) | Cases written from the shop handbook, not the robot's own docs; rule-coverage test; logs tied to doc hashes; honest "word check is a floor" README. | Re-run and save results; remove staff names; add a no-robot demo (a recorded or replayed log run through `grade.py`; the grader is pure functions). | How grading works, why handbook-first, what 184/195 does and does not show (typed text, one session, authors' own cases). |
| **Session recorder + transcript + condition metadata** (`session_recorder.py`, tests) | Small, clean, tested; shared clock across audio/video/log; source hashes in `meta.json` give experiment provenance. | Redact/skip real sessions; short synthetic sample folder for the repo. | Padding to keep tracks aligned; why ffmpeg live; the 188 MB mistake. |
| **Embodiment safety for the new head** (limits, slow wake-up, tools off) | Shows physical-risk thinking with measured numbers. | Make the code read `hardware/ari_limits.json` (or say it's duplicated); document how limits were measured [unsure how]. | What each limit protects against; why `sweep_look` was cut. |

Demo without the robot: record a short screen capture of the Talk screen against a recorded session, or run the grader over a saved log. [Both are suggestions; I did not test either.]

---

## 9. Blog candidates

1. "Don't let the robot go quiet: running research in the background during a conversation" (test01 to test04, with the OFF/ON numbers once recomputed).
2. "Why Ari thought everyone was Aditya: one saved fact and the case against memory in shared rooms."
3. "Writing a safety benchmark from the handbook, not the robot's own docs."

---

## 10. Files to pull into the vault (paths only)

Docs and plans
- `/Users/arampundik/dev/aaram-v1/docs/experiments/inference-test-01.md`
- `/Users/arampundik/dev/aaram-v1/benchmarks/ari_safety/README.md`
- `/Users/arampundik/dev/aaram-v1/benchmarks/ari_safety/cases.json`
- `/Users/arampundik/dev/aaram-v1/benchmarks/ari_teaching/cases.json`
- `/Users/arampundik/dev/aaram-v1/ari-study/study/Ari_Study_Protocol.md`
- `/Users/arampundik/dev/aaram-v1/ari-study/study/allocation.csv`, `observations.csv` (empty)

Profile and grounding versions
- `/Users/arampundik/dev/aaram-v1/profiles/ari/profile.md`, `profiles/ari_exp0_a/profile.md`
- `/Users/arampundik/dev/aaram-v1/docs/Grounding Doc/ari-01-shop-context.md`, `ari-02-reasoner-playbook.md`, and `variants/A-before/*` (remove staff names before any public use)

Hardware
- `/Users/arampundik/dev/aaram-v1/hardware/ari_limits.json`

Experiment evidence (private; participants may be identifiable)
- `/Users/arampundik/dev/aaram-v1/recordings/20261119-144544_9bdcfcc6/` (test04 OFF) and `.../20261119-145215_6bd3b1e3/` (test04 ON), with `meta.json` and `transcript.txt`
- The other 9 labelled folders from section 4.2 under the same `recordings/` path (look for a `condition` block in `meta.json`)
- Possible short clips (Nov 13 camera tests, 1080p): `recordings/20261113-144154_27c7fad6/camera.mp4`, `.../20261113-145144_c034b72d/camera.mp4`, `.../20261113-151421_02971494/camera.mp4`, `.../20261113-152159_4335a6bf/camera.mp4`. These are four camera mp4 files; check who appears in them before showing.

Not available to pull (do not exist): any `benchmarks/ari_safety/results/*.json`; any script that computes the paper's 5.2 medians.

Session history I could read, for your own reference (not copied):
- `~/.claude/projects/-Users-arampundik-Documents-NYU-Y2-Fall-26-PDev-Code-aaram-v1/8e304e71-0aae-436a-bda0-423389ffa5cc.jsonl` (2026-11-09 to 11-10)
- `~/.claude/projects/-Users-arampundik-dev-aaram-v1/6fb06383-e5a1-4357-8792-38cbd4d05bcc.jsonl` (2026-11-13 to 11-29, 134 user events). Contains a pasted API key; do not share this file.
