---
name: erowiddmtdesign
description: Dan's ErowidDMTDesign animation style, a shift of Erowid1Design for DMT stories. Use for cartoon films of DMT trip reports; use erowid1design for LSD and erowidmushroomdesign for mushrooms.
---

# ErowidDMTDesign

Erowid1Design with one idea added: the trip is somewhere else, and somebody is home. An ordinary, slightly grey room. Tiles close over it from the edges. Then a jewelled, mirrored, machine-exact place full of people who are delighted, busy or mildly put out to see you. A few minutes later, back to the sofa. Read the `erowid1design` skill first: everything there holds unless a line below changes it.

## What stays exactly the same
Same puppets and engine, 6 px ink outline, flat fills, Lilita One, white speech bubbles, hard cuts, deadpan lines of 2 to 7 words, one real voice with yellow captions, comic sound words for big hits only. People keep their ordinary clothes and normal colours in both places.

## What shifts
| | LSD | Mushrooms | DMT |
|---|---|---|---|
| Strange colours | neon rainbow | clay, honey, moss | jewel: hot pink `#ff3d9a`, orange `#ff8a2a`, yellow `#ffe04a`, green `#3df08a`, cyan `#22c8f5`, violet `#8a4bff`, on near-black `#150a30` |
| Trip pattern | wobbling rings | gills | the chrysanthemum: rings of interlocking triangles, each turning against the next |
| Movement | spins, wobbles | breathes | clicks round, unfolds, mirrors. Exact, like clockwork |
| How it starts | things go odd | slowly | seconds. A hum rises, triangles grow in from the edges until the room is gone, a pop |
| Who is there | the furniture | something humble | entities with jobs: doorkeepers, clerks, stage managers, welcomers |
| Real life | clean and bright | warm | a touch grey, so the other place can be loud |
| Time cards | black | loam | near-black violet, lime letters, a border of triangles |
| Title and end card | rings | big honey words | words that unfold sideways; the chrysanthemum on the right of the end card with the film's creature in it |
| Music | synths, wub | thumb piano, flute | rising hum, glass bells, clockwork ticks. Each film then gets one odd band of its own (works band, foxtrot, funk, organ) |
| Comedy | mania | politeness | the enormous treated as admin: a phone shop, a job interview, homework |

## Each film has its own place
Do not reuse one all-purpose psychedelic background. Give each story one set of colours (`CSET`), one lead creature and one kind of architecture, taken from the report: green shark-toothed cubes, a purple house, a jellyfish at a gate, a kitchen in full panic. The all-colours chrysanthemum is for a party only.

## The voice
The one real voice belongs to whoever runs the place. It is helpful, busy and unsurprised. It never explains the meaning of life; if it nearly does, it goes back to work.

## Story rules
- Shape: dose in conversation (short), takeoff, title, two or three rooms of the other place, back to the sofa, one small echo of it in ordinary life at the end.
- About 1:30 to 2:00. A DMT trip is short and so is the film.
- Pick funny, beautiful and strange reports. Leave out or soften what is dark or private. If the report was frightening in part, the end card says so.
- One tender beat about two thirds in, then a small joke.
- Never a recipe or a method. End card: title, "Based on ... by ..., on Erowid", "Names and dialogue are invented", and an honest line of care from the report itself.
- No strobing: nothing full-screen flashes or jumps more than about twice a second. Patterns turn or drift.

## Making one
Work in the `erowid-vids` repo and follow its `CLAUDE.md`.

1. `bash kit/new.sh <dir> dmt` copies the shared kit plus the DMT parts.
2. Write `script.txt`, run `gen.py`, write `scenes.js`, run `probe.py` (draws every scene and reports crashes), then `look.py` and look at a still of every line.
3. Write `audio.py` starting with `from dmt import *`, and run it before filming.
4. Film, look at a contact sheet, then `kit/pub.py` with `"drug":"DMT"`.

`kit/dmt.js` draws: `chrys` (chrysanthemum), `lat` (wall of triangles, any colours or sizes), `close_` (the takeoff, 0 to 1), `tunnel`, `mir` (mirror something round a point), `solid` (turning cube, octa, ico, tetra, slab), `gems`, `glow`, `eyeB` (an eye), `imp` and `crowdI` (small delighted somebodies), `FL` (a floating person), `SIT`, `FLR`, `flip` (title words), `calm` (a quiet disc behind someone), `stair` (turns that click), `fuzz`, `endD`, `REAL` (the grey for ordinary rooms), `CSET` (colour sets).
`kit/dmt.py` plays: `takeoff`, `carrier`, `popin`, `bloom`, `glass`, `hyper` (glass clockwork), `shimmer`, `heaven`, `chatter`, `ratchet`, `inhale`, `exhale`, `cough`, `dtitle`, `dcard`.

## Mistakes to avoid
- Put `calm` behind people in front of a full-colour pattern, or they vanish.
- `solid('cube')`: face 1 is the front. Draw a face there and nowhere else.
- A blob or hair drawn with many thin outlined strokes goes black. Use fewer, fatter ones.
- Do not draw a known character or brand, even if the report names one.
- Do not reuse a film's creatures for a different story unless Dan asks.
