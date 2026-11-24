---
date: 2026-11-17
tags: []
draft: false
author:
url:
---
>Assignment
>1. Implement your playtest plan with your pool of participants.
>2. Collect the feedback and analyze the results.
>3. Document the experience.
>4. Write a blogpost about the process and define the next steps for your project based on your playtest feedback.1.

---
# Playtest

The main question I wanted to answer: **can someone get from "I have a file" to a finished cut with only Ari's help, and me stepping in only for safety?** For people who already knew the laser, I wanted to see what they ask Ari and why.
## The short answer

No. About four people actually cut something, and every one of them needed a person (me or a classmate) to get from Illustrator to the laser. Ari was good at the rules and the safety. It didn't know the actual steps of running the job.
## What I learned

**1. Ari knows the rules, not the procedure.** 
The context I gave Ari covers materials, file setup and hazards, but not how to send a job: print from Illustrator, the Epilog settings, pressing Go. So it guessed, and it contradicted itself. In one session it said printing from Illustrator works (that's how the job actually cut). Later it told people five times "You don't print from Illustrator." It also argued with a participant about where the origin is, and he was right.

**2. Ari listens to the whole room.** 
At the [[Blog 07. Pin‐Up|pin-up]] someone said "the interaction might not feel like a private conversation." The playtest proved it. Ari answered side conversations, people speaking other languages, and me pitching the project to visitors. It picked up names it overheard and used them. One participant asked: "When did you learn my name?" I gave the camera a visor so people can feel when it's closed. The microphone has nothing like that, and that's a contradiction in my own design.

**3. Ari is too quiet.** 
People asked it to speak louder six times, and it was already at maximum. In a crowded room this broke everything else: people missed instructions and Ari had to repeat itself.

**4. Some of my rules were too strict for the machine.** 
Ari never says settings numbers, so when a participant read the wrong row of the chart, Ari couldn't help her catch it. When someone asked whether to open the lid in a fire, Ari only repeated "Stop. Get staff now." And sending people to the Design Lab for Illustrator questions didn't work: "I want to do it now. I don't want to go to a designer."

**5. Ari believes everything you tell it.** 
It can't see the file, so its checks are only questions. Someone said their stroke was 0.0001 instead of 0.001, and Ari said they were all set. 

## What worked

- **A real safety catch.** In the first session the air compressor and filter were off. Ari asked, they said "No, we didn't," and turned them on before cutting.
- **It held the line on safety.** Ari corrected a helper who said the filter doesn't need to be turned on. It stopped someone who was about to walk away from a running job, and refused to put a pizza in the laser.
- **It adapted to experience.** It skipped the basics for experienced users, and treated someone who hadn't cut in a year as a beginner.
- **Participants liked it.** One beginner said it did a good job and that she liked the animation. She also said she couldn't hear it over the crowd and wanted more detail on every step.

## Next steps

1. Write the actual operating steps, Illustrator to finished cut, check them, and add them to Ari's context.
2. Hack a louder speaker - this is problematic due to Ari hearing himself.
3. Decide who Ari listens to in a group: a directional mic, a wake word, or push-to-talk. And no using names it overheard.
4. Loosen two rules: Ari can check numbers the user reads from the chart, and gives the actual fire procedure.
5. Run the next playtest one person at a time in a quieter spot, so I'm testing Ari and not the crowd.

---
# Demo Video

<div style="padding:56.25% 0 0 0;position:relative;"><iframe src="https://player.vimeo.com/video/1249475371?autopause=0&amp;player_id=0&amp;app_id=58479" frameborder="0" allow="autoplay; fullscreen; picture-in-picture; clipboard-write; encrypted-media; web-share" referrerpolicy="strict-origin-when-cross-origin" style="position:absolute;top:0;left:0;width:100%;height:100%;" title="What If the Shop Could Talk Back DEMOVID Aram Pundik &amp; Aditya De"></iframe></div><script src="https://player.vimeo.com/api/player.js"></script>

---
# Research Paper

Aditya and I conducted some experiments and wrote a research paper
## Abstract
A good teacher gives rods, not fish. Makerspaces are built on that idea: people learn by making things with their own hands. As makerspace staff, we see the gap every day. We cannot reach every student at once, many questions repeat, and students increasingly ask general chatbots that know nothing about the specific shop and simply hand them answers. We present Ari, a robotic makerspace tutor built on the open-source Reachy Mini and grounded in a real makerspace context. Ari handles the routine questions in a Socratic way: it states safety rules directly, guides procedures step by step, asks about design choices, offers options when a student is stuck, and hands approvals to staff. Because the room is shared, Ari's camera sits behind a physical visor that anyone nearby can close. In a 65-case safety benchmark, 184 of 195 runs met all checks, and in a classroom playtest a student completed a laser cut with Ari's guidance.

## Outlook
The interaction patterns of today’s LLMs were set quickly, mostly by a few companies, and by default they hand over answers; teaching comes later, as an optional mode. AI is now moving into robots, and the interaction design of embodied AI is still open. We chose a shared space where people gain agency by making things with their own hands, and asked what a robot there should and should not do for them. We want robots designed in behavior to adapt to people rather than the other way around: robots that know the place they are in, respect the people who never asked to meet them, and, in this case, hand decisions back. The measure of a teaching robot is what people can do when it’s gone.


![[What_If_the_Shop_Could_Talk_Back_AP_AD.pdf]]


---

Prior to class Playtest I prepared some questions:
1. Can someone get from “I have a file” to a finished cut with only Ari’s help, with you stepping in only for safety or the final check?
2. The Socratic balance: do Ari’s questions help people decide things, or annoy someone who just wants to cut?
3. Turn-taking: do people know when and how to talk to it? “Speaks only when asked” may read as “broken.”
4. Trust: do they follow Ari’s safety instructions, or look to you for confirmation?
