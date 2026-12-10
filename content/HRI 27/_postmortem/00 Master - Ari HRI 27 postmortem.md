---
date: 2026-11-29
tags: [hri27, postmortem]
---

# Ari / HRI 2027 SDC: master postmortem

This note merges three reports with what is in the vault, Drive and the HRI Claude project:
- [[postmortem-aaram-v1]] (the repo and the Claude Code sessions)
- [[postmortem-project-development-studio]] (the PDS Claude project)
- [[postmortem-thesis]] (the Thesis Claude project)

Not covered yet: Aditya's machine and Draft 10, the 7 unreadable early PDS chats, the final video file and the raw footage.

---

## 1. Fix before camera-ready: claims in the submitted paper vs. evidence

Notification is Dec 18, 2026 and camera-ready is Jan 2, 2027. Every number in the paper needs a file behind it.

| Claim in Draft 17 | Evidence found | Status | Action |
|---|---|---|---|
| Safety: 184/195 runs, 60/65 cases (Table 3) | Aram says Aditya ran it. No results JSON exists in the repo, its git history, the vault or Drive. A PDS chat check on Nov 20 found no run. Grading method (keyword checks only, or with `--judge`) unknown | **Unbacked until the file exists** | Get from Aditya: the results JSON, the run date, the profile used, and whether `--judge` was on. If he can't find it, rerun and correct the table |
| Silence before speaking: 4.4 s vs 1.7 s (5.2) | Measured from test04 audio in the "Voice model inference testing" chat. No script saved; a rougher re-check gave 3.9 / 1.4 s | Plausible, not reproducible | Recompute with a saved script from `recordings/20261119-144544_9bdcfcc6` (off) and `20261119-145215_6bd3b1e3` (on) |
| Full answer: 18.8 s vs 6.4 s (5.2) | The same chat found these were measured from transcript line ends, not audio | **Flagged as mismeasured, still in the paper** | Recompute from audio or cut |
| Playtest: a student completed a paper cut in about 19 min; only staff contact was file check and laser key (5.3) | [[Blog 10. Playtest]] and the playtest analysis: about 4 people cut, every one needed a person (Aram or a classmate) from Illustrator to the laser. The inference chat could not confirm the completed cut in the transcript. No written student permission on file, only the HRPP email | **Contradicts the blog** | Find the session in `recordings/20261117-*`, confirm what happened, reword 5.3 to match, get the student's written OK |
| Voice backend described only as Pollen's hosted service | PDS chat (Nov 8): Hugging Voice, Gemma 4 31B per its writeup | Incomplete | Verify, then name it at camera-ready. Visitors were told "small Qwen running locally": correct that wherever it appears |
| Prototype saves no camera input | True from Nov 14 on; the 4 Nov 13 recorder-test sessions have camera.mp4 | Fine, minor | None |
| "The next version enforces safety first" | A SAFETY FIRST block has been in the profile since `73db405` (Nov 14) | Partly done | Measure it in the rerun |
| Submission video | Shot as a scripted, puppeted (Wizard of Oz) shoot | Unknown whether the paper or the video says so | Check the paper text; if it isn't stated, add one line at camera-ready |

---

## 2. Hardware and repo safety (this week)

- **Sleep pose.** The patch that stops the visor head from hitting the body lived only in `.venv`. By Nov 29 the `.venv` was back to the stock pose. With the visor head on, **do not press Off in the desktop app**: use the Director's Sleep, or run the daemon with `--no-goto-sleep-on-stop`. Save the patch to git as a patch file.
- **Limits.** `hardware/ari_limits.json` is never read; the limits are copied by hand into `move_head.py`. Wire it in before claiming "embodiment safety" anywhere.
- **Unpushed work.** `71df3d0` (test03) exists only on the laptop. Push it to a branch.
- **Recordings** (949 MB, the only evidence behind 5.2 and 5.3) exist only in `~/dev/aaram-v1/recordings/` and a git stash. Back them up privately.
- **Anthropic key** pasted in a chat on Nov 13: rotate it, and don't share session log `6fb06383`.
- **The repo is public** (Aditya's account) and contains staff first names, a third-party Epilog PDF and local paths. Decide with Aditya: private, or clean it.
- **Borrowed Lite.** It has to go back intact with its stock head. Whether the wireless unit arrived is not recorded anywhere.

---

## 3. Timeline (merged)

| Date | Event |
|---|---|
| Sep 25 | Speech pipeline research; thesis chats begin |
| Oct 3 | Day one on the borrowed Lite: mic silent, ribbon cable installed upside down |
| Oct 7 | Upstream base of the fork (`2e43e80`) |
| Oct 8 | Nasif office hours, concept "Jig Sawyer, Jr."; work split into separate Claude projects |
| Oct 11 | Fusion assembly of the stock robot from the URDF plus a kinematics solver |
| Oct 12–17 | Arjun and Ryan, Niko, Kari (SDC is a go, consent leads to the visor), Yuhan Hu, Sarah Rothberg; reversibility rule adopted |
| Oct 14 | First grounding docs (Aram), first background advisor on OpenAI (Aditya) |
| Oct 20 | Pin-up; SDC rules and timeline revised; persona moved into its own profile |
| Oct 20–27 | Demographic persona dropped; advisor moved to "only when asked" (`research_question`) |
| Oct 26–31 | Malte Jung statement; Ian office hours (overhearing problem) |
| Nov 8 | Backend identified as hosted Hugging Voice |
| Nov 9–10 | Repo moved out of iCloud to `~/dev`; advisor switched to Claude (Aram's request) |
| Nov 12 | Kari and Cody review the draft: pedagogy claims unsupported. Form research; visor replaces the hat |
| Nov 13 | Session recorder built; memory leak ("everyone is Aditya") found, memory off; safety benchmark written (65 cases) |
| Nov 14–15 | Head interfaces measured; STEP sub-assemblies; antenna motors and mic array stay |
| Nov 16 | Visor head built; ROM calibrated; stock sleep pose found unsafe; Director built; **video shoot** |
| Nov 17 | ROM-limits branch; class playtest (16 sessions, about 116 min); advisor pilot |
| Nov 18–19 | Advisor fixes (test02, test03); test04 off/on recorded; Aditya's `fix/background-research-flow` |
| Nov 20 | Paper (Draft 17, ACM) and video submitted |
| Nov 23–25 | Playtest analysis; alumni calls; playtest findings used for the thesis |
| Nov 24 | Wood shell limited to single-axis curves; 0.6 mm iron-on veneer ordered |
| Dec 18 | Notification |
| Jan 2 | Camera-ready |
| Mar 8–12 | HRI 2027, Santa Clara |

---

## 4. Open items resolved by cross-checking the reports

- **Advisor OpenAI to Claude:** Aram asked on Nov 10 (session `8e304e71`); pushed as branch `anthropic-reasoner` on Nov 14.
- **Safety rules into the voice model (the "one turn late" problem):** done as the SAFETY FIRST block in the profile (`73db405`).
- **Advisor lag:** fixed in design, not by moving everything into the profile. The advisor now runs only when called, and Ari bridges the wait (`d9841e6`, `f3e1252`, `71df3d0`).
- **Repo location:** `~/dev/aaram-v1` since Nov 9.
- **"Chat-only" items that are actually in the vault:**
  - STEP sub-assemblies: `HRI 27/Claude outputs/`
  - playtest template SVGs: `Project Development Studio/Playtest 11-17/`
  - Epilog chart: repo `Claude outputs/`
- **Blog status:** [[Blog 08. World‐setting]] and [[Blog 10. Playtest]] are both `draft: false`. There is no Blog 09 in the vault.
- **Mic fixes** (voice-detection threshold, direction of arrival): designed in the IRB chat, never committed. The paper calls them future work, which is consistent.

---

## 5. Still only in chats (rescue into the vault)

PDS project:
- "Inside Ari" conversation timeline HTML (chat "reachy-mini-conversation-app command"). **Portfolio material.**
- Fusion assembly and kinematics scripts (chat "Reachy Mini 3D model assembly")
- Conversation-architecture print doc (Claude Docs, chat "Document format for printing")
- Booth diagrams (chat "staging desk")
- Pedro office hours 5/11, pin-up and desk-critique transcriptions; revised timeline; form-development brief

Thesis project:
- Debriefs not yet in `Thesis/`: Sarah Rothberg, Ian (Oct 31), Malte Jung, F (Talk with Balaga), Kari and Cody (Nov 12), Arjun and Ryan
- The "why a body" answer set
- The "who might the design exclude" list
- The mechanism list
- The advisor-lag and visor test protocols

Also check by hand: the 7 unreadable early PDS chats.

---

## 6. What goes where

### Blog posts
Existing posts already cover the arc up to the playtest (Blog 02–10).

| # | Post | Built from | Blocked by |
|---|---|---|---|
| A | **Ari, from shop problem to HRI submission.** What was claimed, what could be shown, what broke | this note, Draft 17, [[Experiments]] | Section 1 resolved (safety JSON, playtest wording) |
| B | **Redesigning a robot's head without breaking its kinematics.** Fixed interfaces, visor, ROM calibration, the sleep pose that would have crashed it | head-interfaces doc, `ari_limits.json`, CAD | Photos and renders of the built head |
| C | **Don't let the robot go quiet.** Advisor after every utterance (one turn late), then on request, then bridging the wait; test01–04 | `inference-test-01.md`, recordings, commits | Recomputed timings |
| D | **Making the video.** Brief 1 to 9, the HTML storyboard, the printed script with the actors, and the puppeted shoot with the Director | Video briefs, storyboards, [[Shoot plan 16-11]], `ari_director/` | Final video and stills; say plainly it was operator-driven |
| E | Optional: **"When did you learn my name?"** Memory, overhearing, and a visor that covers the camera but not the mic | memory leak (Nov 13), playtest | Can be a section of A |

### Archive only (stays in the vault, linked from this note)
Paper drafts 1–17 and the Drive drafts, video briefs 1–9, the talks with Aditya, office-hour notes, the IRB thread, Today's tests, voice takes, backups.

### Portfolio artifacts (for the website rebuild)

| Artifact | Cleanup first |
|---|---|
| Ari case study page | Built from post A; credits for Aditya and Pollen; Wizard of Oz disclosure |
| Visor head | Renders, a one-page interface drawing, a ROM envelope visual; separate your CAD from the reference meshes |
| Director (Wizard of Oz console) | Hosted mock with no robot, plus a 30 s screen capture from the shoot; state that it was AI-assisted and what your part was |
| Advisor architecture and "Inside Ari" timeline | Rescue the HTML; redraw with the Claude advisor and the hosted voice model; credit Aditya for the first advisor |
| Safety benchmark harness and results chart | Needs the real results file |
| Storyboard v4 | Ready |
| **Hold back** | The video unless labeled; the advisor on/off study until it is recomputed |

---

## 7. Asks

**Aditya**
- Safety results JSON, run date, profile, and `--judge` yes/no
- Draft 10
- Who operated the Director on set
- Status of `ari-study`
- Decision on the public repo
- How he wants to be credited on each piece

**Aram**
- Which recording is the playtest student in 5.3; his written permission
- Whether the paper or video says the video was operator-driven
- Where the final video file and the raw footage live
- Photos of the built head
- Return plan for the borrowed Lite
