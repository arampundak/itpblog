---
date: 2026-12-11
tags:
  - thesis
  - proposal
draft: true
author: Aram Pundik
url: https://docs.google.com/document/d/1gzdVhW4AHheduA8_1rUm3pBWnK4KRR1x9GZnkhpb7J8/edit
---
# A Robot That Wants to Be Needed, Less

## Aram Pundik

**Categories:** Robotics / Human-Robot Interaction (missing category), Interaction Design, Product Design, Machine Learning, Privacy/Security.

# Project description

It sits on the counter. It notices me coming home, asks how I am, reminds me of the email I overlooked. Thanks? I guess?

AI is moving into our homes, and soon it will have a body. I want to build that body, and live with it.

This semester I built [Ari](https://vimeo.com/1249475371?share=copy&fl=cl&fe=ci), a tutor robot on Reachy Mini, an open-source platform. It sat by the laser cutter in the ITP shop, giving students rods, not fish. It asked before it told, except on safety, and it could only see once a student opened the visor over its camera. Somewhere in the playtests, it became he. He waited. He hesitated. He was deciding when to speak first, and in what tone of voice. That turned out to be the hardest design decision of all.

Now he moves home with me, and the question gets personal. How often should he come out? I imagine something like a cuckoo clock. He pops out a few times a day for a short moment, then goes back in. But out of the box, he has no idea when those moments are. He has to learn me, from when I engage, when I say "not now", and when I walk away. As he learns, he should start fewer conversations and leave more of them to me.

While I live with Ari, I'll build his successor: a small object in high-finish wood, somewhere between furniture and a gadget, with a simple neck, a few expressive movements and no screen. Its AI runs locally, so whatever it sees, hears and remembers stays in my home unless I ask.

It, he, they. I'll keep a diary and a log of every interaction, and by May I hope to know which word fits. This is autoethnographic research through design.

# Central question

**How much initiative should a robot that lives with you take, and how does it learn when to step back?**

- **When should it come out?** It greets me when I come home. I'll repeat the entrance 20 times a session, changing when and how it greets, until it feels right rather than intrusive.
- **How do I say "not now"?** By voice ("not now", "quieter") or with a tap on its nose. Every "not now" is also a lesson for the robot.
- **What can I tune?** Its character as dials: how chatty, how sassy, how sweet, the way Cooper turns down [TARS's humor setting](https://youtu.be/p3PfKf0ndik?si=dCBmOKXtaLT-T8Kp) in Interstellar. Which dials matter, and which make it condescending?
- **What does the body add?** I own an Alexa I never use. The same AI will run on that speaker and in the robot, so I can say what the body changed, or admit it didn't.

**Character**, for me, is the context the robot has and the dynamic it creates with me: sweet or sassy, chatty or quiet, a robot that sometimes sends me to a person instead of answering. Because the AI is mine and runs locally, I design that character fully, rather than renting someone else's. I switch between it, he and they on purpose. Moving from machine to someone is part of what I'm studying.

This is a design inquiry. It starts with a sample of one (me) and grows to a few more people. It's not a controlled experiment.

# Motivation

Every belief here comes from something that happened.

- **Poor interaction is a design failure.** Children grow up giving orders to voice assistants that only wait to obey. I cross the street with a stroller and can't tell whether the driverless car has seen me. My Alexa sits unused because it never starts anything and never shows that it noticed me. What's missing in all three is a social signal. Did it notice me? What is it about to do? What does it know? A body can show that. And design decides the outcome. The same AI tutor helped or hurt students' learning depending on how it was designed (Bastani et al., 2025).
- **A good helper wants to be needed less.** At my Bezalel graduation critique, someone said a philosopher would rather give an answer good enough to keep the conversation going than one that ends it. Ari's playtests showed the other side: pure Socratic questioning frustrated beginners, so Ari now offers options after two unanswered questions.
- **Privacy is a design decision too.** A robot that knows my schedule, hears my home and sees my face should not send any of it away by default. Running locally makes that possible today.
- **I want to know Ari, not only document him.** I've spent far more time with Ari as videos and documentation on my screen than sharing a space with him. A robot that's easy to love should be careful about how much it's needed. I think the only way to really study that is to live with one.

# Intended audience

**Designers and engineers building home and social robots**, and the people who will live with them. The industry default is a robot that does things for you, sends your data to the cloud and hides what it perceives. I want to show them a working alternative, and give them a short framework for how much initiative a robot should take and how it learns.

**How I'll involve people:**
- **Winter Show:** visitors meet two robots side by side: Ari with his designed character, and a stock Reachy Mini with Pollen's default one.
- **Two clay workshops:** participants meet a robot first, get a short brief, shape the robot they'd want at home and the thing it should never do, then talk about it.
- **One or two households** for a week or two, if ethics review allows, with diaries and an end interview, including: how social do you want your robot to be?
- **HRI 2027 conference (March):** I'll review the framework and rubric with robot ethics and robot sociology researchers.
- **A conversation log on my blog:** who I talked to, and how each conversation changed the question.

# Context

I chose these in three groups: what I'm designing against, how a robot can learn when and how to act, and why design and method matter.

1. **ElliQ (Intuition Robotics).** A proactive home companion for older adults, with a screen. The closest existing product to what I'm building.
2. **Jibo, Kuri, Anki's Vector, Amazon Astro.** The home robots of 2017–2021, mostly shut down. Guy Hoffman (IEEE Spectrum, 2019) points to weak long-term engagement, single-turn conversation and high price. Language models fix the conversation; what a home robot is for, and how much it should do, is still open.
3. **Cha et al. (opportune moments for smart speakers).** A one-week home field study of when people welcome a speaker that starts the conversation. The closest study to my greeting test.
4. **Banerjee, Silva & Chernova, "Effects of Interruptibility-Aware Robot Behavior" (2018).** A robot that learned when people were busy interrupted at better moments and was rated more considerate.
5. **Ritschel, Baur & André (RO-MAN 2017), and Ritschel's later work.** Reinforcement learning that adapts a robot's linguistic style and personality to a user from social signals. The precedent for a robot that learns my style.
6. **Peng et al. (CHI 2019).** A highly proactive service robot felt inappropriate; medium proactivity worked better.
7. **Hu et al., ELEGNT (Apple, 2025).** A lamp robot whose movement is both functional and expressive. Yuhan Hu's question, "what does the body add?", shaped my Alexa comparison.
8. **Luria, Hoffman & Zuckerman (CHI 2017).** A social robot gave people better awareness of a smart home than a screen or voice interface.
9. **Bastani et al. (PNAS 2025); Wood, Bruner & Ross (1976).** Design decides whether AI help builds skill, and good help fades as skill grows.
10. **Neustaedter & Sengers, "Autobiographical design in HCI research" (DIS 2012).** The method for living with my own design.
11. **Beosound Balance (Bang & Olufsen) and teenage engineering's Choir.** The form language: desirable objects in a home, not gadgets.
12. **My own work: *Alexa, Pass the Salt* (Bezalel) and Ari (ITP, HRI 2027 Student Design Competition).** The first gave me the question; the second the Socratic rule, the visor and the platform.

# Form

- **A new robot:** a wooden shell, a neck with two or three motors, a speaker, maybe a visor. It moves like ElliQ, without the screen. Built as a tethered prototype first, then standalone.
- **Ari, while I build:** he lives with me first, so the research starts before the new robot exists.
- **A local AI:** speech, language model, voice and memory running in my home. Cloud only when I explicitly ask.
- **Character as dials:** text profiles the AI rereads, with rules for when to come out, when to ask and when to stay quiet. It learns timing and style from my responses.
- **An interaction log:** who started each conversation, and whether the other engaged or said "not now". This is the evidence of whether the initiative shifts.
- **A short framework, a film, and a live presentation** with the robot in the room.

# Personal Evaluation Rubric

1. **A robot I want to keep:** standalone, local, and on my counter after the thesis ends.
2. **The initiative shifts:** the log shows it starting fewer conversations and me starting more, without it feeling cold.
3. **It learns:** its timing gets better over the weeks, and "not now" is respected.
4. **The body earns its place:** I can say what the robot did that the same AI on my Alexa didn't, or say honestly that it didn't.
5. **Others can use it:** robot ethics and sociology researchers at HRI 2027 have reviewed the framework.
6. **My view changed, and I can show how,** through the diary and the conversation log.

# Production Plan

| When         | Meeting     | What I'll have ready                                                                                                          |
| ------------ | ----------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Dec 18–19    | Winter Show | Ari (designed character) next to a stock Reachy Mini; short visitor check-ins.                                                |
| Winter break |             | Ari lives with me: diary, log, greeting tests. Local AI stack running. Robot v0: shell, neck, speaker, tethered to my laptop. |
| Late Jan     | Meeting 1   | Three weeks of home diary. v0 moving and talking locally.                                                                     |
| Feb          | Meeting 2   | Learning from "not now" and engagement in place. Character dials. Workshop 1.                                                 |
| Late Feb     | Meeting 3   | v1 replaces Ari at home. Alexa comparison week. Ethics review answered.                                                       |
| March        | Meeting 4   | HRI 2027 review. Workshop 2. Standalone robot, no laptop.                                                                     |
| Early April  | Meeting 5   | One or two other homes done. Framework draft. Film storyboards.                                                               |
| Late April   | Meeting 6   | Film. Framework v2. Live presentation rehearsed.                                                                              |
| May          | Thesis Week | Live presentation with the robot in the room.                                                                                 |
