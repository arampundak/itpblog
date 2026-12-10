---
date: 2026-11-29
tags: [hri27, postmortem]
---

# Postmortem: Ari / HRI 2027 SDC (NYU - Project Development Studio)

**Scope and sources.** This covers only what is in the Claude project "NYU - Project Development Studio": its 5 project docs, its stored project notes, and the project chats that the search tools can read. Not covered:
- **The HRI paper project.** The paper was written in a separate Claude project (decided Oct 8). Its drafts, framing and final submitted text are not visible from here.
- **7 early chats whose text can't be read** (Sep 25 to Oct 6, listed in the chat index). Only their titles are known.
- **The vault, the repo, Drive and the video files.** Paths are as recorded in chats and were not re-checked on disk for this report.

Dates are chat last-updated dates unless an event date is stated in the chat. "Claude" means Claude in this project; "Claude Code" is the separate coding tool.

---

## 1. Timeline

| Date | What happened | Chat / doc |
|---|---|---|
| Sep 25 | Speech-pipeline and Lite setup research (VAD, STT, LLM, TTS; power adapter checklist) | doc `reachy-mini-speech-research.md`; chat "Social robot thesis project" (unreadable) |
| Sep 29 | First pitch week [unsure: class date]; pitch deck work | "Pitch Deck", "Reachy Mini article access" (both unreadable) |
| Oct 3 | Day one on the borrowed Lite: camera fixed by update; mic silent; firmware 2.1.2 to 2.1.4; root cause was the mic ribbon cable installed upside down | doc `reachy-mini-day-one-debugging-log.md`; "connection error" (unreadable) |
| Oct 4 to 6 | Unknown content | "Most Expressive robot harness", "Concept", "10 days $10" (unreadable) |
| Oct 8 | Decided to split work: this project for the build, a separate project for the HRI paper | "Organizing conference and project materials" |
| Oct 11 | Fusion 360 assembly of Pollen's STLs from the URDF, plus a kinematics solver and a pose script | "Reachy Mini 3D model assembly" |
| Oct 13 | Print version of the conversation-architecture diagram (Aditya's reasoning loop) | "Document format for printing" |
| Oct 18 to 20 | ITP show database answers; booth layout diagrams | "ITP project submission for Ari robot" / "staging desk" |
| Oct 20 | HRI SDC rules checked; revised week-by-week timeline; pin-up (notes dated 20/10) | "Timeline" |
| Oct 20 to 27 | App installed from the aaram-v1 fork; character-injection traced; demographic persona dropped; "Inside Ari" visualization; Aditya's research and logging commit (Oct 27) | "reachy-mini-conversation-app command" |
| Nov 2 | Pin-up notes transcribed | "pinup" |
| Nov 5 [unsure: note titled "5/11"] | Office hours with Pedro | "Pedro office hours 5/11 transcription" (chat Nov 10) |
| Nov 8 | Confirmed the backend is Hugging Voice (hosted, Gemma 4 31B per its writeup), not a local model | "Reachy Mini conversation app" |
| Nov 9 | Blog 08 (World-setting) revised; two-video plan | "Revising blog post" |
| Nov 10 [unsure] | Desk critique with Pedro | "Desk critique with Pedro" (chat Nov 12) |
| Nov 12 to 13 | Form research (round vs boxy); visor concept replaces scholar hat / goggles | "Robot shape design decision", "Aris character design" |
| Nov 14 to 15 | Head interface measurements; STEP sub-assemblies; antenna motors and mic array verified as non-removable | doc `reachy-mini-head-interfaces.md`; "Reachy Mini wooden shell" |
| Nov 16 | Visor head built on the borrowed unit; ROM calibration; stock sleep pose found unsafe and patched; Director toolkit; video shoot day | "wizard of oz" |
| Nov 17 | ROM-limits branch; class playtest at the red square, 15:37 to 17:37; inference pilot 19:11 / 19:14; inference test doc written | "Ari laser playtest prep"; doc `reachy-mini-inference-test-01.md` (originating chat not found [unsure]) |
| Nov 18 to 20 [unsure] | WAV files of one Ari line made for the video editor | "wizard of oz" |
| Nov 20 | Check found no safety test had been run; SDC deadline (23:59 AoE) | "Safety testing with Ari" |
| Nov 23 (ET) | Playtest analysis and Blog 09 draft | doc `ari-playtest-01-analysis.md`; "Ari laser playtest prep" |
| Nov 24 | Shell limited to single-axis curves; 0.6 mm iron-on veneer ordered | "Reachy Mini wooden shell" |

**Not confirmed anywhere in this project:** that the paper and video were submitted, and on what date.

---

## 2. Decisions and why

| Area | Change | Reason given at the time | Driven by |
|---|---|---|---|
| Workflow | Separate build project and paper project | Keep the paper project curated; chats, files and memory are scoped per project | Aram asked; Claude recommended the split |
| Character | Name changed from "Jig Sawyer, Jr." to "Ari" [unsure: date, before Oct 18] | Not recorded | Aram |
| Character | Demographic persona dropped for a trait-based tutor (warm, patient, dry humor) | It produced stereotyped speech; a synthetic voice can't carry age or demographics, so the label only steered word choice toward cliché | Aram and Aditya (blog accountability post); Claude drafted the replacement profile |
| Code | Background reasoning advisor added, `ba74316` (OpenAI Responses, `gpt-6-astra`, medium effort) | A stronger model feeds short briefs to the fast voice model | Aditya |
| Code | Advisor moved from "runs after every utterance" to "runs only when the voice model calls `research_question`"; experiment logging added | Not recorded here | Aditya (commit "Add background research and experiment logging", Oct 27) |
| Code | Advisor switched to Claude (`claude-sonnet-5-5`, web search on); branch `anthropic-reasoner` | Not recorded | [unsure: who and why] |
| Code | Recommended putting the tutor-principles rules (doc 2) into the voice model's instructions | Doc 2 only reached the voice model through the advisor, a turn late, so the "fishing rod" method was the weakest link | Claude recommended; [unsure: whether it was done] |
| Paper framing | Success metric: fewer questions to shop staff, more independent completion; test variables, not one polished prototype; n > 1; evidence for each "why" | Pedro's office-hours feedback | Pedro |
| Paper framing | Final research question and framing | Not in this project ("almost: [[Research questions]]" on Nov 9) | [unsure] |
| Video | Two videos: an ELEGNT-style demo and a Little Signals-style story | "A future that could happen in the present" | Aram (Blog 08) |
| Video | Rough submission video first, polished wood-shell video for camera-ready | Shooting Nov 14 to 15 with the wood shell left no slack | Claude recommended (Oct 20); Aram shot Nov 16 with the printed visor head |
| Video | Scripted, operator-driven ("Wizard of Oz") shoot: pre-generated TTS lines, puppeted head, cue-by-cue Director | Wanted full directing control rather than live conversation | Aram asked; Claude built it |
| Video | MuJoCo skipped | The sim uses the stock head, so it would only approximate the visor head | Claude |
| Form | Round sketches, then boxy | The robot should read as a machine | Aram |
| Form | Back toward rounded, then flat faces with single-axis bends | Pedro: rounded is less intimidating and is the industry norm. Ian and Niko: wood bends on one axis only | Pedro; Ian and Niko; Claude's literature check (Bar & Neta; Goetz, Kiesler & Powers 2003) |
| Form | Scholar hat rejected; goggles combined into a flip-down visor over the camera | Hat reads as costume and hierarchy; a visor encodes camera consent | Claude advised against the hat; Aram proposed the visor |
| Material | 5-axis CNC block dropped for veneer over a 3D print | CNC too expensive and heavy | Ian and Niko suggested; Aram decided |
| Material | 0.6 mm iron-on veneer ordered | Not recorded. Claude had advised PSA veneer, since ironing heat risks warping PLA (~60 °C) | Aram |
| Head | Keep the stock bottom head and PCB; new shells slide on like stock | The six ball joints define the Stewart kinematics | Aram, confirmed with Claude |
| Head | Keep both antenna motors inside the new head; drop the arms | Motor IDs 10 to 18 are hardcoded and the control loop won't start without all nine (verified in `reachy_mini_motor_controller` 1.5.6) | Claude verified; Aram decided |
| Head | Mic array stays on the stock top-head part | XVF3800 beamforming assumes a fixed mic geometry | Claude verified |
| CAD | Parametric Fusion script ("ReachyHeadSetup") abandoned for a manual assembly | Two rounds of sketch-constraint errors | Aram |
| Safety | Sleep pose patched to head z -34 mm, level | The stock sleep pose drives the bigger head into the lower body | Claude found it with `sleep_check.py`; Aram verified the antenna direction physically |
| Playtest | Christmas-decoration templates about 80% done, not finished files | Finished files would leave Ari nothing to teach | Aram's task idea; Claude changed it to templates |
| Playtest | Dance, play_emotion, head tracking and sweep_look disabled; camera off; English-only transcription; "New participant" button | Untested with the new head; walk-up format; noise transcribed as other languages | Claude proposed; Aram chose. Aram declined Ctrl+C restarts and a last-minute mic-directionality change (too risky) |
| Git | Branches instead of a new repo | Keep history and review in VS Code | Aram |

---

## 3. Experiments and results

### Run

| Experiment | Setup | Numbers | Raw data |
|---|---|---|---|
| Mic diagnosis (Oct 3) | SDK record test; XMOS energy read through the daemon API | 404 frames, peak 0.0000; `AEC_SPENERGY_VALUES` [0,0,0,0] x20; firmware ver 0212 to 0214. Fixed by flipping the cable | Day-one log (project doc) |
| Kinematics validation (Oct 11) | Claude's IK/FK solver vs Pollen's `reachy_mini_rust_kinematics` | Agreement within 0.0014°; loop closure under 0.001 mm | Chat only; scripts were delivered as a zip [location unsure] |
| ROM calibration (Nov 16) | `ari_limits.py` jog on the real visor head | z stopped at -34, saved -31.3 mm; roll ±18.4°; yaw +50.6 / -46°; pitch -22 / +27.6° (pitch done after Nov 16; values from the Nov 20 chat summary [unsure]) | `HRI 27/Claude outputs/ari_director/ari_limits.json`; copy at `aaram-v1/hardware/ari_limits.json` |
| Sleep-pose check (Nov 16) | `sleep_check.py`, motors off, by hand | Stock pose unsafe; patched pose z -34 mm, level | Patch in `aaram-v1/.venv` (not in git) |
| Class playtest (Nov 17) | Epilog Helix Mini at the red square, walk-up, paper decorations, camera off, ROM-limited head | 16 sessions, about 116 min, 487 user turns, 496 Ari turns. About 4 people reached a cut; **0 with Ari alone** (a human took over the Illustrator and Epilog steps every time). 23 overheard user turns over 60 words; 22 non-English user turns; 6 volume requests; experience question asked 15 times | `aaram-v1/recordings/20261117-153752_*` to `20261117-173747_*` (transcript.txt, meta.json). Audio not analyzed. Video filming [unsure] |
| Inference pilot (Nov 17) | Advisor OFF 19:11, ON 19:14, Q1 only | ON first speech about 1.6 s vs about 6.0 s OFF. ON never spoke the advisor's answer (3 bugs, fixed in `d9841e6`). OFF was run in a noisy room. **A pilot, not data** | `recordings/20261117-1911*` and `-1914*` [unsure: folder names]; `~/.local/share/reachy_mini_conversation_app/experiment.jsonl.gz` |

### Planned only (no evidence it ran)
- **Inference test run 2:** strict procedure, 5 questions x 3 beats, ON then OFF, blind rater suggested.
- **Safety test:** the Nov 20 check found none had been run.
- **Pedro's variable matrix:** tone, when Ari speaks, camera presence.
- **Other shops:** shop-user playtests separate from the class playtest; visits to Tandon and IDM shops; asking Phil and Ian which questions they get most.
- **Camera and visor consent interaction:** the camera was disabled in every run.
- **Placement tests:** table height vs pedestal for voice pickup; in-situ tests at the shop desk and entrance.
- **Listening and rerun:** near-field or directional listening test; one-on-one playtest rerun in a quiet spot.

---

## 4. Failed or cut

- **Wireless unit (due about Nov 3):** no evidence it arrived. All work, including the new head, ran on the borrowed Lite.
- **Wood shell before submission:** not done. Veneer was ordered Nov 24.
- **5-axis CNC wood:** too expensive and heavy.
- **Boxy form:** walked back after Pedro's critique and the fabrication constraints.
- **Demographic persona:** stereotyped output.
- **Scholar hat:** costume and hierarchy.
- **Parametric Fusion script:** constraint errors; replaced by a manual assembly.
- **MuJoCo:** would not model the custom head.
- **Live conversation in the video:** replaced by a scripted, puppeted shoot. Improvised "type-to-say" lines were skipped (mlx-audio not installed in Ari's venv).
- **Expressive tools at the playtest:** dance, emotions, head tracking and sweep turned off. The camera was never on.
- **Playtest goal not met:** no one completed a cut with only Ari's help. Ari lacked the operating procedure and invented steps that contradicted each other.
- **Inference pilot, ON condition:** failed to deliver the answer (quiet-timer restart, noise cancelling the pending answer, `ValidationError` on a long answer).
- **"New participant" button, first version:** silently failed (Claude's bug); fixed before the playtest.
- **Director server crash:** a GStreamer file-descriptor leak in Pollen's `play_sound`; patched by Claude.
- **Conversation-loop 3D visualization side project:** Claude advised parking it (Nov 5); status [unsure].
- **Original timeline milestones:** wood samples by Oct 27, shell locked by Oct 23, video Nov 7 to 8 or 14 to 15. All slipped.

---

## 5. Files and artifacts

Status key: **project** = Claude project doc; **vault** = Obsidian vault on the Mac; **repo** = aaram-v1; **chat-only** = exists only in chat history or as a chat attachment with no recorded location.

| Name | What it is | Where | Status |
|---|---|---|---|
| `reachy-mini-speech-research.md` | Speech pipeline and setup research | project | Lists Qwen3-4B; the backend actually runs Gemma 4 31B (Nov 8). Not corrected |
| `reachy-mini-day-one-debugging-log.md` | Oct 3 mic and camera debugging | project | Blog-ready |
| `reachy-mini-head-interfaces.md` | Measured interfaces, decisions, STEP list | project | |
| `reachy-mini-inference-test-01.md` | ON/OFF protocol, pilot findings, script card | project | Run 2 empty |
| `ari-playtest-01-analysis.md` | 16-session analysis | project | |
| Video brief 9.md, Shoot plan 16-11.md, Ari SDC video_ storyboard v4.html | Video planning | vault `HRI 27/` | |
| `ari_director/` (common.py, ari_limits.py, director.py, make_lines.py, sleep_check.py, ari_off.py, script.json, poses.json, ari_limits.json, README, backups, `lines/` takes) | Shoot and safety toolkit | vault `HRI 27/Claude outputs/` | Written by Claude |
| 3 WAVs of "Say my name if you need anything" | For the video editor | vault `HRI 27/Claude outputs/for_editor/` | |
| Blog 06, Blog 07, Blog 08 (revised, draft), Blog 09. Playtest (draft) | Studio blog | vault `Project Development Studio/` | 08 and 09 are `draft: true`; 09 needs photos and the model fix |
| How to run Ari.md | Run notes | vault `Project Development Studio/` | |
| Thesis 3 cycle 1, Reachy Mini Experiment 2, Reachy Mini Software | Published posts | arampundak.github.io/itpblog | Not reviewed for this report |
| aaram-v1 | Ari conversation app (fork of Aditya's fork of Pollen's app) | `~/dev/aaram-v1` on Nov 17; earlier `~/Documents/NYU/Y2/Fall 26/PDev/Code/aaram-v1` [unsure: moved or two copies]. Remote is Aditya's fork | Branches: `anthropic-reasoner`, `play-test-with-ROM-limits`, `inferencetesting` |
| profile.md, ari-01-shop-context.md, ari-02-reasoner-playbook.md | Character and grounding | repo `profiles/ari/`, `docs/Grounding Doc/` | |
| recordings/ | Session transcripts, audio, meta | repo, gitignored [unsure] | Contains overheard participant names |
| experiment.jsonl.gz | Advisor event log | `~/.local/share/reachy_mini_conversation_app/` | |
| Patched sleep pose | `reachy_mini.py`, `daemon/backend/abstract.py`, originals `*.orig_pollen` | `aaram-v1/.venv` | **Not in git.** A reinstall reverts it |
| ReachyMini_Assembly.py, ReachyMini_Pose.py, reachy_kin.py | Fusion assembly and kinematics | delivered as zips | chat-only (location unknown) |
| HeadBase_SubAssy, Glasses_SubAssy, TopHead_Mic_SubAssy, Antenna_Motor_Right_ID17, head reference kit (STEP) | Reference sub-assemblies | delivered in chat | chat-only (location unknown) |
| ReachyHeadSetup script | Abandoned parametric script | `~/Downloads/ReachyHeadSetup 2/` | Abandoned |
| Aram's head assembly | Visor head CAD | Fusion 360 | Not visible here |
| 3 template SVGs, printable settings chart PDF | Playtest materials | delivered in chat | chat-only (location unknown) |
| "Inside Ari" HTML | Conversation timeline visualization | delivered in chat [unsure: file or artifact] | chat-only (location unknown) |
| "Reachy Mini Conversation Architecture" | Print diagram doc | Claude Docs | Link not recorded |
| Booth diagrams (PNG/SVG) | ITP show layout | delivered in chat | chat-only (location unknown) |
| Revised timeline; form-development brief; 3D-visualization brief; Pedro and pin-up transcriptions; safety-gap check | Planning and analysis | chats | **chat-only**, unless pasted into the vault |
| HRI paper, submission video | Deliverables | separate paper project, editor [unsure] | Not visible here |

---

## 6. People

| Person | Contribution (as recorded here) |
|---|---|
| Aram | Concept, ID and form, visor head design and Fusion assembly, build, playtest design and running it, video direction, blog, all git decisions |
| Aditya De | SDC teammate. Conversation-app fork that aaram-v1 came from; background reasoning advisor (`ba74316`); `research_question` tool and experiment logging (Oct 27); co-owned the persona correction. Planned paper draft reviewer. Suggested as Director operator on the shoot [unsure: whether he did] |
| Pedro Oliveira | PDev instructor. Pushed back on the boxy form; office hours on metric, variables, n > 1 and evidence; desk critique ("explorations, not decisions"), red square location. One auto-summary calls him a classmate, which is wrong |
| Ian Cox, Phil Caridi | Shop managers; namesakes for the original name. Ian (with Niko) gave the fabrication advice. "Shop manager" suggested Woodcraft and Rockler [unsure: which one]. Phil and Ian named to verify the laser procedure (not done) |
| Niko | Fabrication talk: veneer over print, single-axis bending |
| Friend (unnamed) | Lent the wired Reachy Mini Lite |
| Videographer friend; video editor (unnamed) [unsure: same person] | Video planning; editing |
| "D" and a friend | Characters in the video (actor identities not recorded) |
| Playtest participants | 16 sessions; classmates and passers-by |
| Claude (this project) | Research (HRI rules, form literature, Hugging Voice, SDK source); debugging; CAD reference kit, kinematics; Director, limits and sleep tools; ROM branch code; playtest templates and analysis; blog drafts |
| Claude Code | Reviewed, tested and committed the ROM-limits branch |

---

## 7. Blog candidates

1. **"I gave the camera a visor and forgot the microphone."** The playtest showed the consent design failing on the sense that matters most in a crowd. A concrete, self-critical finding with numbers (Blog 09 draft exists; finish it).
2. **"Redesigning a robot's head without breaking its kinematics."** Why the bottom head, antenna motors and mic array couldn't change, and how the stock sleep pose would have crashed the new head. Useful to other Reachy Mini builders and rare in public.
3. **"Directing a robot for video is not the same as the robot working."** The Wizard of Oz shoot vs the live playtest, and what that means for how an SDC video should be read. Honest, and on the theme.

---

## 8. Portfolio candidates

| Item | Why a robotics hiring manager would care | Clean up before showing |
|---|---|---|
| Visor head on a Stewart-platform robot | Real DFM against fixed kinematics, measured interfaces, a calibrated ROM envelope, a safe-shutdown fix | Photos and renders of the built head; a one-page interface drawing; state that it's built on a borrowed stock base; commit the sleep-pose patch and limits to git; separate your CAD from Claude's reference meshes |
| Playtest 01 analysis | Field testing with quantified failure modes tied to design changes | Re-verify "about 4 cuts" from the recordings; anonymize transcripts (real names appear); state the consent method; fix the "local Qwen" claim; show what changed afterwards |
| Motion safety tooling (clamped, speed-limited driver; jog calibration; freeze, never limp) | Shows safety-first thinking on hardware | Mostly written by Claude, so say so plainly and show your own role (requirements, calibration, verification); put it in a repo with a README |
| Ari system architecture (voice model plus advisor, grounding layers) | Systems understanding of an LLM-driven robot | Advisor code is Aditya's; credit him. Redraw with the current Claude advisor and hosted Gemma backend |
| Inference ON/OFF study | Rigorous protocol design | Don't show it until run 2 exists. A protocol with only a pilot reads as unfinished |

**Hold back:** the submission video, unless it is labeled as operator-driven.

---

## 9. Open questions and loose ends

- **Submission:** was the paper submitted, on what date, and with which framing and claims? Nothing here confirms it.
- **Video labeling:** does the paper or video say the video was operator-driven, not autonomous?
- **Safety claim:** does the paper claim Ari is "direct about safety"? No safety test was ever run.
- **Model claim:** "small Qwen model running locally" was told to visitors; the logs show a hosted HF backend. Has this been corrected wherever it appears?
- **Ethics:** an IRB / ethics statement was flagged as required on Oct 20. Status [unsure]. The playtest recorded people, including overheard names.
- **Wireless unit:** did it arrive? The borrowed unit has to go back intact, along with its stock head.
- **Advisor switch:** who moved the advisor from OpenAI to Claude, and which branch is now main?
- **Doc 2:** were the tutor-principles rules ever moved into the voice model's instructions?
- **Inference test run 2:** run or not?
- **Fragile safety state:** the sleep-pose patch lives only in `.venv`. The "hand near head" check was never confirmed.
- **Playtest fixes, none done as far as recorded here:** a verified Illustrator-to-cut procedure with Phil and Ian; a louder speaker; a listening model for groups; looser rules on numbers and fire; removing the parroted "Compact" example; the head tremor observers noticed.
- **Veneer:** iron-on over PLA may warp; no test recorded.
- **Dates:** camera-ready Jan 2, 2027. Acceptance notification Dec 18 [unsure: taken from Claude's Oct 20 timeline].
- **Blog drafts:** Blog 08 and 09 are still drafts with placeholders. Pedro's "Runways / Praxis / Courses" note was never deciphered.
- **Repo location:** `~/dev` vs `~/Documents/.../Code`.
- **Early chats:** 7 chats can't be read by these tools. Check them by hand for anything missing above.

---

## Chat index

| Title | URL |
|---|---|
| Reachy Mini wooden shell | https://claude.ai/chat/ceef57d2-8e6c-4a15-932b-7c12913148e6 |
| Ari laser playtest prep | https://claude.ai/chat/c92e1059-94e4-438d-8cde-6a46eb7bee8b |
| wizard of oz | https://claude.ai/chat/463bca28-60e5-4e14-84e1-8ba636491c2a |
| Safety testing with Ari | https://claude.ai/chat/51fca4a4-ddb4-421c-9ffb-600f7d06cf4e |
| Robot shape design decision | https://claude.ai/chat/705bafae-7725-4b0a-8f34-0af79a94de6a |
| Aris character design | https://claude.ai/chat/04c24185-991a-41d6-b10b-14dd11bdef43 |
| Desk critique with Pedro | https://claude.ai/chat/73366c8c-86f3-4c72-99d1-c266eb97f2e1 |
| Pedro office hours 5/11 transcription | https://claude.ai/chat/1aa9dd9c-5b64-4a8b-8b71-d6360f85e2fa |
| Revising blog post | https://claude.ai/chat/75ff1d38-cc90-45e4-a20f-4ff43798727f |
| Reachy Mini conversation app | https://claude.ai/chat/d38cee2a-0ea0-4568-b4c3-20282c0df858 |
| pinup | https://claude.ai/chat/e653d975-2078-47e7-a9dd-dc963f4ecb49 |
| reachy-mini-conversation-app command | https://claude.ai/chat/4b92de1a-484a-43fb-a361-8c6d63a9e1d7 |
| staging desk / ITP project submission | https://claude.ai/chat/f98d7107-959d-4ee3-8ad0-e1433a94b87b |
| Timeline | https://claude.ai/chat/b72e4de7-e518-4085-889d-d87e53ca59cb |
| Document format for printing | https://claude.ai/chat/13fd0c76-b47e-4b0e-87c4-4c3b7ddb9b63 |
| Reachy Mini 3D model assembly | https://claude.ai/chat/c307c74c-837f-466b-984c-e6d1726e5c6b |
| Organizing conference and project materials | https://claude.ai/chat/ea541e62-c7ce-442a-a384-c6031c9fdbb0 |
| Unreadable: 10 days $10; Concept; Most Expressive robot harness; connection error; Pitch Deck; Reachy Mini article access; Social robot thesis project | e96949e1, f8afbb7a, ed4ee588, 340d264d, 21fdc84f, 2ddbd877, 18516eb1 (claude.ai/chat/…) |