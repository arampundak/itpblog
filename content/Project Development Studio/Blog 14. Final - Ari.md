---
date: 2026-12-13
tags: []
draft: false
author:
url:
---
The Ask:
>12. Finish and document your project.
>13. The Deck: What is your story? Why should I care? How are you telling it?
>14. Presentation and Final Critique.

---
# Ari: What if the shop could talk back?

![[pdev - final deck class 01.webp]]

Ari is a small tutor robot that stands next to the laser cutter. It tells you the safety rules plainly, asks you about your design choices, and hands every approval to shop staff. It succeeds when you need it less next time.

Built with Aditya De, and entered into the HRI 2027 Student Design Competition (theme: Robots in Public Spaces).

In this post: the problem, what Ari is, the film, then the process (brief, form, hacking a borrowed robot, playtest), and what is still missing.

---
## The problem

The shop puts a laser cutter in front of people who have barely used one. Staff can't be at every machine at once, and many of the questions repeat. So students ask a general chatbot. It doesn't know our shop, and it just hands them the answer.

A good teacher gives a fishing rod, not a fish. Makerspaces are built on that idea. I wanted to know what a robot in a shared room should and should not do for the people in it.

## What Ari is

**Topic:** a character interface in a public space
**Attribute:** interactive, Socratic, direct about safety
**Device:** embodiment (as pedagogy)
**Mood:** warm, crafty, dry-witted

Ari has five degrees of guidance:

| | |
|---|---|
| **Tell** | Hazards and hard rules, stated plainly |
| **Guide** | One procedure step at a time, the student does it |
| **Ask** | One question about a design choice |
| **Offer** | Two or three options when you're stuck |
| **Hand over** | Approvals go to staff, with the question ready |

A robot in a shared room serves more than the person talking to it:
- **Newcomer:** one step at a time, questions on design
- **Returning user:** gets the one step they forgot
- **Bystander:** never called out, and can close the visor
- **Staff:** keep every approval, Ari preps the handoff

Ari speaks only when spoken to. Its camera sits behind a physical visor that anyone nearby can close.

## The film

One thing first: this film is scripted. I puppeted Ari from a laptop (Wizard of Oz). It shows the interaction we are designing toward, not what Ari does on its own today. The playtest below is the honest version.

<div style="padding:56.25% 0 0 0;position:relative;"><iframe src="https://player.vimeo.com/video/1249475371?autopause=0&amp;player_id=0&amp;app_id=58479" frameborder="0" allow="autoplay; fullscreen; picture-in-picture; clipboard-write; encrypted-media; web-share" referrerpolicy="strict-origin-when-cross-origin" style="position:absolute;top:0;left:0;width:100%;height:100%;" title="What If the Shop Could Talk Back DEMOVID Aram Pundik &amp; Aditya De"></iframe></div><script src="https://player.vimeo.com/api/player.js"></script>

---
# Process

## From pitch to final

| Date | |
|---|---|
| Sep 29 | **Pitch:** Jig Sawyer, Jr., a greeter for the shop desk ([[Blog 03. TADM & Pitch Deck]]) |
| Oct 3 | **Day one:** borrowed Reachy Mini Lite, silent mic. The mic ribbon cable was installed upside down ([[Reachy Mini Experiment 1]]) |
| Oct 20 | **Pin-up:** persona changed to a Socratic tutor ([[Blog 07. Pin‐Up]]) |
| Nov 12 | **Form:** rounder body, a visor over the camera ([[Blog 08. World‐setting]]) |
| Nov 16 | **Build:** visor head printed, SDC film shot |
| Nov 17 | **Playtest:** 16 walk-up sessions at the laser ([[Blog 10. Playtest]]) |
| Nov 20 | **Submitted:** HRI SDC paper and film |
| Nov 30 to Dec 5 | **Ari 2:** new head and body shells designed, printed and fitted on the robot |

My original [[Blog Timeline 01|timeline]] had the wood shell locked by late October and the film shot in early November. Failed in both. The competition deadline became the real schedule.

## A tight brief

I'm an industrial designer working in robotics. While developing the project I found the HRI Student Design Competition, and its brief pulled my thoughts together. One question in it stuck: what about the people who never chose to meet your robot? That question became the visor.

We wrote it up as a four-page paper with Aditya: [[What_If_the_Shop_Could_Talk_Back_AP_AD.pdf|What If the Shop Could Talk Back]].

## Character before form

Ari's character is written in layers:
1. **Profile** - personality ([[profile_ari_1]])
2. **Grounding doc 1** - the ITP shop and the laser rules ([[Grounding Doc 1]])
3. **Grounding doc 2** - tutoring principles ([[Grounding Doc 2]])

The first profile gave Ari a demographic persona. It produced stereotyped speech, and a synthetic voice can't carry age or background anyway, so the label only pushed word choice toward cliché. We dropped it for traits: warm, patient, dry humor.

## Boxy, friendly, then buildable

![[pdev - sketches combined.webp]]

I started boxy, because Ari lives in a world of machines. Pedro pushed back at the [[Blog 06. Desk Critique|desk critique]]: rounded forms are less intimidating, and that's the norm for social robots. I tried rounder.

![[pdev - mockup 2 with reachy.webp]]

Then manufacturing decided the rest. Ian and Niko told me 5-axis CNC wood is expensive and heavy, and that veneer bends on one axis only. So the shell became flat faces joined by single-axis bends, 3D printed and covered in veneer. That landed between boxy and round, which is where I think it belongs.

![[pdev - final deck class 09.webp]]

I also tried a scholar hat and safety goggles to carry the persona into the form. The hat read as a costume and as hierarchy. The goggles turned into the visor, because a visor does a job: it shows the camera is closed.

![[pdev - final deck class 04.webp]]

## Hacking a borrowed robot

Ari runs on a Reachy Mini Lite by Pollen Robotics, borrowed from a friend, so whatever I did had to come off cleanly.

What had to stay:
- **The bottom head.** Its six ball joints define the Stewart platform's kinematics.
- **All nine motors, antennas included.** The motor controller won't start if any are missing, so the antenna motors now live inside the new head without their arms.
- **The mic array.** Its direction-finding depends on the exact spacing of the mics.

So I designed the new, larger head around those parts, with new shells that slide on the way the stock ones do. The bigger head would have crashed into the body in the stock sleep pose, so I calibrated the head's range of motion and set a new, safe sleep pose.

**Ari 2** went further: new upper and lower body shells from my "body 45" form study. They keep every stock screw boss, tower and bearing seat inside, so the robot assembles exactly like stock and only the outside changes. Printed on Dec 5 and checked on the robot's internals: they fit.

## How it talks

![[pdev - software architecture.webp]]

Ari runs from my fork of Pollen's conversation app (aaram-v1) on a laptop. A fast, hosted voice model answers right away. When a question needs research, a stronger model (Claude, with web search) works on it in the background and passes the voice model a short brief. That background advisor is Aditya's work. Both read the shop documents above.

For the playtest I turned off dancing, emotions and head tracking (untested with the new head), and kept the camera closed.

---
# Playtest, November 17

![[playtest-bw-small.mp4]]

The question: can someone get from "I have a file" to a finished cut with only Ari's help?

16 walk-up sessions at the laser, about two hours. About four people got to a cut. **Zero finished with Ari alone**; each time a person took over at Illustrator and the laser driver.

What failed:
- **Procedure.** Ari knew the rules but not the steps of sending a job, so it invented them and contradicted itself.
- **Listening.** It answered everyone nearby, people speaking other languages, and me pitching the project. It used names it overheard. I gave the camera a visor and left the microphone open, and that's a contradiction in my own design.
- **Volume.** Six requests to speak up, with the volume already at 100%.

What worked: in the first session the air compressor and fume filter were off. Ari asked, they checked, and they turned them on before cutting. It also stopped someone from walking away from a running job.

Full analysis: [[Blog 10. Playtest]] and [[ari-playtest-17:11-analysis]].

---
# Where it is now

**Done:**
- Ari 1: a working tutor on a visor head, a playtest, the SDC paper and film
- Ari 2: head and body shells designed, printed and fitted

**Not done yet:**
- A verified laser procedure, written with more user testing
- A louder speaker. An external one breaks echo cancellation, so Ari would hear itself, which makes this harder than it sounds.
- Listening only to the person up close: a directional mic, push-to-talk or a wake word
- One-on-one playtests in a quiet spot, so I'm testing Ari and not the crowd

**Next dates:**
- HRI SDC decision: Dec 18. Camera-ready: Jan 2.
- ITP Winter Show, Dec 18 to 19: Ari next to a laser that is switched off, plus a second, stock Reachy Mini as a greeter, the same hardware with a different character.

## What I learned

- **A tight brief is a gift.** The competition gave me a deadline and a question, and the question gave me the visor.
- **Constraints designed the form.** The kinematics fixed the head; the veneer fixed the surfaces. Most of the form was decided by what couldn't change.
- **A film is not a test.** The scripted film was easy to make look right. The playtest told me what Ari actually is.
- **Consent has to cover every sense.** I closed the camera and forgot the microphone. In a shared room, the microphone matters more.

The measure of a teaching robot is what people can do when it's gone.

---
## Links
- Presentations (class version and 10 min): [[Blog 13. The Deck]]
- Paper: [[What_If_the_Shop_Could_Talk_Back_AP_AD.pdf]]
- Film: [Vimeo](https://vimeo.com/1249475371)
- Platform: [Reachy Mini by Pollen Robotics](https://github.com/pollen-robotics/reachy_mini)
- Course: [Project Development Studio wiki](https://github.com/juxtapix/PDev/wiki)
