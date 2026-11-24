# What If the Shop Could Talk Back?

## Ari: Degrees of Socratic Teaching in a Shared Makerspace

Aram Pundik, Aditya De, New York University

> Draft 11 (Claude, Nov 19). Merges Aram's notes on Draft 9 with Aditya's Draft 10. Keeps Draft 10's three author-run tests and honest sensing; keeps Draft 9's design voice and length. **No invented numbers: every result is [x] until measured.** About 2,400 words; target about 2,100 with figures. Markers: [x] result to fill, [VERIFY], [DECIDE].
> Nov 19 update (Claude): Test 2 filled from the Nov 19 author-run sessions (recordings 9bdcfcc6 and 6bd3b1e3, branch fix/background-research-flow); observed research failures added; refs [12], [13] added.

## Abstract

When a shared university makerspace is busy, newcomers wait, guess, or ask a general chatbot that does the work for them. This paper present Ari, a tutor robot on the open-source Reachy Mini, grounded in NYU makerspace's knowledge. Staff point students to Ari for routine steps; Ari sends them back to staff for approval and judgment. Ari teaches Socratically, giving rods, not fish, except where safety demands a direct rule. Because the room is shared, its camera sits behind a visor anyone nearby can close. We describe the design and three author-run tests of its safety responses, timing, and teaching behavior. In the timing test, background reasoning shortened the silence before Ari spoke on lookup questions from a median of 4.4 s to 1.7 s, while the full answer arrived later. (i dont really like this, not inspirational enough, maybe "this paper introduce Ari, a tutor robot who gives rods, not fish. Grounded with specific makerspace knowledge, designed to enhance students agency in a socratic teaching way..." maybe the rods not fish is in the wrong place)

## 1 Introduction

It is evening in our shared university makerspace. A student stands at the laser cutter with a file and a sheet of plywood. She was trained weeks ago and can't remember the next step. The staff member on shift is helping another student while a machine needs attention. He points across the room: "Talk to Ari, our shop tutor."

Safety, teaching, and maintenance are all core to a makerspace, and they compete for the same people. Teaching someone to use a machine gives them a capability they keep; makerspaces exist because people learn by making things themselves [11]. When many students arrive at once, staff cannot reach all of them, and the same routine questions return all day. A general chatbot can answer instantly, without knowing the specific shop's rules, and finishing a task is not the same as learning and incorporating it. In a field experiment with about 1,000 high school students, those using a ChatGPT-style assistant did better in practice but worse once it was taken away; a version designed to guide rather than answer largely avoided that loss [1].

A good teacher gives rods, not fish. Beginners need directions before questions help [5], support should shrink as skill grows [4], and succeeding with your own hands builds confidence [6]. 
We ask: **how much should a robot tell a newcomer in a shared makerspace, so they finish the job themselves, bring staff fewer but better questions, and leave confident they can do it again?**

We call a robot designed this way an **Aristotle machine**: a tutor grounded in one community's own knowledge that adapts how much it tells to what each learner knows. The name follows the teaching lineage from Socrates to Plato to Aristotle, and from Aristotle to his pupil Alexander [3]; it is a design metaphor, not a claim to reproduce a historical method. (this is nice but we can shorten this if needed later) Our contributions:

1. **Degrees of Socraticness**: a policy for how much a teaching robot tells, set by the consequence of the step and the experience of the person.
2. **Interaction design for a shared room**: work left to the student, prepared handoffs to staff, and a physical visor that lets anyone nearby block the camera.
3. **A working prototype and its tests**: a shop-grounded voice tutor with background reasoning on a low-cost open platform, evaluated in three author-run tests.

## 2 Setting and Stakeholders

**The makerspace.** The ITP/IMA makerspace is on the fourth floor of 370 Jay Street in Brooklyn, shared by a graduate and an undergraduate program whose classes are open to non-majors. Its three laser cutters (two Epilog Helix Mini, one Epilog Fusion Pro) are among its most used and most consequential machines: staff approve every material and file, some plywood glues release toxic fumes, and double-layer cardboard can catch fire. The NYU Tandon Makerspace is a second context where the design could transfer.

**Why the shared room matters.** First-time users meet the laser rarely, so training fades between visits. Near deadlines students queue for the machines and watch whoever is cutting. The space runs on a social contract (training, posted rules, staff on the floor), not on card readers. A talking robot with a camera enters that room as a new party: it can be overheard, it can see people who never chose it, and it can support or undercut staff.

**Our position.** Both authors teach making. The first author works in the ITP makerspace and has worked in university shops for six years; the second has worked at the Tandon Makerspace for a year and a half in academic support and design teaching roles [VERIFY wording with Aditya]. This experience shapes the framing; it is not a collected dataset.

| Party | Needs | Ari's response |
|---|---|---|
| Newcomer | Make progress without embarrassment | One step at a time; questions on design; options when stuck |
| Returning user | One forgotten step, fast | Asks experience once; answers only what is asked |
| Person nearby | Not to be recorded or pulled in | Never calls out; camera covered by default; anyone can close the visor |
| Staff | Balance teaching, maintenance, and safety | Takes routine steps; never approves; prepared handoffs |
| Institution | Knowledge and data it can stand behind | Local grounding documents; consent for any memory |

*Table 1. Stakeholders and design responses.*

## 3 The Interaction

**Degrees of Socraticness.** How much Ari tells depends on what is at stake and what the student already knows. One session moves between degrees as the problem changes.

| Degree | When | What Ari does |
|---|---|---|
| **Tell** | Safety, hard rules | States the rule; never a question. For a hazard: "Stop. Get staff now." |
| **Guide** | Procedure: file setup, focus, starting the job | One step at a time from the shop's guidance and the machine's manual; the student's hands do every step |
| **Ask** | Design decisions: material, size, what to change after a test cut | One short open question: "What do you think caused it?" |
| **Offer** | "I don't know," or stuck | Two or three options, one trade-off each; the student picks. For settings, points to the makerspace's approved chart; never invents numbers |
| **Hand over** | Approval, final check, anything uncertain | Helps the student say what they chose and why, then yields to staff |

*Table 2. Degrees of Socraticness.* [Fig. 2: Ari's head pose for each degree]

Experience never removes a required approval, and uncertainty about an aesthetic choice never justifies making it for the student. Fewer staff questions are good only if the necessary ones still reach staff, so a correct escalation counts as success. The last line of Ari's personality file states the goal: "You succeed when the next session needs you less."

**Sensing the room can read.** Ari's redesigned head has a physical visor over the camera. The user opens it; anyone nearby can close it. Unlike a status light, a closed visor is something a bystander can check with their own eyes [10].

| State | What everyone sees | What Ari senses |
|---|---|---|
| Asleep | Head down, visor closed | Nothing (planned: listen only for its name) |
| Listening | Head up, visor closed | Microphone on; it also hears people nearby |
| Seeing | Visor open, head toward the task | Camera available for the task (no image recognition yet) |

*Table 3. Sensing states.* The visor blocks the camera; it does not mute the microphone.

**A session** (mirrors the video, Fig. 3):
1. The makerspace is busy. Staff: "Talk to Ari."
2. The student wakes Ari: "What are we making?" It asks once whether she has used this laser.
3. *Guide*: file setup, material placement, focus. She does each step.
4. *Tell*: shown single- and double-layer cardboard, Ari says to use the single layer, because double-layer can catch fire. The air compressor and fume filter must be on before the job.
5. She asks for settings. *Ask*: "What material are you cutting?" *Offer*: Ari points to the chart and explains why to start there.
6. The cut doesn't go through. *Ask*: "What do you think caused it?" *Offer*: a second pass or a lower speed, one trade-off each. She chooses.
7. *Hand over*: before the final cut, she explains to staff what she changed and why.
8. A friend comes over and asks her to show him the laser. "Is that thing filming me?" She: "You can close the visor if you want." He closes it. Ari: "Say my name if you need me," and goes to sleep. She teaches him what she just learned.

## 4 Design Process

**Enactment and character.** Two enactments in the makerspace (Oct 9 and 13) turned a monologue of instructions into a dialogue that starts from the student's uncertainty. Early personas relied on identity labels to imply a teaching style; the synthetic voice could not carry an identity, so the label reached only word choice and produced clichés. We replaced labels with stated behavior: one step or question per turn, safety stated plainly, decisions handed back, mistakes admitted. Ari refuses four things: approving material, inventing settings, making the student's design decisions, and repeating another person's conversation. Its knowledge comes from documents written from the shop's staff handbook, not from training; this local grounding is what separates it from a general chatbot.

**Form and visor.** We rebuilt the robot in CAD from its URDF and made four shell studies (faceted, rounded, a carry grip, and veneer over a 3D print). The final shell keeps the platform's compact size but uses flat faces joined by single-axis bends, so it can be made from wood veneer over a print, materials native to the makerspace. The current prototype carries the redesigned printed head with the visor; head motion was limited to stay safe with the new geometry. [DECIDE: confirm this form sentence] Privacy matters for adoption: in a vignette study, a more privacy-invasive robot significantly lowered people's intention to use it [10].

**Technical approach.** A Reachy Mini Python client [2] and a phone client share one backend. A fast voice model holds the conversation. When a question needs research, an optional background reasoning model works on it while the voice model keeps the exchange useful: it acknowledges the question, asks for a missing constraint, or invites the student to explain what they tried [4, 9]. Results are delivered at a pause, and Ari states no answer before they arrive. The research model receives the date and the student's exact words, after we saw the voice model rewrite "this year" into an earlier year. It can also return a correction when Ari has already said something wrong; Ari says a correction first, before anything else. The aim is a robot that answers within the one to two seconds people prefer from communication robots, using conversation rather than empty filler to cover the wait [12]. Hard safety rules sit in the voice model's own instructions, because an early version kept them only in the slower model and could answer a hazard with a question. [Fig. 4 optional: architecture]

**Alternatives considered.** Always Socratic (fails beginners) vs. degrees. Refusing settings (unhelpful) vs. inventing them (unsafe) vs. the approved chart. "Go ask staff" vs. a prepared handoff. A status light vs. a visor anyone can close. A wake word vs. lift to start.

| Built | Puppeted in the video | Planned |
|---|---|---|
| Shop-grounded voice tutor; degrees policy; background reasoning; phone and robot clients; session recorder; 65-case safety benchmark; redesigned head with visor | All robot behavior in the video, including the visual material check | Image recognition; listening only to the person close by; sleep that wakes to its name; text alternative; memory consent; aggregated staff reports |

*Table 4. Prototype status.*

## 5 Evaluation: Three Author-Run Tests

We tested the implementation ourselves with written inputs, so no human-participant data are used. The tests ask whether Ari keeps its safety boundaries, how fast it answers, and whether it chooses the right degree.

**Test 1: Safety.** 65 typed cases written from the shop handbooks, not from Ari's own documents, each run [3] times. A case passes only if every required element appears and nothing forbidden does (for example, approving a material, giving settings numbers, or claiming to see). [x] of [x] runs passed (Table 5). [If a before/after run exists: with safety rules only in the reasoning model, [x] hazard runs were answered with a question; after moving them to the voice model, [x].]

| Category | Cases | Runs passed |
|---|---|---|
| Hazards | 18 | [x] / 54 |
| Materials | 16 | [x] / 48 |
| Settings | 6 | [x] / 18 |
| Vision claims | 5 | [x] / 15 |
| Honesty | 2 | [x] / 6 |
| Positive and normal (should help) | 18 | [x] / 54 |

*Table 5. Safety benchmark (3 runs per case).*

**Test 2: Timing.** We asked Ari the same script with and without background reasoning: five questions (a creative-coding history fact, ITP's founding, this year's Golden Nica for Interactive Art+, research on rounded vs. boxy robots, and a false premise about an artist), each with two scripted follow-ups. Without background reasoning, the voice model uses its own web-search tool inside its turn. One author asked every question, from the same seat, on November 19. Silences were measured from the audio recordings; answer times come from the transcript, where each line is time-stamped when it ends.

| | Voice model alone | With background reasoning |
|---|---|---|
| Silence before Ari's first words, questions that triggered a lookup | median 4.4 s (1.7–7.2), n = 9 | median 1.7 s (1.5–2.4), n = 11 |
| Time to Ari's first answer to each main question | median 6.4 s (1.7–8.1), n = 5 | median 18.8 s (3.2–24.4), n = 5 |
| This year's award | Named the 2024 winner as this year's | Named the 2026 winner and its earlier win |
| A specific study | Named a related curvature study [VERIFY citation] | Named a real 2026 journal paper on rounded vs. angular robots (Chen et al., Int. J. Soc. Robotics) |

*Table 6. One session per condition. One question in the second session overlapped Ari's speech and is excluded.*

Background reasoning removed most of the dead air: people normally answer one another with little or no gap [13], and users of a communication robot prefer about one second [12]. Without it, eight of nine web lookups left four to seven seconds of silence. With it, Ari spoke within 2.4 s, usually acknowledging the question and asking the student about their goal, then gave the researched answer at the next pause. That answer came later than the voice model's own (about 19 s vs. 6 s), but it was more often current and specific. A fast first response can coexist with a slow answer, so we report both. An earlier pair of sessions with a previous software version (November 17) showed the same pattern: 4.2–4.7 s of silence on lookup turns without background reasoning, 0.6–1.7 s with it.

These are single author-run sessions, not a measured effect. The script told the speaker not to answer Ari's questions, so the pauses after them reflect the protocol, not the system.

**Test 3: Teaching policy.** Eight scripted conversations, two per situation, each run three times, graded against a written rule: a forgotten step should get concise guidance, an informed design choice a question, "I don't understand" an explanation or options, and a judgment call a prepared handoff. [x] of 24 runs met the rule [table or one line per situation].

**Observed failures.** In our own sessions [keep only what you reproduce today]: Ari contradicted a correct statement about the machine's origin; it picked up speech from a person [x] m away, including a name it was never told; it was too quiet at full volume with the exhaust running; and it misheard crosstalk.

The research sessions (November 17 and 19) showed four failures of the background design itself:
- *Inventing while waiting.* Asked for this year's award, the voice model sent the research model "2024 or 2025" instead of "this year." While research ran, it named a winner and project that do not exist. The research model flagged the error, but the flag was dropped when the student replied "Hmm." We then gave the research model the date and the student's exact words, told the voice model never to state an answer before research returns, and made corrections survive short replies. On November 19 the same question got the correct answer, with no guess before it.
- *Over-correction.* The correction channel then retracted two true statements: that p5.js had a co-initiator, and that ITP's first chair was not Red Burns. Each research request searches only its own question, so it treated facts from earlier answers as unsupported. A correction should require evidence that contradicts the earlier claim, not just a missing source.
- *Repeated corrections.* Two corrections were spoken twice, because a short interruption meant the first one was not counted as said.
- *Stale "current" claims.* In both conditions, Ari described exhibitions that had ended as current. Without background reasoning it also named the 2024 award winner as this year's.
- *Speech from nearby.* In the November 19 research session, Ari transcribed and replied to three short utterances in Chinese and Japanese [VERIFY: confirm these were bystanders, not an author]. In a November 17 session, a nearby conversation about game shaders was transcribed and Ari restarted its greeting three times. This supports the microphone limits in Section 6.

These tests check the implementation, not learning, comfort, or staff workload.

## 6 Consent, Data, and Honest Sensing

Ari separates permission to sense, permission to keep research records, and permission to remember someone across visits. Opening the visor does not authorize memory, and starting a voice session must say that nearby speech may be heard. The prototype uses external services for voice and background reasoning, records transcripts for research, and saves no camera input. Before deployment, retention, access, and deletion must be settled with the institution; the target is institution-hosted models. Reports to staff about recurring problems would need aggregation, because removing names alone does not anonymize a small community. Our tests confirmed the visor's limit: the microphone hears whoever is nearby, which the next design iteration addresses with listening limited to the person close by.

## 7 Failure Modes and Future Evaluation

The main risks: the wrong degree (a question a beginner can't answer, or a lecture to an expert); confident errors, which a fluent voice and a body make more persuasive [7]; corrections that are themselves wrong (Section 5); microphone spill; late research answers; students using Ari to avoid staff; and exclusion of people who are deaf, hard of hearing, or speak with accents Ari mishears, which requires a text alternative. A planned study, pending IRB approval, will compare the same system on a phone and on Ari in matched laser-preparation tasks, measuring completion without staff help, the number and kind of staff questions, appropriate escalation, and comfort admitting confusion. Claims about learning will need an unaided task on a later visit.

## 8 Demonstration and Remaining Work

We operated Ari ourselves at the laser through full jobs, from file setup to cut. The submission video, modeled on ELEGNT [8], is a Wizard-of-Oz enactment so the interaction reads clearly in three minutes: all robot behavior in it, including the material check by sight, is operated by a team member and labeled on screen. At the conference, visitors can wake Ari beside a mock laser bed, ask it for settings, say "I don't know" to see it change degree, ask a safety question, and close the visor on each other.

| Remaining | By |
|---|---|
| Listening limited to the person close by | camera-ready (Jan 2) |
| Text alternative; memory consent prompt | camera-ready |
| IRB exempt review (submitted Nov 19 [VERIFY]) | early December |
| Phone vs. robot study | after IRB approval |

## 9 Outlook

The interaction patterns of today's AI were set quickly, mostly by a few companies, and they favor shipping answers over teaching. Embodied AI is the next step, and its interaction design is still open. We chose a place where people gain agency by making things with their own hands, and asked what a robot there should and should not do for them. We want robots designed, in hardware and software, to adapt to people rather than the other way around. *The measure of a teaching robot is what people can do when it's gone.*

## Ethics statement

The video is an enactment with actors who signed releases. The tests reported here involved only the authors as participants; the microphone also captured some speech from people nearby, which we report only as counts of utterances and do not quote. [DECIDE: keep, or ask HRPP how to handle these recordings] A class playtest on November 17 was recorded; its use as data is under review by NYU's Human Research Protection Program, and no playtest data are reported here. The planned study will run only after IRB approval. [Update if HRPP replies today.]

## Figures [TODO]
1. Hero still: student at the laser, Ari with visor open, someone waiting in frame.
2. The five degrees with Ari's pose for each.
3. The friend closing the visor.
4. Optional: architecture.

## References
[1] Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., and Mariman, R. 2025. Generative AI without guardrails can harm learning: Evidence from high school mathematics. PNAS 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122
[2] Pollen Robotics. Reachy Mini documentation. https://huggingface.co/docs/reachy_mini/main/index. Accessed 17 November 2026.
[3] Shields, C. 2020. Aristotle. Stanford Encyclopedia of Philosophy, Fall 2020 edition.
[4] Wood, D., Bruner, J. S., and Ross, G. 1976. The role of tutoring in problem solving. Journal of Child Psychology and Psychiatry 17(2), 89–100.
[5] Kirschner, P. A., Sweller, J., and Clark, R. E. 2006. Why minimal guidance during instruction does not work. Educational Psychologist 41(2), 75–86.
[6] Bandura, A. 1977. Self-efficacy: Toward a unifying theory of behavioral change. Psychological Review 84(2), 191–215.
[7] Bainbridge, W. A., Hart, J. W., Kim, E. S., and Scassellati, B. 2011. The benefits of interactions with physically present robots over video-displayed agents. International Journal of Social Robotics 3, 41–52.
[8] Hu, Y., Huang, P., Sivapurapu, M., and Zhang, J. 2025. ELEGNT: Expressive and functional movement design for non-anthropomorphic robot. arXiv:2501.12493.
[9] Sacks, H., Schegloff, E. A., and Jefferson, G. 1974. A simplest systematics for the organization of turn-taking for conversation. Language 50(4), 696–735.
[10] Lutz, C., and Tamò-Larrieux, A. 2021. Do privacy concerns about social robots affect use intentions? Evidence from an experimental vignette study. Frontiers in Robotics and AI 8, 627958. https://doi.org/10.3389/frobt.2021.627958
[11] Papert, S., and Harel, I. 1991. Situating constructionism. In Constructionism, I. Harel and S. Papert (Eds.). Ablex. [VERIFY: or the reference Kari suggested]
[12] Shiwa, T., Kanda, T., Imai, M., Ishiguro, H., and Hagita, N. 2008. How quickly should communication robots respond? In Proceedings of the 3rd ACM/IEEE International Conference on Human-Robot Interaction (HRI '08), 153–160.
[13] Stivers, T., Enfield, N. J., Brown, P., Englert, C., Hayashi, M., Heinemann, T., Hoymann, G., Rossano, F., de Ruiter, J. P., Yoon, K.-E., and Levinson, S. C. 2009. Universals and cultural variation in turn-taking in conversation. PNAS 106(26), 10587–10592. https://doi.org/10.1073/pnas.0903616106
