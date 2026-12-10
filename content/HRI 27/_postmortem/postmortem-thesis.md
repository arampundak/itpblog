---
date: 2026-11-29
tags: [hri27, postmortem]
source: Claude project "NYU - Thesis" (chats + project docs + project memory)
---

# Postmortem: Ari / HRI 2027 SDC

**Scope and limits.** I built this only from the Claude project "NYU - Thesis": its chats, its two project docs (`claude/question-log.md`, `claude/hri-character-landscape-2026-11.md`) and its memory notes. This project does **not** contain the sessions where the paper was drafted, the video was planned or shot, or the submission was made. Several chats opened vault files (Paper Drafts, playtest analysis, Experiments.md), but only their **file names** show up in the transcripts. Their contents don't, so no numbers from them appear here. Dates are the chat's last-update date unless the chat itself gives the meeting date.

Tags used below:
- `[unsure]`: date, number or decision not confirmed in the record
- `[chat-only]`: exists only inside a Claude chat, not in any file I could see

---

## 1. Timeline

| Date | What happened | Chat |
|---|---|---|
| 2026-10-08 | Nasif office hours. Concept "Jig Sawyer, Jr.": small wooden Socratic tutor on Reachy Mini for the ITP shop. It speaks only when addressed, asks before using its camera, defers risky decisions to staff and uses only shop docs. Success = a newcomer runs a machine alone on their second visit. | Jig Sawyer Jr. shop robot project |
| 2026-10-08 | SDC deadline first flagged while drafting the Yuhan Hu intro reply. | Reply to Yuhan Hu intro |
| 2026-10-12 | Arjun and Ryan give feedback on a draft abstract and talk (date from the "Thesis discussion, 12/10" note). | SDC paper and thesis discussion / thesis discussion - arjun ryan |
| 2026-10-13 | Niko office hours: wood, video, "paring back" character, critique of a three-robot comparison. | Office hours Niko |
| 2026-10-14 | SDC rules checked: Nov 20 deadline, Jan 2 camera-ready, teams of 2-5, theme "Robots in Public Spaces", 4-page extended abstract, optional video up to 3 min. Ari and thesis split into two projects. | Thesis materials organization |
| ~2026-10-14 `[unsure]` | Kari office hours: SDC is a go ("about 20% done"), shop is only semi-public, consent → visor concept. | Office hours with Kari |
| Mid-Oct | Robot renamed from Jig Sawyer, Jr. to Ari. Reason not recorded `[unsure]`. | (project memory) |
| ~2026-10-15 | Yuhan Hu meeting debrief: "what does the body add beyond a camera?" | Embodied AI social behavior research (later titled "Yuhan Hu") |
| 2026-10-17 | Sarah Rothberg: tool vs character; degree of social expression as a design variable. | Office hours Sarah Rothberg |
| 2026-10-18/19 | "Reachy Mini Experiment 2" written up. Advisor-lag finding. Four explorations planned. | Thesis 4 research-by-making blog |
| 2026-10-26 | Malte Jung research statement: Ari as designed is dyadic, not a human-human test. | Malte Jung |
| 2026-10-31 | Ian (shop staff): process combinations, overhearing problem, bandsaw/laser over 3D printer. | Office hours with Ian shop staff |
| 2026-11-01 | F (Hebrew recording): "why a body?" Claude proposes a robot / speaker / phone comparison. | Talk with Balaga |
| 2026-11-12 | Kari and Cody review the paper draft: fits the brief, but the pedagogy claims are unsupported. | Office hours with Kari and Cody |
| 2026-11-16 | Vault file `Shoot plan 16-11.md` exists (name only seen) `[unsure: date read from file name]`. Thesis proposal drafted with an "Ari learnings" list. | Aram Pundik project proposal |
| 2026-11-17 `[unsure]` | Playtest. Analysis file `ari-playtest-17:11-analysis.md`. Reading "17:11" as 17 Nov is an assumption. | (file name seen in Robot concept for thesis) |
| 2026-11-18 | Landscape doc written. Claude: "two days from now, if Ari is still going in." | HRI research on robot personas |
| 2026-11-20 | SDC submission deadline. The submission itself is **not recorded** in this project. | none |
| 2026-11-23 | Alumni calls (Rashida, Sam Hafferty, Fletcher Bach). Fletcher favored Ari. `question-log.md` created. | Alumni talk Rashida / Sim/Sam Hafferty / Fletcher Bach |
| 2026-11-24 | Aram says he is happy with the SDC project. Next: notification Dec 18. | HRI conference deadlines |
| 2026-11-25 | Playtest findings used as thesis material. | Robot concept for thesis |
| Upcoming | Notification Dec 18, 2026. Camera-ready Jan 2, 2027. HRI 2027 in Santa Clara, Mar 8-12, 2027. | (checked in several chats) |

---

## 2. Decisions and why

| Decision | Reason given at the time | Driven by |
|---|---|---|
| Use Reachy Mini as the platform | Not stated in this project `[unsure]` | Aram |
| Enter the HRI 2027 SDC with the shop tutor | Brief fit; a concrete vehicle for the PDS course | Kari suggested it; Aram decided |
| Ari is **not** the thesis; it's the PDS project and a stepping stone | Aram wants the thesis broader and set elsewhere | Aram (Kari later asked "why not Ari?") |
| Split help by consequence and reversibility: irreversible or unsafe → direct answer; reversible and learnable by a test cut → back to the student. This replaced the "procedure vs design" split. | The procedure/design line was blurry (laser settings are both). Worked-example research says novices need guidance. | Claude proposed (Oct 12-14); Aram adopted it (cited as "the rule I developed for Ari" in the Nov 16 proposal) |
| Physical visor over the camera: the student opens it, anyone can close it, plus a spoken disclosure | Voice goes to Hugging Face and transcripts go to OpenAI with nothing on the robot showing it. Consent should be a tactile act. | Kari raised consent; Aram designed the visor |
| Call it a design-centric extended abstract, not a "scientific paper" | That is what the SDC call asks for | Claude |
| Put the explorations on Ari inside the SDC, not separate studies | One robot, one set of sessions, written up twice | Claude recommended; Aram agreed |
| Move safety and mode rules into the profile, out of the advisor layer | The advisor note arrives one turn late | Claude proposed the fix; whether it was implemented is `[unsure]` |
| After two unanswered Socratic questions, Ari offers options | Pure Socratic questioning frustrated beginners | Aram (from testing) `[unsure which test]` |
| Name-based identification instead of face recognition | Face recognition is biased (Kari); the expert-recognition claim was hand-wavy | Kari's critique; Claude called it a good move |
| Wood shell (veneer over a 3D-printed form, flat faces, single-axis bends) | Move away from a white-plastic medical look. Thin milled solid wood warps. | Aram; Niko and Ian gave fabrication advice. Claude said foam is fine before the deadline. Final submitted form `[unsure]` |
| Tutor → "mediator" framing; success measured by hand-offs to people | Kari's band-aid warning; the solo-competence metric contradicts the thesis | Claude proposed (Nov 12). **Not adopted** per question-log. Paper's final metric `[unsure]` |
| Drop the Aristotle-vs-Socrates framing; rewrite pedagogy against named models (direct instruction, scaffolding, cognitive apprenticeship) | We know little about how Aristotle taught; "Socratic" is not a learning model | Kari; Claude reinforced. Whether the final paper changed `[unsure]` |
| Video | Niko: tell a human story. Claude: plan it now; up to 3 min, encouraged. | Concept, script and whether it was submitted are not in this project `[unsure]` |

---

## 3. Experiments and results

### Run (some evidence exists)

| What | Setup | Result | Raw data |
|---|---|---|---|
| Reachy Mini Experiment 2 (Aram + Aditya, before Oct 18) | Character written as a profile (identity, sass and warmth levels) plus a grounding doc of shop knowledge, loaded into a Hugging Face voice model. A Mac app sends the last 24 utterances plus shop and teaching docs to OpenAI after each utterance and injects an advisory note. | Qualitative: the advisor is not called by the voice model. It runs after every utterance, so it can only shape the *next* reply (one-turn lag). Safety mode decisions are advised late. No timing numbers. | Vault post "Reachy Mini Experiment 2" `[location unsure]` |
| Playtest (`Blog 10. Playtest.md`, `ari-playtest-17:11-analysis.md`) | N, participants, task and conditions **not in this project** `[unsure]` | A participant asked "When did you learn my name?" Ari invented steps confidently and accepted every claim, including a stroke width off by a factor of ten. | Vault, Project Development Studio folder |
| Form A/B tests | N and method unknown `[unsure]` | People preferred rounder shapes than Aram's | Unknown; possibly Blog 05 Prototypes or Blog 07 Pin-Up `[unsure]` |
| Socratic mode in use | Unknown `[unsure]` | Pure Socratic questioning frustrated beginners → rule: offer options after two unanswered questions | Unknown |
| Perception disclosure `[unsure]` | Unknown | Claude's Nov 16 proposal draft said "people trusted the robot more when it told them what it could see and hear." The v2 draft dropped it. Source not found; treat as unverified. | Unknown |

**No numeric results** (counts, ratings, timings) for any Ari test appear anywhere in this project.

### Planned only (no results recorded here)

- **Character dosage:** flat / medium / high sass-warmth profiles, 3-5 students. Record task completion, questions asked, how they described Ari.
- **Advisor lag:** about 10 scripted prompts (half safety, half design). Log when the student stopped, when Ari replied and when the note arrived. Fix to test: rules in the profile.
- **Attention by head orientation:** head turns to the speaker vs. stays static, with bystanders present. Do people know who Ari is addressing?
- **Visor / disclosure:** no signal vs. visor plus spoken permission. Three check-in questions, plus observing whether people lower their voices or turn away.
- **Bystander-acknowledgment pilot** in the shop (Claude, Oct 13).
- **Robot vs. speaker-only vs. phone comparison** (Claude, Nov 1). Later moved into the thesis plan as a "voice-only comparison."
- **Test in a second, more public makerspace,** e.g. Tandem (Kari).
- **Ian:** Wizard-of-Oz session and a logged week of question types (asked for, not done).

Claude advised picking three of the four explorations before Nov 20. Which ones ran is `[unsure]`.

---

## 4. Failed or cut

- **Advisor layer as the safety mechanism.** Structurally one turn late. The fix was proposed; implementation `[unsure]`.
- **Pure Socratic tutoring.** Frustrated beginners, and it conflicted with the worked-example literature. Replaced by "offer options after two unanswered questions" plus the reversibility rule.
- **Confident hallucination.** Invented steps; accepted a stroke width off by 10x. Unresolved in the record.
- **Aristotle-vs-Socrates framing.** Kari told him to drop it on Nov 12. Removal in the final paper `[unsure]`.
- **"Procedure vs design" split.** Replaced by consequence and reversibility.
- **Key phrases "US manufacturing decline" and "shrinking society."** Claude recommended cutting them as scope creep. Whether they were cut `[unsure]`.
- **Three-robot comparison.** Niko: a flawed controlled experiment; comparison is design inquiry. Fate `[unsure]`.
- **Wood before the deadline.** Claude advised against spending pre-deadline time on it. What shipped `[unsure]`.
- **Face recognition / expert recognition.** Critiqued for bias; name-based identification used instead.
- **3D printer in scope.** Kari wanted 3D printers and Glowforge-style lasers covered; Ian said start with predictable-failure machines (laser, bandsaw). Unresolved in the record.
- **Name "Jig Sawyer, Jr."** Dropped for "Ari." Reason not recorded.

---

## 5. Files and artifacts

Vault root: `/Users/arampundik/Documents/NYU/itpblog/content/` (Quartz blog, published at arampundak.github.io/itpblog).

| Name | What it is | Where |
|---|---|---|
| `Paper Draft 7.md`, `Paper Draft 17.md` | SDC paper drafts. The numbering suggests at least 17 drafts `[unsure]`. Final submitted version not identified. | Vault `HRI 27/` |
| `Shoot plan 16-11.md` | Video shoot plan. Claude referred to its Wizard-of-Oz cues. | Vault `HRI 27/` |
| `Experiments.md`, `Research questions.md`, `Manifesto notes - ideas from the SDC talks.md`, `SDC thoughts 1310.md`, `SDC thoughts 2610.md` | SDC working notes | Vault `HRI 27/` |
| `profile_ari_1.md`, `Grounding Doc 2.md` | Ari's character profile and shop knowledge doc | Vault `Project Development Studio/` (likely also in the repo `[unsure]`) |
| `ari-playtest-17:11-analysis.md`, `Blog 10. Playtest.md` | Playtest analysis and write-up | Vault `Project Development Studio/` |
| `User Journey 1.md`, Blogs 03-08 (TADM & Pitch Deck, $10 in 10 days, Prototypes, Desk Critique, Pin-Up, World-setting), `Office hours with Pedro 2109.md` / `0510.md`, `8th class - Notes.md` | PDS course record | Vault `Project Development Studio/` |
| Posts "Reachy Mini Experiment 2", "Reachy Mini Software", "Thesis thoughts 1810", "Entering the HRI 2027 Student Design Competition", the Thesis 4 research-by-making post | Blog posts (seen as wikilinks) | Vault `[exact paths unsure]` |
| `Thesis/Thesis 5 - Project Proposal Outline.md` | Thesis proposal v2 (contains the "What I learned from Ari" list). Written into the vault by Claude on Nov 16-17. | Vault |
| Project Proposal Outline (Google Doc) | Proposal template (was blank when checked) | Google Drive, NYU account |
| Ari code | Shared GitHub repo with Aditya | **URL not recorded** `[unsure]` |
| SDC submission PDF, video file | Final deliverables | **Not referenced anywhere in this project** |
| `claude/question-log.md` | Thesis question history and open objections | Claude project doc |
| `claude/hri-character-landscape-2026-11.md` | HRI landscape scan (Nov 18) | Claude project doc |
| Debriefs: Kari, Niko, Yuhan Hu, Rothberg, Ian, F, Kari/Cody | Meeting analyses | `[chat-only]` unless you pasted them into the vault |
| "Why a body" answer set (consent made visible, belongs to the place, catalyzes human contact) | Argument draft | `[chat-only]`, Talk with Balaga |
| "Who might the design exclude" candidate list (hard of hearing, non-native speakers, non-consenting, bystanders, people who find Socratic patronizing) | Required SDC section, as hypotheses | `[chat-only]`, Thesis 4 blog chat. Whether it went into the paper `[unsure]` |
| Advisor-lag and visor test protocols | Test designs | `[chat-only]`, Thesis 4 blog chat |
| Mechanism list (overreliance, skill erosion, authority attribution, sycophancy, displacement of peer help, homogenization) | Theory base | `[chat-only]`, Arjun/Ryan chat |
| Unapproved blog drafts (Yuhan Hu, Ian, Kari/Cody) | Each needs the speaker's permission | `[chat-only]` |

---

## 6. People

- **Aram:** concept, design, form, visor, character, paper, playtests.
- **Aditya De:** coding and system architecture; shared repo; co-wrote Ari's profile and grounding doc. Named as co-entrant in the Oct 18 blog draft. Final author list `[unsure]`. Who built the advisor app `[unsure]`.
- **Kari (Love):** suggested the SDC; biweekly office hours. Raised semi-public vs public, consent (→ visor), mic and wake word, said no IRB needed for the SDC. Nov 12 critique: pedagogy, Aristotle, bias, AI-sounding prose.
- **Cody:** joint review with Kari on Nov 12. Role not recorded `[unsure]`.
- **Niko (ITP resident):** wood and fabrication; human-story video; "paring back" character; three-robot comparison critique; offered a boat-builder contact via Sam.
- **Nasif (thesis advisor):** framing ("find the frame"); asked whether robots can have agency in how they treat us.
- **Pedro:** PDS instructor; framework for the course.
- **Arjun:** feedback on the abstract and talk; offered study-design help; teammate candidate `[unsure if on the final team]`.
- **Ryan:** feedback; "where is the student" question; structure of "build in the shop, then test in a different place."
- **Ian (shop staff):** process-combination value; overhearing undermines "less judged"; suggested handset or phone; bandsaw/laser first; machine nicknames.
- **Yuhan Hu (Apple, ELEGNT):** "why a body over a camera"; agreed to meet again once there's a concise paper.
- **Michael Suguitan:** introduced Yuhan Hu.
- **Sarah Rothberg:** tool vs character; degree of social expression as a variable; asked his position on automation and labor.
- **F (Talk with Balaga):** "why a body"; withdrawal-from-people objection.
- **Aden:** suggested contact for running Ari on ITP servers instead of Hugging Face `[unsure role]`.
- **Fletcher Bach:** after submission, favored Ari as a thesis base.
- **Claude:** verified SDC rules and citations; proposed the reversibility rule and explained the advisor-lag finding; flagged the mic gap in the visor, the embodiment-increases-trust problem and the success-metric contradiction; designed the test protocols; wrote the proposal drafts.

---

## 7. Blog candidates

1. **"Ari answers one turn late."** A concrete systems finding: an asynchronous reasoning layer can't carry safety decisions in a voice robot.
2. **"When did you learn my name?"** What one playtest line revealed about memory, consent, and a visor that covers the camera but not the mic.
3. **"Ask, then offer options."** How Socratic tutoring failed beginners and turned into a rule based on consequence and reversibility.

---

## 8. Portfolio candidates (robotics hiring manager)

| Piece | Why it convinces | Cleanup needed first |
|---|---|---|
| Ari system diagram plus the advisor-lag analysis | Shows you read a real robot stack (daemon / SDK / app, voice model, async advisor) and found a safety-relevant flaw | Implement the fix and measure before/after timings. Redraw the data flow. Remove keys from the repo. |
| Visor consent mechanism | Physical design answering a privacy problem; strong industrial design signal | Resolve the mic gap. Photos and a short clip. Evidence from at least one test session. |
| Character profile as a versioned spec (profile v1 → changes after the playtest) | Maps directly onto "character bible" roles | Show the diff between versions and the reason for each change. Credit Aditya. |
| Playtest analysis | Shows you test and change the design | Add N, task and method. Anonymize participants. Separate observations from interpretation. |
| Form iterations and A/B results | Your industrial design strength | Show how you answered the "rounder" preference, not just the result. |
| SDC paper and video | External validation if accepted | Pedagogy section against named models. Remove AI-sounding phrasing (Kari flagged it). |

Across all of these: keep a clear line from Tuesday Labs work (NDA/IP), and credit collaborators by name.

---

## 9. Open questions and loose ends

- **Acceptance:** notification Dec 18. If accepted, camera-ready Jan 2 requires a completed design project, which means a working Ari by early January.
- **Submission record:** which draft was submitted, the final author list, whether the video went in. None of this is in this project.
- **Which explorations actually ran,** and where the raw data and logs are.
- **Advisor-lag fix:** implemented or not.
- **Mic disclosure:** wake word, directional mic or visible listening signal. Undecided in the record.
- **Hallucination and over-agreement** (invented steps, the 10x stroke width): no fix recorded.
- **Data flow** to Hugging Face and OpenAI; the ITP-server option via Aden.
- **"Why a body?"** Still in the unanswered objections in `question-log.md`.
- **Success metric:** solo competence or hand-offs to people. Final choice `[unsure]`.
- **"Who might the design exclude":** whether the paper answers it.
- **Follow-ups owed:** Yuhan Hu (concise paper; send the Tuesday robot after its reveal); Ian (Wizard-of-Oz session; permission for the blog post); Kari (intro to Natalie Friedman or Wendy Ju); permissions for the pending blog drafts.
- **HRI 2027:** you plan to attend in person whether or not the paper is accepted.