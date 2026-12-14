---
date: 2026-12-13
tags: []
draft: false
author:
url:
---
# MyMap V2: a map that only knows where _you've_ been

Shared Minds final, with Cody Frost

![[sn - mympa prt 1.webp]]

![[sn - mymap prot 3.webp]]
## The question we started with

A year ago Cody and I built MyMap pt 1 at ITP. It had GPS, an e-ink screen and a trail of where you've been. Over Thanksgiving we handed it to family and friends and recorded every walk. When we looked at the screen afterwards, the weekend had turned into a small 2D memory: _Lunch in Town_, _Romantic Walk_, _Where I am now_. It wasn't a map of the city. It was a map of what those days had been like.

after talking about it with my partner it became a Shared Minds project for me. Our memories are already stored in places: the corner where something happened, the block you always take home. for her - she can remember events and corelate them with locations, but not the way to get to them or how to put herself in a map. Her north is always where her nose points to. A phone map flattens all of that into the same Google grid everyone sees. MyMap only knows where _you've_ been.

## What V2 is

V2 is a pocket explorer for New York, with no phone involved:

- **Your trail, drawn** on a map that has every NYC street.
- **Click to remember.** The centre button takes a photo and drops a pin. Later you scroll through your pins by photo and the device points you back with an arrow and a distance. You don't get turn-by-turn directions, on purpose, because finding your own way is the point.
- **Explore.** It shows the nearest park, landmark, water or restroom, picked from 9,913 curated places from OpenStreetMap and NYC Open Data.
- **The nudge.** When you're on your usual route with time to spare, it buzzes and offers a detour that won't make you late. Same time, other way.

Everything it learns about you stays on the device.

![[sn - mympa prt 2.webp]]
## How it got here (and what we threw away)

Cody and I built both prototypes together. The path wasn't straight:

1. **The ambitious version.** Our first plan had two processors on a custom 4-layer board: an ESP32-S3 for the screen, wheel and trail, plus a small Linux board to run a language model and the camera. We drew and routed it. It came to about $137 a device, and the Linux side would have drained the battery.
2. **Killing the LLM.** We cut the Linux board and the language model. All the "AI" now runs on the ESP32-S3, and it's about walking rather than talking. It tells walking from riding, cleans up the GPS, learns your usual routes and nudges you toward something new. This was the best decision of the project. A language model would have been AI for show. The pathing actually understands how you move.
3. **Getting something into people's hands.** The custom board gave way to Adafruit breakouts: Feather ESP32-S3, Sharp memory display, ANO scroll wheel, GPS, compass, motion sensor, camera, microSD, haptic driver and a 2000 mAh battery. The build uses every one of the Feather's 20 logic pins.
4. **Bodies.** A hand-wired two-perfboard version came first, then a milled single board, then a pebble-shaped case chosen from five options.

### Building tools to build tools

With 20 pins and around ten breakouts, the wiring was the real enemy. Cody's Claude built a tool just for that: we were in a time crunch and kept asking ourselves what can make our lifes eaier while we build things with our hands, and it was beautiful. 
![[sn - planner-x-ray.webp]]

![[sn - planner-3d.webp]]

This is a pattern I keep seeing this semester. One of the most useful thing AI did for us wasn't the product. It built the jig. We spent less time asking "how do I wire this?" and more time asking "what should this be?"

## "This could have been an app"

Or why make a device at all?

I don't think "it's nicer" is a good enough answer, so here's my real one. I pull out my phone for a map and end up on Instagram. This device can't do that to me. And my trail stays with me, not with Google. The course spent the whole semester asking how computational media bores, misinforms, divides and inflames us, also asking if anything could have been a dating app. A single-purpose object is one honest answer to that. It's a tool that can't be turned into a feed.

Playtesters had their own answers, which were sometimes better than mine. It feels like something in the world. You could trade places with friends like a Pokédex. It could be a treasure hunt. The effort is the point. Some people saw it for kids or older people, "like a diary or a memory device". That's pt 1's original idea coming back to us.

## The most Shared Minds part: embeddings between people

We didnt finish thew part that was most meaningful for us. 
![[sn - MyMap-V2-map-zoom.gif]]
Off the device, we tested suggesting places **by meaning instead of by category**. We embedded all 9,913 places so the device could suggest "somewhere unlike your trail" rather than just "the nearest park". The whole set fits in 1.27 MB, which is small enough for the device, though so far it has only run on a Mac.

Once places live in an embedding space, **a trail stops being a line on a map and becomes a shape in meaning-space.** My trail is a cloud of the kinds of places I go. So is yours. This is the same move we made all semester with sentences and images in class, but now the data is footsteps.

That's where the shared mind is:

- **The overlap**: places that sit where both of our clouds meet. Somewhere we'd both like, but neither of us has been.
- **The gap**: "take me somewhere that's like _your_ trail, not mine." It's a way of walking through someone else's head.
- **The trade**: swapping pins like a Pokédex isn't swapping coordinates. It's swapping a little piece of how another person sees the city.

We haven't concluded anything yet, and I'd rather say so than fake it. You can't test the space between two people with one device. We need two.

## Where it honestly ends

- **Working on the bench:** screen, scroll wheel, compass, motion sensor, vibration and battery gauge.
- **Not finished:** the camera, SD card and GPS weren't all working together on the final build. It was never walked outdoors. The screens in the presentation used a simulated position.
- **Not built:** the single fab-house PCB and its case, and the nudge running on a real walk.

## If I had more time

1. Finish the one-board layout and case, and order a run of 5 (about $100 each).
2. Walk it outside for a week. A map device that has never been on a street is still a hypothesis.
3. Turn the nudge on and find out whether it's welcome or annoying.
4. **Build the second device** and test the embeddings between two people: overlap, gap and trading places. That's the actual Shared Minds experiment, and it's next.

