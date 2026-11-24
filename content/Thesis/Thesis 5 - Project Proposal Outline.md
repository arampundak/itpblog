---
date: 2026-11-16
tags:
  - thesis
  - proposal
draft: true
author: Aram Pundik
url: https://docs.google.com/document/d/1gzdVhW4AHheduA8_1rUm3pBWnK4KRR1x9GZnkhpb7J8/edit
---
# Project Proposal

Checklist:
- [x] Working title
- [x] Project description
- [x] Central question
- [x] Motivation
- [x] Intended audience
- [x] Context
- [x] Form
- [x] Personal evaluation rubric
- [ ] Production plan (meeting dates still to fill in)

# A Robot That Wants to Be Needed, Less

## Aram Pundik

## Categories

Missing category: **Robotics / Human-robot interaction.**
Interaction Design, Product design, Education, Machine learning, Privacy/security.

# Project description

Machines that act on their own initiative are already around us. My thesis is about how they should behave when they do.

I started from three scenes. Children who grow up with voice assistants learn to speak to them in commands. I'm crossing the street with a stroller and can't tell whether the driverless car has seen me. A student at a maker space is stuck, and the robot next to them can see it. In each one, a machine shares our space and we can't read it, or it does too much for us.

The first robot I built for this inquiry is Ari, a proactive tutor on a Reachy Mini that sits by the laser cutter in the ITP workshop. It notices when a newcomer is stuck and asks rather than tells, except on safety, where it is direct. Only the student can open its visor to let it see, and anyone can close it. Ari is my entry to the HRI 2027 (conference) Student Design Competition.

This spring I'll take what Ari taught me into a second, deliberately different setting, where the robot belongs to the person instead of an institution or is seen by people who never chose to use it. That way I can test which parts of the behavior hold and which break.

The outcome is a set of working robots built from hardware anyone can buy today; a framework for proactive robot character in shared spaces, tested in two settings; and a presentation where the robot is live in the room. The future I'm describing should be something the audience meets, not something they imagine.

# Central question

**When a robot that shares our space takes the initiative, how should it show what it has noticed, and when should it step back, so that people keep their agency and keep turning to each other?**

Sub-questions, one from each starting scene, plus one about the body:
- **Being read (the stroller).** How does a robot show that it has noticed you and what it is about to do?
- **Agency (the child, the student).** How much should it tell, and how much should it ask? Should its help fade as a person learns?
- **Each other.** Does it send people to each other, or replace them? Ari hands off to the shop staff. Can a robot make people turn to each other more?
- **Consent.** What does it see and hear, and who decides? The visor is my first answer.
- **The body.** What does physical presence add that a voice assistant or a screen can't? I'll test this directly instead of assuming it.

How the project addresses it: research through design. I build robots, place them in real shared spaces with real people, and document what changes. This will start as a design inquiry with small groups, then might go to controlled experiment.

# Motivation

At Bezalel I made *Alexa, Pass the Salt*, I learned that that children who grow up with voice assistants learn to speak in commands, so I made three objects that gave a voice assistant different personalities. In the critique, someone said a philosopher would rather give an answer good enough to keep the conversation going than one that ends it.

The AI we use today is overly agreeable, rarely admits what it doesn't know, and does the work for us. Research is starting to measure the cost: students who practiced with an unrestricted AI tutor did worse once it was taken away, while a version designed to guide them did not have that effect. My argument is that this harm depends on interaction design, not on the technology. As AI moves into objects that share our homes, streets and workplaces, the way it behaves stops being an interface question and becomes a social one. We should teach these machines to adapt to us, not adapt ourselves to them.

I came to ITP as an industrial designer to move into robotics because I believe we will live with robots, and they should be designed with care. I want to design one that is glad when you need it less.

# Intended audience

**Designers and engineers building robots and embodied AI** that will share public and home spaces. The default is that a helpful machine does the task for you, and that the robot's perception stays invisible. I want to give them working examples, a framework and evidence for another way. They will encounter it at the thesis show, in the framework and documentation on my website, and in short papers to HRI venues.

**The people who will live and work next to these robots:** students in makerspaces, parents, anyone sharing a space with a machine they didn't choose. They will encounter the robots in the places where I test them.

**The thesis audience itself.** At the presentation, the robot will be in the room and act on its own initiative toward the audience. They should leave feeling that this is already possible.

How I'll involve people during development:
- **People at each test site** (students, staff, bystanders) through short sessions, check-ins and interviews.
- **Two or three short workshops** with a few people, some clay and one question: "What should a robot never do for you?"
- **HRI 2027 in March:** I'll show the work in progress to researchers there and ask for critique.
- **ITP peers and the shop staff** for playtests.

# Context

1. **Druga, Williams, Breazeal & Resnick, "Hey Google is it OK if I eat you?" (IDC 2017).** Children aged 3 to 10 interacting with Alexa, Google Home, Cozmo and Julie. The research behind my first scene: how children read and talk to agents.
2. **Dey et al., "Taming the eHMI jungle" (Transportation Research Interdisciplinary Perspectives, 2020).** A taxonomy of the external interfaces automated vehicles use to communicate with pedestrians. My second scene is an established research field. I'm taking its core question, how a machine shows it has noticed you, into robots.
3. **Peng, Kwon, Lu, Wu & Ma, "Design and Evaluation of Service Robot's Proactivity" (CHI 2019).** A highly proactive robot was seen as inappropriate even though it gave people more information; medium proactivity worked better. Direct evidence that "how much initiative" is a design variable.
4. **Bastani et al., "Generative AI without guardrails can harm learning" (PNAS, 2025).** About 1,000 high-school students practiced math with a plain GPT-4 interface or a tutor with guardrails. The plain version helped in practice but hurt once access was removed; the guardrails largely prevented that. The measured version of my claim that design decides the harm.
5. **Traeger, Strohkorb Sebo, Jung, Scassellati & Christakis, "Vulnerable robots positively shape human conversational dynamics" (PNAS, 2020).** When a robot admitted mistakes, people in the group talked to each other about twice as much. Evidence that a robot's behavior changes how people treat each other.
6. **Hu et al., ELEGNT (Apple, 2025).** A non-anthropomorphic lamp robot whose movements are both functional and expressive. The closest reference for how my robots signal attention and intent through motion. Yuhan Hu's question to me, "what does the body add?", became a sub-question.
7. **Luria, Hoffman & Zuckerman, "Comparing Social Robot, Screen and Voice Interfaces for Smart-Home Control" (CHI 2017).** Situation awareness was highest with the robot and lowest with voice. A precedent for testing what the body adds.
8. **Carla Diana, *My Robot Gets Me* (Harvard Business Review Press, 2021).** Puts the relationship between a person and a product at the center of design. Her persona thinking (housekeeper, butler, bartender, nanny) is the vocabulary I use for how much a robot steps in. [verify the page before citing the persona exercise]
9. **Wood, Bruner & Ross (1976) and Kirschner, Sweller & Clark (2006).** Scaffolding has to fade as skill grows, but pure discovery fails beginners. Together they shape Ari's rule: guide first, then step back; answer directly on safety.
10. **Lisanne Bainbridge, "Ironies of Automation" (1983).** Automating the routine part leaves people without practice for the moment they need the skill. The argument for a robot that teaches instead of doing.
11. **Lucas, Gratch, King & Morency, "It's only a computer" (Computers in Human Behavior, 2014).** People disclose more to an agent they believe isn't human. The same property that makes it easy to ask a machine makes it easy to stop asking people.
12. **Little Signals (Google and Map Project Office).** Objects that communicate through minimal movement and sound. It also shows a near future set in the present, which is how I want my work to read.
13. **Tweenbots (Kacie Kinzer, ITP).** Cardboard robots that reach their destination only if strangers help them. A robot in public space that connects people by needing them.
14. **My own work: *Alexa, Pass the Salt* (Bezalel) and Ari (ITP, HRI 2027 SDC).** The first gave me the question; the second gave me the platform, the Socratic rule and the visor.

# Form

- **Working robots in real places.** Reachy Mini–based robots, available today, in wooden shells (veneer laminated over 3D-printed forms, following Ian's and Niko's fabrication advice). No renders and no speculative props: everything shown runs.
- **Physical signals of perception and intent.** The visor (only the person can open it, anyone can close it), head and antenna motion that shows whom the robot is addressing and what it noticed, and a spoken statement of what it can see and hear.
- **Character written as text.** A profile the AI rereads every turn, versioned per setting, with rules for when to tell, when to ask, and when to stay quiet.
- **A framework** for proactive robot character in shared spaces, drawn from the shop and the second setting.
- **A live presentation.** The robot is in the room and acts on its own initiative toward the audience: it notices them, shows what it sees, and hands the conversation back to me and to them.
- **A short film.** Story first: real people, real places, the present day.

What I learned from Ari so far (Fall 2026):
- Character written as text is easy to change and easy to break.
- The voice model only gets the persona through word choice, so movement has to carry more of the character.
- Students' voices and a transcript leave the room with nothing on the robot showing it. That's why I added the visor and the spoken disclosure.
- Pure Socratic questioning frustrates beginners. After two unanswered questions, Ari now offers options.
- In A/B tests people preferred rounder shapes than mine, which I need to answer, not ignore.

# Personal Evaluation Rubric

1. **People can read the robot.** In tests, people can say what it noticed and what it was about to do.
2. **People keep their agency.** They finish the task themselves, bring better questions to staff, and say they could do it again.
3. **People turn to each other.** I can document moments where the robot led someone to another person rather than replacing them.
4. **The body earns its place.** A comparison with a voice-only version shows a difference I can explain, or I can honestly say it doesn't.
5. **A framework someone else could use,** tested in two different settings.
6. **The future lands in the present.** People who watch the presentation or film describe it as possible now, not as science fiction.
7. **I stretch myself technically.** I write the robot's behavior myself instead of only directing it.

Success means I can show and explain what changed, not prove it statistically.

# Production Plan

Meeting dates to be filled in from the [Spring meeting outline](https://sites.google.com/nyu.edu/itp-thesis/part-ii-spring).

| When | Meeting | What I'll have ready |
| ---- | ------- | -------------------- |
| Dec–Jan (winter break) | | Ari write-up finished. Shortlist of second settings, compared by what each one changes (who owns the robot, how long people live with it, bystanders who didn't choose it). |
| Late Jan | Meeting 1 | Second setting chosen and access confirmed. What carries over from Ari and what has to change. |
| Feb | Meeting 2 | Robot adapted to the new setting: character v1, signals, visor. Workshop 1 done. |
| Late Feb | Meeting 3 | First sessions in the second setting. Voice-only comparison planned. |
| March | Meeting 4 | HRI 2027: show work in progress and get critique. Comparison run. First findings. |
| Early April | Meeting 5 | Framework draft. Live presentation designed and rehearsed with the robot. Film storyboards; shoot week booked. |
| Late April | Meeting 6 | Film shot and edited. Framework v2. Thesis archive materials. |
| Early May | Thesis Week | Live presentation with the robot in the room, plus the film. |

---

## Notes to self (delete before submitting)

- **Second setting:** not chosen yet. Candidates: a public makerspace outside ITP (Kari's suggestion), a home, a space with many bystanders.
- **Carla Diana persona exercise:** find the page in *My Robot Gets Me* before citing it.
- **Participants:** ask Nasif whether testing outside the shop needs IRB/CITI. Kari recommended doing CITI anyway.
- **If the second setting is a home:** a home-robot thesis overlaps with Tuesday Labs' product. Check NDA/IP terms.
- **Spring meeting dates:** the Spring outline page needs an NYU sign-in, so the dates are not filled in.
