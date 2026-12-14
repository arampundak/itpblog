---
date: 2026-11-24
tags: []
draft: true
author:
url:
---
# Ari playtest 1 — analysis (PDev, Nov 17 2026)

Source: 16 session recordings in `aaram-v1/recordings/20261117-153752` to `20261117-173747` (transcripts only; audio not analyzed). Setup: Epilog Helix Mini at the red square, ITP floor, open walk-up format, Christmas-decoration templates, paper. New head with ROM limits; dance, emotion, head tracking and sweep turned off; camera off.

## Numbers
- 16 sessions, about 116 minutes, 487 user turns, 496 Ari turns.
- About 4 people reached an actual cut (sessions 15:39, 16:06, 16:20, 17:02). None did it with Ari alone: a human (Aram or a classmate) took over the Illustrator and Epilog software steps every time.
- 23 user turns over 60 words: overheard monologues, mostly Aram explaining the project to visitors.
- 22 user turns in other languages (Japanese, Russian, Hebrew, Arabic, Vietnamese, German, French, Spanish): bystanders; 16 Ari replies of "I only speak English".
- 6 volume requests; Ari was still too quiet at 100%.
- Safety: Ari asked the experience question 15 times and asked about the air compressor and BOFA before every job.

## Answer to the main question
"Can someone get from a file to a finished cut with only Ari's help?" No. Ari handled rules and safety well. It did not know how to get the job from Illustrator into the laser, and humans filled that gap every time.

## Findings, most important first

### 1. Ari has rules but not the procedure, and it invents the missing steps
The grounding doc lists rules (file format, approval, hazards) but not the operating sequence (Illustrator print dialog, Epilog driver settings, sending the job, pressing Go on the machine, focus, origin). Every participant got stuck there, and Ari made up answers that contradicted each other:
- Printing: at 15:39 Ari said the Illustrator print dialog works (and that is how the job actually cut). At 16:06 and 16:20 it said "You don't print from Illustrator", five times in total, and invented "move the file by USB or the shop's shared folder".
- Origin: at 15:39 it said the origin is the front-left corner and argued with a participant who said upper-left. At 15:58 it said to place material in the top-left corner.
- "Epilog Dashboard" and "Start/Go button depending on model": guesses.
Fix: add a short, verified step-by-step operating section to the shop grounding doc (checked with Phil or Ian), and tell Ari to say "I don't know, ask staff" for anything outside it.

### 2. Ari listens to everyone in the room, and remembers names
In a crowd, Ari answered side conversations, bystanders in other languages and Aram's own pitch. It picked up names it overheard (Jacob, Karam, Stephanie) and used them. One participant asked: "When did you learn my name?" This contradicts the design principle that Ari only perceives with consent: the camera has a visor, the microphone does not. Ari also overclaimed: "I can tell there are two of you", "I can use my camera" (camera disabled), "I'm running a specialized model designed for this shop".
The English-only transcription setting did not stop non-English transcripts; check whether it is being applied.
Fix direction: near-field or direction-based listening, a wake word or push-to-talk, and a rule not to use names it was not told.

### 3. The speaker is too quiet, and that broke other parts
Six volume requests, "What? I didn't hear you", "You're speaking really quietly", Ari repeating "zero point zero zero one" six times in one session. A participant's own feedback: "there's too many people here, so I can't really hear really clearly." Hardware fix needed (louder speaker in the new head, or an external speaker with echo cancellation).

### 4. Some rules were too rigid at the machine
- Never say numbers: a participant read the wrong row (10% speed, 100% power) and Ari said "I can't confirm those numbers". She corrected herself. Ari could check numbers the user reads out against the chart without volunteering them.
- Fire: "Stop. Get staff now" was right, but when asked "open the lid and use the blanket, or keep it closed while I call staff?" (twice), Ari repeated the line. "Not a direct response."
- Illustrator goes to the Design Lab: "I want to do it now. I don't want to go to a designer." Ari then taught it anyway.
- Edit on your own laptop: a beginner without a laptop was stuck, as predicted.

### 5. File checks are self-report, and one real error passed
A participant said his stroke was "point zero zero zero one" (0.0001, not 0.001) and Ari answered "Sounds like you're all set on the file." Every claim of staff approval was accepted, including "I'm the staff member. It's approved."

### 6. Socratic balance
Worked with experienced users (skipped basics, asked what they were unsure of). With a novice after a failed cut, "second pass, lower speed or check focus, which sounds best?" got "How should I know?". Ari recovered by explaining the trade-off, and the user chose. Repetition loops were common (separate layers asked five times; file checklist restarted after the user said they were ready).

### 7. Character slips
- "Compact. Plenty of room for questions, though." said five times: it is a few-shot example in profile.md, parroted.
- Invited touching ("Go ahead. I'm pretty sturdy") although the plan was no touching.
- Answered off-topic requests fully (pizza recipe, 3D-print orientation for a bowl). 3D printing is outside "laser only".

### 8. What worked
- Caught a real safety gap: at 15:39 the air compressor and BOFA were off ("No, we didn't") and Ari made them turn them on.
- Corrected a helper who said the BOFA button does not need to be turned on.
- Stopped "start to print" with the unattended-laser rule; refused food in the laser; asked about Canal Plastics acrylic, glue lines in wood, paper thicker than the chart.
- Adapted levels ("Since it's been a year, let's treat this as a first-time cut").
- Research worked (Yom Kippur War in about 10 s, servo count in about 13 s).
- New participant button: 16 separate sessions.
- Participant (first or second time on a laser): "they did a really good job", wanted more detail on every step, liked the animation.

### 9. Observers noticed the head shaking
"The head movements are consistent with the tremor... not regulated enough" (16:02) and "Why is it shaky?" (17:02). Worth checking the new head's motion (speech sway on the heavier head, or the motor gains).

### 10. Correction for the pitch
Aram told several visitors Ari runs "a small Qwen model locally". The app log says "Hugging Face realtime backend, connection mode: deployed", a hosted session at pollen-robotics-reachy-mini-realtime-url.hf.space, not a local model. An earlier research note put the hosted LLM as Gemma 4 31B. Verify before describing it in the paper or blog.

## Next steps
1. Write and verify the operating procedure (Illustrator to cut) with shop staff; add it to the grounding doc.
2. Fix the speaker before anything else that depends on speech.
3. Decide the listening model: who Ari responds to in a group, and whether it may use overheard names.
4. Loosen two rules: confirm numbers read from the chart; give the actual fire procedure.
5. Remove or vary the "Compact" example; add "don't invite touching".
6. Rerun with one-on-one sessions in a quieter spot, so the test measures Ari, not the crowd.
