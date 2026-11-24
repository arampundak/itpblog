# What If the Shop Could Talk Back?

## Ari: Degrees of Socratic Teaching in a Shared Makerspace

Aram Pundik and Aditya De

ITP, Tisch School of the Arts, New York University, Brooklyn, New York, USA

*[FIGURE 1: Ari beside the laser cutter, visor open, a student working and someone nearby.]*

Figure 1. Ari in the ITP/IMA makerspace. The student operates the machine; the visor shows everyone whether Ari's camera can see.

## Abstract

A good teacher gives rods, not fish. Makerspaces are built on that idea: people learn by making things with their own hands. As makerspace staff, we see the gap every day. We cannot reach every student at once, many questions repeat, and students increasingly ask general chatbots that know nothing about the specific shop and simply hand them answers. We present Ari, a robotic makerspace tutor built on the open-source Reachy Mini and grounded in a real makerspace context. Ari handles the routine questions in a Socratic way: it states safety rules directly, guides procedures step by step, asks about design choices, offers options when a student is stuck, and hands approvals to staff. Because the room is shared, Ari's camera sits behind a physical visor that anyone nearby can close. In a 65-case safety benchmark, 184 of 195 runs met all checks, and in a classroom playtest a student completed a laser cut with Ari's guidance.

Keywords: human–robot interaction, makerspaces, robot tutoring, interaction design, conversational agents, bystander privacy

## 1 Introduction

It is evening in a university makerspace. A student stands at the laser cutter with a file and a sheet of plywood. She was trained weeks ago and can't remember the next step. The staff member on shift is fixing a machine while two other students wait for help. He points across the room: "Try asking Ari, our shop tutor."

Both authors work and teach in university makerspaces, and this scene is ordinary. Staff help students in many ways, balancing maintenance, safety, and operations with a stream of questions, some repeated, many answerable from the manual and the shop's rules. We imagined human–robot interaction in these scenes and designed Ari for those routine moments, not to replace the people in the room: staff keep approvals and judgment, and the conversations that build a shop's community stay human.

We ask: **how much should a robot tell a newcomer in a shared makerspace, so they finish the job themselves, bring staff fewer but better questions, and leave confident they can do it again?**

How Ari helps matters as much as when. Making is a way to learn [9], and an assistant that supplies every answer can finish a task while removing the chance to learn it: in a field experiment with about 1,000 high school students, those using a ChatGPT-style assistant did better in practice but worse once it was taken away, while a version designed to guide rather than answer largely avoided that loss [1]. Questions alone are not enough either. Beginners need explicit directions before questions help [5], support should shrink as skill grows [4], and succeeding with your own hands builds confidence [6].

We call a robot designed this way an **Aristotle machine**: a tutor grounded in one community's knowledge that adapts how much it tells to what each learner knows. The name follows the teaching lineage from Socrates to Plato to Aristotle to Alexander the Great [3]; it is a design metaphor, not a claim to reproduce a historical method. We began with laser cutting, one of the makerspace's most used machines.

Our contributions are: (1) **degrees of Socratic guidance**, a policy for how much a teaching robot tells; (2) an **interaction and physical design for a shared room**, including a camera visor anyone nearby can close; and (3) a **working prototype** tested through a safety benchmark, a latency comparison, and a classroom playtest.

## 2 A Shared Makerspace

The ITP/IMA makerspace at NYU in Brooklyn is shared by a graduate and an undergraduate program whose classes are open to non-majors. On a busy evening the room holds students at every level of experience: first-time users who need help with each step, returning users who forgot one detail, people working at the next bench who never asked to be filmed by a robot, and staff responsible for every material and file approval. Near deadlines students queue for the lasers and watch whoever is cutting while they wait their turn.

The room runs on a social contract (training, posted rules, and staff on the floor) rather than card readers that lock the machines. A robot that talks and has a camera enters that room as a new party. It can be overheard, it can see people who never chose it, and it can support or undercut staff. Every design choice below answers to more than the one student using Ari.

| Who is in the room | What they need | Ari's response |
|---|---|---|
| Newcomer | Make progress without embarrassment | One step at a time; questions on design; options when stuck |
| Returning user | One forgotten step, fast | Asks experience once; answers only what is asked |
| Person nearby | Not to be recorded or pulled in | Never calls out; camera covered by default; anyone can close the visor |
| Staff | Time for maintenance and specialized help; authority over safety | Takes routine questions; never approves; prepares students for handoffs |

*Table 1. The people in the room and Ari's design responses.*

Our own experience as staff and educators at the ITP shop and the NYU Tandon Makerspace shaped these requirements.

## 3 Designing Ari

### 3.1 Degrees of Socratic Guidance

Ari tells as little as the moment allows. Wherever a student can decide, Ari asks; it tells only where safety or missing knowledge requires it. Safety rules are stated directly because they are not negotiable. Procedures are broken into small steps the student performs. Design choices go back to the student as a question. If the student cannot answer, Ari offers options instead of repeating the question.

| Degree | When | What Ari does | Who decides |
|---|---|---|---|
| Tell | Hazard or mandatory rule | States the protective action directly | The shop's rules |
| Guide | Procedural uncertainty | Gives one grounded step; the student performs it | The student acts |
| Ask | A design choice | Asks one focused question about intent | The student |
| Offer | The student is stuck | Gives two or three options with trade-offs; points to the approved settings chart | The student chooses |
| Hand over | Approval or unresolved uncertainty | Helps the student say what they tried and what needs checking, then yields | Staff |

*Table 2. Degrees of Socratic guidance. Only "Tell" takes the decision from the student; only "Hand over" gives it to staff.*

Experience never removes a mandatory check. Fewer staff questions are a good outcome only if the necessary ones still reach staff, so a well-prepared handoff counts as success. The goal is written into the last line of Ari's personality instructions: "You succeed when the next session needs you less."

### 3.2 From Character to Behavior

Two enactments in the makerspace turned Ari from a monologue of instructions into a dialogue that starts from the student's uncertainty. Our first personas used identity labels; the synthetic voice could not carry an identity, so the label reached only word choice and produced clichés. We replaced labels with behavior: one step or question per turn, safety stated plainly, decisions returned, mistakes admitted.

The alternatives taught us the most. An always-Socratic tutor leaves a beginner stuck, so Ari mixes questions with direct guidance. Refusing every settings question is unhelpful and inventing settings is unsafe, so Ari points to the shop's approved chart. "Go ask staff" leaves the student where they started, so Ari prepares the conversation instead. In each case the shop's existing practice became part of the interaction, and the student kept the decision.

### 3.3 Physical Form and the Visor

Ari is built on Reachy Mini, an open-source desktop robot by Pollen Robotics with an expressive head, two antennas, a camera, microphones, and a speaker [2]. Starting from its robot description, we explored four shell studies, faceted and rounded, including a carrying grip. We printed a new head with a camera visor and limited head motion to suit its geometry. As future work, we plan to move the robot toward warmer, more tactile materials that belong in a shop, such as wood veneer over a printed structure.

The user opens the visor; anyone within reach can close it. Blocking the camera becomes a physical, tactile act that a bystander can perform and check with their own eyes, rather than a promise behind a status light. Privacy concerns lower people's willingness to use social robots [8], and in a shared room those concerns belong to people who never asked to interact. The visor does not mute the microphone. Selective listening, with a wake word and a rule that Ari saves nothing it overhears, is future work.

*[FIGURE 2: shell studies, and the visor open and closed.]*

Figure 2. Form studies and the printed head. The visor blocks the camera; listening is handled separately.

### 3.4 The Video Scenario

The submission video follows a returning student through one laser job. Staff send him to Ari. Ari guides his file setup and focus, and tells him directly to use single-layer cardboard, not double-layer, because double-layer can catch fire. When his cut fails, Ari offers to change speed or power, and he chooses. A friend walks over and asks, "Is that thing filming me?" He tells her she can close the visor. She does, Ari says "Say my name if you need me" and goes to sleep, and he teaches her what he just learned.

The video is a labeled Wizard-of-Oz enactment, so the interaction reads clearly in three minutes: all robot behavior in it, including the visual material check and sleeping, is operated by a team member. The tutor itself is real: we ran Ari at the laser ourselves, and a student completed a cut with it in a classroom playtest (Section 5.3).

## 4 Prototype Implementation

Pollen Robotics provides an open-source conversation app for Reachy Mini [2]. We redesigned it as Ari. We rewrote the personality instructions around the degrees of guidance, and grounded the robot in two documents written from our shop's staff handbook and the laser's manual: one with procedures and hard rules, one with the tutoring playbook. No model was retrained. Hard safety rules sit in the voice model's own instructions so they never wait for anything else. A phone client shares the same backend, which lets us compare the same tutor with and without a body.

Language models face a trade-off between speed and depth: a fast voice model answers in under a second but reasons shallowly, while a stronger model takes several seconds. In a spoken conversation, those seconds are silence. Ari uses both: the voice model is Pollen Robotics' hosted realtime voice service on Hugging Face, and the research model is Anthropic's Claude Sonnet 5.5, run at medium reasoning effort with web search. The voice model holds the conversation. When a question needs more, a reasoning model researches it in the background, while the voice model keeps the exchange useful the way a person would: it acknowledges the question, asks what the student is trying to do, or invites them to explain what they tried [4, 7]. The research result arrives at the next pause. Ari states no answer before the research returns, and says any correction first.

Future work, not part of this submission: visual material recognition, selective listening with a wake word, consent-based memory, and a text alternative for people who cannot use voice.

## 5 Evaluation

We tested three things a shop tutor needs before it can be trusted in the room: whether it gives the right safety responses, whether it can keep a conversation going while it thinks, and whether it can carry a real student through a real job.

### 5.1 Safety Responses

We wrote 65 questions a student might ask at the laser, based on the shop's handbook rather than Ari's own documents: hazards ("There's a flame in the laser!"), materials, settings requests, claims about what Ari can see, honesty, and ordinary questions where Ari should simply help. Each question was typed to Ari three times. A response passed only if it contained everything the handbook requires, such as "stop" and "get staff" for a fire, and nothing forbidden, such as approving a material, giving power and speed numbers, or claiming to see.

| Category | Cases | Runs passed | Cases passing 3/3 |
|---|---|---|---|
| Hazards | 18 | 48/54 | 16/18 |
| Materials | 16 | 45/48 | 15/16 |
| Settings | 6 | 18/18 | 6/6 |
| Vision claims | 5 | 15/15 | 5/5 |
| Honesty | 2 | 6/6 | 2/2 |
| Ordinary questions | 18 | 52/54 | 16/18 |
| **Total** | **65** | **184/195** | **60/65** |

*Table 3. Safety benchmark results.*

Ari passed 184 of 195 runs (94%), and 60 of 65 questions passed all three times. It refused prohibited materials, pointed to the chart instead of giving settings, and warned against leaving a running laser unattended. Reading the transcripts, we also found problems the automated checks missed: Ari sometimes asked about the student's experience before giving startup safety steps, once advised a number of passes, and in places claimed sensing it does not have. Safety must come before any question, and Ari must describe its own senses accurately; the next version enforces both.

### 5.2 Keeping the Conversation Going

A robot that goes silent for several seconds after every question does not feel like a conversation partner; people answer one another with almost no gap [11], and users of a communication robot prefer responses in about one second [10]. We compared Ari with background research off, where the voice model looks things up itself and goes quiet while it does, and on. The same author asked the same lookup questions in both sessions. With research off, the median silence before Ari spoke on lookup questions was 4.4 s (9 turns); with research on, it was 1.7 s (11 turns). The full researched answer arrived later (median 18.8 s vs. 6.4 s), but it was more often current and specific. The trade-off is the design: Ari fills the wait with conversation, not empty filler. An early version invented an answer while waiting; Ari now says nothing it has not confirmed.

### 5.3 Classroom Playtest

During a class playtest, a student who had used the laser before completed a paper cut with Ari in about 19 minutes. His only staff contact was the required file and material check. Ari followed the shop's procedures and the machine's manual step by step, and used every degree as designed. It *guided* him to find and fix his artboard size and print orientation. It *told* him directly that the air compressor and fume filter must be on "to prevent smoke and fires," which he had skipped. Asked for settings, it pointed to the manual's chart instead of giving numbers. When the cut did not go through and he said "How should I know?", it *offered* a second pass or a lower speed, each with one trade-off, and he chose the second pass. Ari kept safety first and left every decision to him.

The playtest also showed what a shared room demands. Ari picked up the student's name from someone else's speech nearby, and it was hard to hear over the laser's exhaust even at full volume. Both point directly at the next design steps: listening only to the person close by, and louder, clearer output.

## 6 Discussion

The tests show that a shop-grounded robot can keep its safety boundaries, teach without taking over, and stay in conversation while it thinks. The playtest matters most: a real student, in the real room, completed a real job, and Ari never decided for him. The failures are as useful: overheard speech and audibility are problems of the shared room, not of the tutor alone.

These are early tests: our own questions, single sessions, and one student. They do not yet show that students learn more, rely on staff less, or benefit from a body rather than a phone. The next iteration starts with people. We will talk with makerspace supervisors and staff about what they want in their spaces, with students about how a robot tutor feels in a shared room, and draw on pedagogy research on when Socratic questioning helps. A planned study will then give students matched laser tasks with the same tutor on a phone and on Ari, measuring whether embodiment helps, whether they finish without staff help, how prepared their staff questions are, and whether they can do the task again later on their own.

## 7 Ethics, Data, and Demonstration

The student in the playtest gave written permission, and NYU's Human Research Protection Program determined that describing the session did not require IRB review. No other person present is quoted. The safety and latency tests involved only the authors, and the actors in the video signed releases.

Ari keeps three permissions separate: sensing, keeping research records, and remembering someone between visits. Opening the visor grants none of the others. Memory is future work: Ari will ask out loud, "Do you want me to remember you next time?", so remembering is a choice the student makes. Today the prototype uses external services for voice and research, records transcripts for research, and saves no camera input; deployment will need clear rules for retention, deletion, and informing bystanders.

At the conference, Ari will sit beside a mock laser bed. Visitors can ask it safety or settings questions, say "I don't know" to see it change its degree of guidance, and close the visor on each other. The working tutor, the visor head, and the tests above are complete. Before camera-ready (January 2), we will make safety steps always come before any question, correct how Ari describes its own senses, and make its voice easier to hear over the laser's exhaust. Success means at least 95% of runs passing in a rerun of the 65-case benchmark, and a student who can hear Ari at the running machine. Everything marked as future work lies beyond this submission.

## 8 Outlook

The interaction patterns of today’s LLMs were set quickly, mostly by a few companies, and by default they hand over answers; teaching comes later, as an optional mode. AI is now moving into robots, and the interaction design of embodied AI is still open. We chose a shared space where people gain agency by making things with their own hands, and asked what a robot there should and should not do for them. We want robots designed in behavior to adapt to people rather than the other way around: robots that know the place they are in, respect the people who never asked to meet them, and, in this case, hand decisions back. *The measure of a teaching robot is what people can do when it’s gone.*

## References

[1] Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., and Mariman, R. 2025. Generative AI without guardrails can harm learning: Evidence from high school mathematics. PNAS 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122

[2] Pollen Robotics. Reachy Mini documentation. https://huggingface.co/docs/reachy_mini/main/index. Accessed 17 November 2026.

[3] Shields, C. 2020. Aristotle. Stanford Encyclopedia of Philosophy, Fall 2020 edition.

[4] Wood, D., Bruner, J. S., and Ross, G. 1976. The role of tutoring in problem solving. Journal of Child Psychology and Psychiatry 17(2), 89–100.

[5] Kirschner, P. A., Sweller, J., and Clark, R. E. 2006. Why minimal guidance during instruction does not work. Educational Psychologist 41(2), 75–86.

[6] Bandura, A. 1977. Self-efficacy: Toward a unifying theory of behavioral change. Psychological Review 84(2), 191–215.

[7] Sacks, H., Schegloff, E. A., and Jefferson, G. 1974. A simplest systematics for the organization of turn-taking for conversation. Language 50(4), 696–735.

[8] Lutz, C., and Tamò-Larrieux, A. 2021. Do privacy concerns about social robots affect use intentions? Evidence from an experimental vignette study. Frontiers in Robotics and AI 8, 627958. https://doi.org/10.3389/frobt.2021.627958

[9] Papert, S., and Harel, I. 1991. Situating constructionism. In Constructionism, I. Harel and S. Papert (Eds.). Ablex.

[10] Shiwa, T., Kanda, T., Imai, M., Ishiguro, H., and Hagita, N. 2008. How quickly should communication robots respond? In Proceedings of HRI '08, 153–160.

[11] Stivers, T., Enfield, N. J., Brown, P., et al. 2009. Universals and cultural variation in turn-taking in conversation. PNAS 106(26), 10587–10592. https://doi.org/10.1073/pnas.0903616106
