# What If the Shop Could Talk Back? How a Robot Can Be a Good Teacher in a Shared Makerspace

*Degrees of Socratic teaching in human-robot interaction*

Aram Pundik [VERIFY spelling], Aditya De, New York University

> Draft 9 (Claude, Nov 19). Draft 8 updated after the IRB reply: the Nov 17 playtest is not reported until reviewed; failures come from the authors' own testing (reproduce today); video fully puppeted; no image recognition. About 2,500 words; target about 2,000 with figures. Markers: [TODO] missing, [VERIFY] check, [DECIDE] your call. References use Aditya's numbering; new ones are marked [ref].

## Abstract

When a university makerspace is busy, staff cannot reach every student, and newcomers wait, guess, or ask a phone that does the work for them. We present Ari, a tutor robot built on the open-source Reachy Mini for a shared makerspace at NYU. Staff point students to Ari for routine steps; Ari points them back to staff for approval and judgment. Ari varies how much it tells: it states safety rules directly, guides procedure step by step, asks about design decisions, and gives options only when a student is stuck. Because the room is shared, its camera sits behind a physical visor that anyone nearby can close. We describe the design, what our own testing in the makerspace revealed, and a planned comparison with a phone assistant.

## 1 Introduction

It is evening in a university makerspace. A student stands at the laser cutter with a file and a sheet of plywood. She was trained weeks ago and can't remember the next step. The staff member on shift is fixing a machine while three other students wait for help. He points across the room: "Talk to Ari."

Maintenance and operations are the staff's core job; helping students is a constant second one. When many students arrive at once, staff cannot help all of them, and the same basic questions come back all day. A phone assistant can answer them instantly, but finishing a task is not the same as learning it. In a field experiment with about 1,000 high school students, those using a ChatGPT-style assistant improved in practice but scored lower once it was taken away; a version designed to guide rather than answer largely avoided that loss [1].

A good teacher gives rods, not fish. Beginners need directions before they can reason about a task [5], support should shrink as they gain skill [4], and the strongest source of confidence is succeeding with your own hands [6]. A good teacher in a makerspace also sends students back to the people around them, rather than replacing them.

We ask: **how much should a robot tell a newcomer in a shared makerspace, so they finish the job themselves, bring staff fewer but better questions, and leave confident they can do it again?**

We call a robot designed this way an **Aristotle machine**: a tutor grounded in one community's own knowledge that adapts how much it tells to what each learner knows. The name follows the teaching lineage from Socrates to Plato, to Aristotle, and from Aristotle to Alexander the Great [3]. It is a design metaphor for attentive, individual guidance, not a claim to reproduce a historical method. Our contributions:

1. **Degrees of Socraticness**: a policy for how much a teaching robot tells, set by the consequence of the step and the experience of the person.
2. **Interaction design for a shared room**: guidance that leaves the work to the student, prepared handoffs to staff, and sensing that bystanders can see and limit.
3. **A working prototype** on a low-cost open platform: a fast voice model with background reasoning, a 65-case safety benchmark, and testing in the makerspace.

## 2 Setting and Stakeholders

**The makerspace.** The ITP/IMA makerspace is on the fourth floor of 370 Jay Street in Brooklyn, shared by a graduate program and an undergraduate program whose classes are open to non-majors. Its three laser cutters (two Epilog Helix Mini, one Epilog Fusion Pro) are among its most used and most consequential machines: staff approve every material and file, some plywood glues release toxic fumes, and double-layer cardboard can catch fire. The NYU Tandon Makerspace is a second context for testing whether the design transfers.

**Why it is a public-space problem.** Most first-time users meet the laser rarely, so training fades between visits. Near deadlines students queue for the machines and watch whoever is cutting. The space runs on a social contract (training, posted rules, staff on the floor), not on card readers that lock machines. A talking, seeing robot enters that room as a new party: it can be overheard, it can see people who never chose it, and it can either support or undercut staff.

**Our position.** Both authors teach making. The first author works in the ITP makerspace and has worked in university shops for [N] years [VERIFY]; the second author has worked at the Tandon Makerspace for a year and a half [VERIFY roles: Aditya's comment says "academic support and design faculty roles"]. These experiences shape the framing; they are not a collected dataset. [OPTIONAL, if done today: brief conversations with [N] staff about shop procedures and the most common newcomer mistakes; NYU's HRPP office advised that questions limited to procedures and mistakes do not constitute human-subjects research.]

| Party | Needs | Ari's response |
|---|---|---|
| Newcomer | Finish without embarrassment | Steps one at a time; questions on design; options when stuck |
| Returning user | One forgotten step, fast | Asks experience once; answers only what is asked |
| Person waiting or working nearby | Not to be recorded or pulled in | Never calls out; visor closed by default; anyone can close it |
| Staff | Time for maintenance and specialized help; authority over safety | Takes routine steps; never approves; prepared handoffs |
| Department | Data and knowledge it can stand behind | Local grounding documents; consent for any memory |

*Table 1. Stakeholders and design responses.*

## 3 The Interaction

**Degrees of Socraticness.** How much Ari tells depends on what is at stake and what the student already knows. One session moves between degrees as the problem changes.

| Degree | When | What Ari does |
|---|---|---|
| **Tell** | Safety, hard rules | States the rule. Never a question. "Stop. Get staff now." |
| **Guide** | Procedure: file setup, focus, starting the job | One step at a time from the shop's own guidance; the student's hands do every step |
| **Ask** | Design decisions: material, size, what to change after a test cut | One short open question. "What do you think caused it?" |
| **Offer** | "I don't know," or stuck after two questions | Two or three options, one trade-off each; the student picks. For settings, points to the staff-approved chart; never invents numbers |
| **Hand over** | Approval, final check, anything uncertain | Prepares the student to explain what they chose and why, then yields to staff |

*Table 2. Degrees of Socraticness.* [Fig. 2: the same five degrees drawn with Ari's head pose for each]

The degree depends on consequence as well as experience: experience never removes a required approval, and uncertainty about an aesthetic choice never justifies making it for the student. Fewer staff questions are only good if the necessary ones still reach staff, so a session that escalates correctly counts as a success. Ari's last line of its instructions states the goal: "You succeed when the next session needs you less."

**Sensing that the room can read.**

| State | What everyone sees | What Ari senses |
|---|---|---|
| Asleep | Head down, visor closed | Nothing (planned: listen only for its name) |
| Listening | Head up, visor closed | Microphone on; it also hears people nearby |
| Seeing | Visor open, head toward the task | Camera available for the task |

*Table 3. Sensing states.* The user opens the visor; anyone nearby can close it. The visor makes the camera's state visible to everyone, but it does not mute the microphone.

**A session** (mirrors the video, Fig. 3):
1. The shop is busy. Staff: "Talk to Ari."
2. The student wakes Ari: "What are we making?" It asks once whether she has used this laser.
3. *Guide*: file setup, material placement, focus. She does each step.
4. *Tell*: shown single- and double-layer cardboard, Ari says to use the single layer, because double-layer can catch fire. Before the job, the air compressor and fume filter must be on. (In the video this is acted: Ari has no image recognition yet.)
5. She asks for settings. *Ask*: "What material are you cutting?" *Offer*: Ari points to the chart and explains why to start there.
6. A friend walks over: "Is that thing filming me?" The student: "Not really, but you can close the visor if you want." The friend closes it. Ari: "Say my name if you need me," and goes to sleep.
7. The cut doesn't go through. *Ask*: "What do you think caused it?" *Offer*: a second pass or a lower speed, with one trade-off each. She chooses.
8. *Hand over*: before the final cut she explains to staff what she changed and why.

## 4 Design Process

**Enactment and character.** Two enactments in the makerspace (Oct 9 and 13) turned a monologue of instructions into a dialogue that starts from the student's uncertainty and the staff's competing demands. Early personas relied on identity labels to imply a teaching style; the synthetic voice could not carry an identity, so the label reached only word choice and produced clichés. We replaced labels with stated behavior: one step or question per turn, safety stated plainly, decisions handed back, admit mistakes. Ari refuses four things: approving material, inventing settings, making the student's design decisions, and repeating another person's conversation.

**Testing.** We tested Ari at the laser ourselves and in a class playtest (Nov 17). The playtest recordings are under IRB review as secondary data, so we do not report them here; if approved, their analysis will be added at camera-ready. Our own sessions exposed failures that shape the remaining work [TODO: reproduce each today with only the authors, then keep only what you saw]:
- Ari contradicted a user's correct observation about where the machine's origin is.
- It picked up speech from people nearby, including a name it was never told.
- It was too quiet at full volume over the shop's noise.
- It misheard fragments of crosstalk.

**Knowledge and safety.** Ari is not trained on the shop; it reads grounding documents written from the staff handbook. Early tests showed that rules kept only in the slower reasoning model arrived a turn late, so a hazard could be answered with a question. Hard safety rules now sit in the voice model's own instructions. A benchmark of 65 typed cases (hazards, materials, settings, vision claims, honesty), written from the shop handbooks rather than Ari's own documents, checks every change: [TODO: results, e.g. x/18 hazard cases passed before and after].

**Technical approach.** Ari runs on Pollen Robotics' Reachy Mini [2] through a Python client; a phone client shares the same backend for comparison. A fast voice model holds the conversation. When a question needs research, a background reasoning model works on it while the voice model keeps the dialogue useful: it acknowledges the question, asks for a missing constraint, or invites the student to explain what they tried [4, 9]. The result is delivered at a pause rather than interrupting. Until it arrives, Ari states no answer. This reduces disruptive waiting without eliminating inference delay. [Fig. 4 optional: architecture]

**Form and visor.** We rebuilt the robot in CAD from its URDF, made four shell mockups (faceted, rounded, a carry grip, and a veneer-over-print study), and built a new head with a physical visor; head motion was limited to stay safe with the new head. [DECIDE: one sentence on final form]

**Alternatives considered.** Always Socratic (fails beginners, annoys experts) vs. degrees. Refusing settings (the tutor who won't answer) vs. inventing them (unsafe) vs. the chart. "Go ask staff" (a sign on the wall) vs. a prepared handoff. An LED (a promise) vs. a visor anyone can close (a fact you can see) [ref: PrivacEye; Windl et al. 2024]. A wake word vs. lift to start.

## 5 Consent, Data, and Honest Sensing

Ari separates permission to sense, permission to keep research records, and permission to remember someone across visits. Opening the visor does not authorize memory. The prototype uses external services for voice and background reasoning and records transcripts for research; it saves no camera input. Before any deployment, provider retention, access, and deletion must be settled and disclosed; the target is models hosted by the institution. Reports to staff about recurring problems would need aggregation, because removing names alone does not anonymize a small community. Ari never repeats another student's questions.

Our testing confirmed what the visor cannot do: the microphone hears whoever is nearby. Holding or facing Ari does not isolate one speaker.

## 6 Expected Experience and Failure Modes

We expect newcomers to ask Ari what they would not ask staff, staff to hear fewer routine questions and better-prepared ones, and bystanders to read the visor at a glance. Failure modes:
- *Wrong degree*: a question a beginner cannot answer, or a lecture to an expert.
- *Confident errors*: a fluent voice and a body make mistakes sound authoritative [7]; the origin exchange in our testing is an example.
- *Microphone spill*: overhearing bystanders, as in our testing.
- *Replacing people after all*: students may use Ari to avoid staff; required handoffs are the guard.
- *Exclusion*: noise, accents, and deaf or hard-of-hearing users; a text alternative is required.
- *Late answers*: a research result that interrupts or no longer fits the conversation.

## 7 Planned Evaluation

The same conversational system will be compared on a phone and on Ari. Each participant completes matched laser-preparation tasks on both, with order and task counterbalanced; voice, grounding, research access, and time stay the same, and neither uses a camera. Measures: completion without staff help, number and kind of staff questions (routine vs. required), appropriate escalation, accuracy against a staff-reviewed reference, and short ratings of comfort admitting confusion and awareness of when staff are needed. About 16 participants, pending ethics approval. The comparison bundles form, movement, and audio hardware, so it describes differences rather than isolating embodiment. Claims about learning would need an unaided retention task on a later visit.

## 8 Demonstration and Remaining Work

**Video.** The submission video (under 3 minutes) follows one laser job in titled scenes, modeled on ELEGNT [8]. It is a Wizard-of-Oz enactment: all of Ari's behavior in the video, including recognizing the cardboard, was operated by a team member, and this is stated on screen. **At the conference**, visitors can wake Ari beside a mock laser bed, ask it for settings, open and close its visor, and try to get it to repeat someone else's question.

| Built | Puppeted in the video | Planned |
|---|---|---|
| Voice tutor with shop grounding; degrees policy; background research; 65-case safety benchmark; phone and robot clients; session recorder; new head with visor | All robot behavior in the video, including the material check by sight | Listening only to the student close by (directional or proximity-based audio); sleep that wakes only to its name; recognizing materials by camera; text alternative for accessibility; consent prompt for memory; aggregated staff reports; planned evaluation |

| Remaining | By |
|---|---|
| Safety benchmark results in paper | Nov 20 |
| IRB exempt review: playtest data and planned study | submit Nov 19; decision in 7-10 business days |
| Proximity listening prototype | camera-ready (Jan 2) |
| Text alternative and consent prompt | camera-ready |
| Playtest analysis; phone vs. robot study | after IRB approval |

*The measure of a teaching robot is what people can do when it's gone.*

## Ethics statement
The video is an enactment with actors who signed releases. Testing reported here involved only the authors. A class playtest on November 17 was recorded with participants' knowledge; its use as data has been submitted to NYU's Human Research Protection Program for exempt review, and no playtest data are reported in this paper. The planned study will be conducted only after IRB approval. [VERIFY: submission date; whether staff conversations were held]

## Figures [TODO]
1. Hero still from the video: student at the laser, Ari with visor open, someone waiting in frame.
2. Degrees of Socraticness with Ari's pose for each.
3. The friend closing the visor (still).
4. Optional: architecture.

## References
[1] Bastani et al. 2025, PNAS 122(26). [2] Pollen Robotics, Reachy Mini docs. [3] Shields 2020, SEP "Aristotle". [4] Wood, Bruner and Ross 1976. [5] Kirschner, Sweller and Clark 2006. [6] Bandura 1977. [7] Bainbridge et al. 2011. [8] Hu et al. 2025, ELEGNT. [9] Sacks, Schegloff and Jefferson 1974. (Full entries in Aditya's tab.) [ref] PrivacEye; Windl et al. 2024: add or cut.
