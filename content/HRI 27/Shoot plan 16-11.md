---
date: 2026-11-15
tags: [hri27, sdc, video, shoot]
---
# Shoot plan, 16/11: script, shot list, cue sheet, checklist

Built from Aram's notes in [[Video brief 8]]. Print this or keep it on a phone at the shoot. Script changes from Brief 8 are marked **[changed]** with the reason.

## 0. Three decisions the hardware forces
The robot is a Reachy Mini **Lite**: USB to the laptop, wall power, no battery, no accelerometer. So:
1. **Ari lives at the laser.** It never moves. Nobody lifts or carries it on camera (the cable pulls, USB drops, and there's no lift sensor anyway).
2. **The visor is the on/off switch.** Closed = asleep (head down, antennas down). The student opens it = Ari wakes and can see. The student closes it = Ari sleeps. This replaces the dock. One physical control, very easy to read on camera.
3. **Every motion and line is cued from the laptop** (Wizard of Oz), not live AI. Disclosed at the end. One extra live take is optional (section 6).

Update the paper to match: "only the student opens the visor; anyone can close it, and closing it turns Ari off." Keep "anyone can close" (it is physically true and it is the bystander feature the call asks for). Drop the dock and lifting.

## 1. Script (target ~2:45)

| #   | Scene                                                                                                                | Lines                                                                                                                                                                                                                                                                                                                                                            | Ari does                                                      |
| --- | -------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| 1   | **Title** (white sheet on a table)                                                                                   | Hand enters, opens the visor. D (off camera): "Hi... who are you?" Ari: "I'm Ari, the shop's helping hand."                                                                                                                                                                                                                                                      | Wakes: head up, antennas up, small tilt                       |
| 2   | **Busy shop** + lower third "ITP/IMA Shop · NYU · Brooklyn"                                                          | No dialogue                                                                                                                                                                                                                                                                                                                                                      | Asleep at the laser, background                               |
| 2b  | **Staff beat** [changed: added]                                                                                      | D: "Hi, could you help me with the laser?" Staff (busy, warm): "Start with Ari at the laser. I'll check your material."                                                                                                                                                                                                                                          | —                                                             |
| 3   | **Slides**                                                                                                           | S1: "In a busy shop, not everyone gets help when they need it." S2: "Ari guides newcomers through the machines, and builds their confidence to do it alone." Then three columns with real lines from the film: **Tells** "You can't cut this material." · **Asks** "What do you think would help?" · **Offers** "Slower, or stronger?"                           | —                                                             |
| 4   | **Consent** [changed: no recording]                                                                                  | D opens the visor. Ari: "Hi. I only see the laser bed, and I don't keep any images. Close my eye whenever you want." D: "I'm new. I used the laser once, but I don't remember the steps." Ari: "Let's do it together, so next time you won't need me." **Insert:** Ari's view, bed only. **Slide:** "The camera sits behind a visor. Only the student opens it." | Wakes, looks at D, then at the bed                            |
| 5   | **Tells: material** [changed: cardboard]                                                                             | D puts a sheet of double-wall cardboard down. Ari: "That's double-layer cardboard. It can catch fire in our lasers. Single layer only." D swaps it. Ari: "And fume extraction on, before every cut."                                                                                                                                                             | Looks at the sheet, then at D                                 |
| 5b  | **Staff check**                                                                                                      | D (to staff): "Single layer, is this okay?" Staff: "Good to go." **Slide:** "Ari knows the shop's rules. Staff still approve every material."                                                                                                                                                                                                                    | Background                                                    |
| 6   | **Asks: file** [changed: nesting, not fill]                                                                          | Ari: "Cut lines in red, hairline." Then: "Your pieces are spread across the sheet. How could you fit them to use less cardboard?" D (pause): "...Closer together?" Drags them in. Ari: "Exactly."                                                                                                                                                                | Head turned to the laptop                                     |
| 7   | **Asks → Offers: the wow** [changed: Ari never gives the number]                                                     | D: "It didn't cut all the way." Ari: "Show me." (D puts the test piece under Ari's view.) Ari: "What do you think would help?" D: "...I'm not sure." Ari: "Two things change a cut: speed and power. Slower, or stronger?" D: "Slower." Ari: "Try it on a corner first." Clean test cut.                                                                         | Looks down at the piece, tilt on the question, nod at the end |
| 8   | **Alone** [changed: shorter]                                                                                         | D: "I've got this one." Laser runs, no dialogue.                                                                                                                                                                                                                                                                                                                 | One small nod, then still                                     |
| 9   | **Teaching a friend** (Aram's version)                                                                               | D lifts out the finished piece. Friend: "Hey, can you show me how to use this?" D glances at Ari; Ari nods. D, proud: "Sure. First, single-layer only..." (fade under)                                                                                                                                                                                           | Looks at D, nods                                              |
| 10  | **Off**                                                                                                              | D closes the visor. Ari: "I'm off."                                                                                                                                                                                                                                                                                                                              | Head down, antennas down                                      |
| 11  | **How it works** (cut by default; the call says technical detail should be concise and judges score the interaction) | Static slide of the paper's architecture figure. "A fast voice model talks. A slower model reads the shop's handbook and guides the next reply."                                                                                                                                                                                                                 | —                                                             |
| 12  | **Close**                                                                                                            | "The measure of a teaching robot is what people can do when it's gone." Small text: "Work in progress. Robot behaviors and voice cued by the authors (Wizard of Oz). Failed cut staged."                                                                                                                                                                         | —                                                             |

### Why these changes
- **No "video is saved on the shop computer."** It contradicts the paper's locked position (Ari keeps no images or names) and invites the ethics question the judges score. Ari says the opposite, and the slide makes it a design choice.
- **Ari never says a setting.** "Set the speed to..." breaks the character rule in the Paper brief (it refuses to give settings). In scene 7 Ari asks first, then narrows the choice when D is stuck. That's the paper's whole idea in 20 seconds: asking first, more help only when needed. It's the right wow moment, and the file scene stays smaller.
- **Cardboard, not plywood.** The handbook says double-layer cardboard can catch fire in these lasers. That gives you the explicit "you can't use this material" safety line you wanted, a one-glance success object, and a cheap material to fail on. Cut a recognizable shape: an animal silhouette or an ornament.
- **Nesting instead of fill/engrave.** You were right, fill vs. engrave is too technical. Nesting is visible on screen, it's genuinely the student's decision, and anyone gets it.
- **The staff beat stays (2b).** It tells a first-time viewer why a student talks to a robot, shows staff endorse it, and sets up 5b. It doesn't hurt the idea as long as the staff member is warm, not dismissive.
- **"Tell me when you're done and we'll take a look" is cut.** It makes Ari the approver. Staff approve; Ari steps back.
- **The friend scene keeps Ari awake and nodding** (your version). It's warmer than Ari being off, and the visor closing right after gives the "off" bookend to the title.
- **3D printing / montage is cut.** No help on set, and it can't move. If there's spare time at the end, shoot one 3D-printer question at a second table as a bonus.

## 2. Shot list, ordered by setup (not by story)
Shoot all the shots from one camera position before moving. Roll camera A (tripod, wide) for every take, even when you only need the close-up.

| Setup | Camera position | Scenes | Shots |
|---|---|---|---|
| A | **Wide at the laser**: laser, Ari, laptop table and D all in frame, staff visible far back if possible. **Someone working or waiting in the background in scene 4**, so the POV insert (bed only) visibly leaves them out | 4, 5, 6, 7, 8, 9, 10 | Every scene once, start to finish, as a master |
| B | **Two-shot**, D and Ari, from Ari's side | 4, 7, 9 | Dialogue, D's reactions, the pause in 6 and 7 |
| C | **Close on Ari's head** (phone on a mini tripod, locked) | 4, 7, 8, 9, 10 | Wake, tilt, nod, sleep. Lots of takes; these are the shots the film lives on |
| D | **Macro on the visor** | 1, 4, 10 | Finger opening it; closing it. Also the Fig. 1 still |
| E | **Over the shoulder on the laptop** | 6 | D's face + screen + edge of Ari |
| F | **Inserts** | 5, 7, 8 | Hands on the sheets, double-wall edge, half-cut and clean test pieces, laser running through the lid, finished piece |
| G | **Ari's view** | 4, 7 | Camera at Ari's head height, pointing at the bed, tight crop. No faces in frame, ever |
| H | **Staff** (wherever they are) | 2b, 5b | 2 short exchanges, a wide and a close |
| I | **Shop B-roll** | 2 | 4–5 shots, people from behind or out of focus unless they signed |
| J | **White sheet** (table, white paper or foam board, side window or one lamp) | 1 | Title wake, 10 takes |
| K | **Screen recording** (no camera) | 6 | Record the file being nested, for a clean insert |

## 3. Three-hour schedule
| Time | What |
|---|---|
| 0:00–0:25 | Set up: tape marks for Ari, laptop, D's spot. Hide the cable. Robot cue test. Lock camera settings. 30 s of room tone |
| 0:25–1:15 | Setup A, the full master of scenes 4–10, two or three times. **If everything else fails, this alone is a film** |
| 1:15–1:50 | Setups B, C and E (dialogue + Ari's head + laptop) |
| 1:50–2:10 | Setups D, F, G (macro, inserts, POV): no actors needed for most, so the actor can do the staff scenes meanwhile |
| 2:10–2:30 | H + I: staff and the shop |
| 2:30–2:50 | J: title on white |
| 2:50–3:00 | Stills for the paper, backup check (copy the cards before leaving) |

## 4. Robot cue sheet (build and test before the shoot)
One person runs the laptop. Each key = one motion, and optionally one prerecorded line played **through Ari's own speaker** (check today that you can route audio to it; if not, a small Bluetooth speaker hidden behind Ari), so D reacts to the robot and the sound comes from the right place.

| Key | Motion | Used in |
|---|---|---|
| 1 | Wake: head up, antennas up, small tilt | 1, 4 |
| 2 | Look at D | 4, 7, 9 |
| 3 | Look at the bed / material | 4, 5, 7 |
| 4 | Look at the laptop | 6 |
| 5 | Tilt (question) | 6, 7 |
| 6 | Nod | 7, 8, 9 |
| 0 | Sleep: head down, antennas down | 10, resets between takes |
| F1–F12 | Ari's lines, numbered in script order | all |

- **Pre-generate every Ari line now**, in the same voice the real system uses. Keep the clean files for the edit. On-set playback is for timing and reactions; the edit uses the clean file.
- Mark on the cue sheet which side D stands on, so "look at D" points the right way. Tape D's mark.
- Test the full cue run once before anyone else arrives.

## 5. Things that go wrong, and the fix
| Risk | Fix |
|---|---|
| Laser and extraction noise drowns dialogue | **No dialogue while the laser or extraction runs.** Dialogue happens before and after the cut. Laser shots have no lines. |
| The real cut fails, or takes 10 minutes | **Cut the finished piece, a failed test (too fast) and a clean test before the shoot.** On camera, just run the laser for a few seconds of B-roll. |
| Robot freezes, USB drops | Spare USB cable, power strip, laptop on power, cable taped down. If it dies: keep shooting the humans and use the close-ups of Ari from setup C. |
| Visor breaks or falls off | Tape, glue, a second visor. Open and close it gently. |
| Fluorescent flicker | Shutter 1/60 (US mains is 60 Hz). Shoot 24 or 30 fps, the same all day. Lock white balance and exposure. |
| Eyelines don't match | Tape marks; same mark every take. |
| Continuity | Same clothes, same sheets in the same state, laptop file reset between takes. Photograph the set before each move. |
| Laptop notifications on screen | Do Not Disturb, full brightness, close other apps. |
| People in the background who didn't sign | Shoot when the shop is closed or quiet, film from behind, or keep them out of focus. Ask staff first. |
| Laser safety | The laser never runs without a staff member present and extraction on. Never stage "running without fumes." |
| Running out of time | Setup A first. Everything after it is improvement, not rescue. |

## 6. Optional: one live take
If there's time after setup C, run the real system (live voice) for one unscripted interaction at the laser, wide. It might give you an authentic moment, the latency for the paper ([EXP 0]), and footage for "How it works." Don't depend on it.

## 7. Does the film cover the SDC rubric?
From the call (Aram's notes, Oct 11): scenario clarity, multiple parties and bystanders, depth of rationale, ethics and accessibility, how well the demo communicates, feasibility of remaining work. Theme: a named place, more than one party, design choices because the place is public, at least one real complication.

| Criterion | Where | Status |
|---|---|---|
| Specific, named place | Lower third in scene 2 | OK once the lower third is added |
| More than one party | D, staff (2b, 5b), friend (9), people in the shop (2) | OK |
| Bystanders | Ari's view shows only the bed (4); people in the background | Thin. The paper has to carry it |
| Design choices because it's public | Visor/consent, staff approval, friend | OK |
| Real complication | Consent (4), queue/busy shop (2), noise (Ari talks only between cuts) | OK. Noise can be one sentence in the paper |
| Depth of rationale | Slides 3, 4, 5b | Light in the film. That's fine, it's the paper's job |
| Ethics | Consent + "I don't keep images" | Good |
| Accessibility | Subtitles always on | Mention it in the paper as a limitation (voice-only robot, deaf users) |
| Demo communicates | One task, Tells/Asks/Offers cards, before and after | Good |
| Feasibility, disclosure | Closing text: Wizard of Oz, staged cut | Required. Keep it |

Remember: the Nov 20 video can be rough. The final one is due at camera-ready (Jan 2). Tomorrow is about **coverage**, not perfection. Pickups can happen in December.

## 8. Checklist
**Robot:** Ari, visor + spare, laptop + charger, cue script tested, all lines generated, spare USB-C cable, power strip, gaffer tape.
**Camera:** camera + tripod, phone + mini tripod, charged batteries, empty cards, a light or a white bounce board, white paper or foam board for the title.
**Audio:** a phone recording close to D as backup, clap to sync each take, 30 s room tone.
**Props:** double-wall cardboard sheet, 3+ single-wall sheets, pre-cut failed test, pre-cut clean test, 2 finished pieces, laptop file in two states (spread out / nested).
**People:** D, staff member, friend, cue operator (can be Aditya). Signed releases. Staff permission and a staff member present while the laser runs.
**Before leaving:** copy the footage to two places.

## Open before the shoot
- [ ] What D cuts: animal silhouette or ornament. Cut 2 before the shoot.
- [ ] Ari's real voice lines generated (F1–F12).
- [ ] Who runs the laptop cues.
- [ ] Staff member confirmed for 2b and 5b.
