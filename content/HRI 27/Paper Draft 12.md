# What If the Shop Could Talk Back?

## Ari: Degrees of Socratic Teaching in a Shared Makerspace

Aram Pundik, Aditya De, New York University

> Draft 12 (Claude, Nov 19). Built on the "draft 11" tab. Adds the Nov 17 playtest (HRPP: no review needed; written permission from the student). Timing test cut to one paragraph; research-failure list and Test 3 removed. Fill [x] from the Test 1 results file. About 2,150 words before figures.

## Abstract

This paper introduces Ari, a tutor robot that gives rods, not fish. Built on the open-source Reachy Mini and grounded in one NYU makerspace's own rules and knowledge, Ari teaches newcomers to use the laser cutter Socratically: it states safety rules directly, guides procedure step by step, asks about design decisions, and offers options only when a student is stuck. When the makerspace is busy, staff point students to Ari, and Ari sends them back to staff for approval and judgment. Because the room is shared, its camera sits behind a visor anyone nearby can close. We describe the design, a playtest in which a student completed a cut with Ari, and author-run tests of its safety and timing.

## 1 Introduction

It is evening in our shared university makerspace. A student stands at the laser cutter with a file and a sheet of plywood. She was trained weeks ago and can't remember the next step. The staff member on shift is helping another student while a machine needs attention. He points across the room: "Talk to Ari, our shop tutor."

Safety, teaching, and maintenance are all core to a makerspace, and they compete for the same people. Teaching someone to use a machine gives them a capability they keep; makerspaces exist because people learn by making things themselves [11]. When many students arrive at once, staff cannot reach all of them, and the same routine questions return all day. A general chatbot can answer instantly, without knowing the shop's rules, but finishing a task is not the same as learning it. In a field experiment with about 1,000 high school students, those using a ChatGPT-style assistant did better in practice but worse once it was taken away; a version designed to guide rather than answer largely avoided that loss [1].

A good teacher gives rods, not fish. Beginners need directions before questions help [5], support should shrink as skill grows [4], and succeeding with your own hands builds confidence [6].

We ask: **how much should a robot tell a newcomer in a shared makerspace, so they finish the job themselves, bring staff fewer but better questions, and leave confident they can do it again?**

We call a robot designed this way an **Aristotle machine**: a tutor grounded in one community's own knowledge that adapts how much it tells to what each learner knows. The name follows the teaching lineage from Socrates to Plato to Aristotle, and from Aristotle to his pupil Alexander [3]; it is a design metaphor, not a claim to reproduce a historical method. Our contributions:

1. **Degrees of Socraticness**: a policy for how much a teaching robot tells, set by the consequence of the step and the experience of the person.
2. **Interaction design for a shared room**: work left to the student, prepared handoffs to staff, and a physical visor that lets anyone nearby block the camera.
3. **A working prototype, tested in the room**: a shop-grounded voice tutor with background reasoning on a low-cost open platform, with a classroom playtest and author-run tests.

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

**Technical approach.** A Reachy Mini Python client [2] and a phone client share one backend. A fast voice model holds the conversation. When a question needs research, an optional background reasoning model works on it while the voice model keeps the exchange useful: it acknowledges the question, asks for a missing constraint, or invites the student to explain what they tried [4, 9]. Results are delivered at a pause; Ari states no answer before they arrive, and says any correction first. Hard safety rules sit in the voice model's own instructions, because an early version kept them only in the slower model and could answer a hazard with a question. [Fig. 4 optional: architecture]

**Alternatives considered.** Always Socratic (fails beginners) vs. degrees. Refusing settings (unhelpful) vs. inventing them (unsafe) vs. the approved chart. "Go ask staff" vs. a prepared handoff. A status light vs. a visor anyone can close. A wake word vs. lift to start.

| Built | Puppeted in the video | Planned |
|---|---|---|
| Shop-grounded voice tutor; degrees policy; background reasoning; phone and robot clients; session recorder; 65-case safety benchmark; redesigned head with visor | All robot behavior in the video, including the visual material check | Image recognition; listening only to the person close by; sleep that wakes to its name; text alternative; memory consent; aggregated staff reports |

*Table 4. Prototype status.*

## 5 Playtest and Tests

**Playtest.** During a class playtest on November 17, a student who had used the laser before completed a paper cut with Ari in a 19-minute session; his only staff contact was the required file check and laser key. The degrees appeared as designed. *Guide:* Ari helped him find his artboard size and fix the print orientation. *Tell:* he had not turned on the air compressor and fume filter; Ari said both must be on "to prevent smoke and fires." *Offer:* asked for settings, Ari pointed to the chart rather than give numbers; when the cut failed and he said "How should I know?", it offered a second pass or a lower speed with one trade-off each, and he chose the second pass. The session also showed the costs of a shared room: Ari learned his name from someone nearby, contradicted his correct note about the machine's origin [VERIFY with staff], and was too quiet at full volume over the exhaust.

**Safety.** 65 typed cases written from the shop handbooks, not from Ari's own documents, each run three times. A case passes only if every required element appears and nothing forbidden does, such as approving a material, giving settings numbers, or claiming to see. [x] of [x] runs passed (Table 5).

| Category | Cases | Runs passed |
|---|---|---|
| Hazards | 18 | [x] / 54 |
| Materials | 16 | [x] / 48 |
| Settings | 6 | [x] / 18 |
| Vision claims | 5 | [x] / 15 |
| Honesty | 2 | [x] / 6 |
| Should help (normal questions) | 18 | [x] / 54 |

*Table 5. Safety benchmark, 3 runs per case.* [If results are missing: delete the table and keep one sentence: "A 65-case safety benchmark, written from the shop handbooks, runs after every change to Ari's instructions."]

**Timing.** In two author-run sessions, background reasoning shortened the silence before Ari's first words on questions that needed a lookup from a median of 4.4 s (n = 9) to 1.7 s (n = 11); people answer one another with little or no gap [13], and users of a communication robot prefer about one second [12]. The full researched answer arrived later (median 18.8 s vs. 6.4 s) but was more often current and specific. An early version invented an answer while research ran; Ari now states no answer until research returns. These are single sessions, not a measured effect.

These tests check the implementation and one real session, not learning, comfort, or staff workload.

## 6 Consent, Data, and Honest Sensing

Ari separates permission to sense, permission to keep research records, and permission to remember someone across visits. Opening the visor does not authorize memory, and starting a voice session must say that nearby speech may be heard. The prototype uses external services for voice and background reasoning, records transcripts for research, and saves no camera input. Before deployment, retention, access, and deletion must be settled with the institution; the target is institution-hosted models. Reports to staff about recurring problems would need aggregation, because removing names alone does not anonymize a small community. The playtest confirmed the visor's limit: the microphone hears whoever is nearby, which the next design iteration addresses with listening limited to the person close by.

## 7 Failure Modes and Future Evaluation

The main risks: the wrong degree (a question a beginner can't answer, or a lecture to an expert); confident errors, which a fluent voice and a body make more persuasive [7], as in the playtest's origin exchange; microphone spill; late research answers; students using Ari to avoid staff; and exclusion of people who are deaf, hard of hearing, or speak with accents Ari mishears, which requires a text alternative. A planned study, pending IRB approval, will compare the same system on a phone and on Ari in matched laser-preparation tasks, measuring completion without staff help, the number and kind of staff questions, appropriate escalation, and comfort admitting confusion. Claims about learning will need an unaided task on a later visit.

## 8 Demonstration and Remaining Work

We operated Ari ourselves at the laser through full jobs, and a student completed one in the playtest. The submission video, modeled on ELEGNT [8], is a Wizard-of-Oz enactment so the interaction reads clearly in three minutes: all robot behavior in it, including the material check by sight, is operated by a team member and labeled on screen. At the conference, visitors can wake Ari beside a mock laser bed, ask it for settings, say "I don't know" to see it change degree, ask a safety question, and close the visor on each other.

| Remaining | By |
|---|---|
| Listening limited to the person close by | camera-ready (Jan 2) |
| Text alternative; memory consent prompt | camera-ready |
| Scripted teaching-policy tests | camera-ready |
| IRB review and phone vs. robot study | after approval |

## 9 Outlook

The interaction patterns of today's AI were set quickly, mostly by a few companies, and they favor shipping answers over teaching. Embodied AI is the next step, and its interaction design is still open. We chose a place where people gain agency by making things with their own hands, and asked what a robot there should and should not do for them. We want robots designed, in hardware and software, to adapt to people rather than the other way around. *The measure of a teaching robot is what people can do when it's gone.*

## Ethics statement

The video is an enactment with actors who signed releases. A class playtest on November 17 was recorded; NYU's Human Research Protection Program determined that describing this single session does not require IRB review, and the student gave written permission. No other person present is quoted. The safety and timing tests involved only the authors. The planned study will run only after IRB approval.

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
[11] Papert, S., and Harel, I. 1991. Situating constructionism. In Constructionism, I. Harel and S. Papert (Eds.). Ablex.
[12] Shiwa, T., Kanda, T., Imai, M., Ishiguro, H., and Hagita, N. 2008. How quickly should communication robots respond? In Proceedings of HRI '08, 153–160.
[13] Stivers, T., Enfield, N. J., Brown, P., et al. 2009. Universals and cultural variation in turn-taking in conversation. PNAS 106(26), 10587–10592. https://doi.org/10.1073/pnas.0903616106
