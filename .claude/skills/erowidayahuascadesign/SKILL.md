---
name: erowidayahuascadesign
description: Dan's ErowidAyahuascaDesign animation style, a small shift of Erowid1Design for ayahuasca stories. Use for cartoon films of ayahuasca trip reports; use erowid1design for LSD and erowidmushroomdesign for magic mushrooms.
---

# ErowidAyahuascaDesign

Erowid1Design moved to a jungle at night: one candle, a rattle, and patterns you could almost sing. Someone who knows the LSD and mushroom films should feel it is the same show on a third night. Read the `erowid1design` skill first: everything there holds unless a line below changes it.

## What stays exactly the same
Same puppets and engine, 6 px ink outline, flat fills, Lilita One, white speech bubbles, hard cuts, deadpan lines of 2 to 7 words, one real voice with yellow captions, music that stops dead on the turn. People keep their ordinary bright clothes.

## What shifts, and by how much
| | LSD | Mushrooms | Ayahuasca |
|---|---|---|---|
| Strange colours | neon rainbow | earthy | jungle at night: leaf `#2f8f6b`, jade `#3fc59a`, gold `#f5c451`, ember `#f0813f`, macaw `#e0506a`, violet `#8a5fd0` |
| Trip pattern | rainbow rings | gills | a slow maze of glowing double lines (`lattice`); stepped diamonds for the deep part (`bloom`) |
| Movement | spins | breathes | sways, as if to a leaf rattle |
| Edges | tabs, eyes | mushrooms, spores | vines growing in from two corners, fireflies |
| Light | clean | warm wash | darkness pushed back by a candle, in flat steps (`dark`) |
| Time cards | black | loam brown | midnight teal, gold letters, a vine growing |
| Music | synths, wub | thumb piano, flute | leaf rattle, whistled tune, nylon guitar, low hum, frogs |
| Comedy | mania | politeness | waiting for it to work, buckets, being asked if you're OK |

## The voice
The one real voice is whoever turns up: a dog, a bucket, a frog, a lawn, a sunbeam, a fire, a guitar, a horse. It is unbothered and has been here longer than the people. It is kind without being soft, and never lectures.

## Story rules
- Choose the funny, beautiful and tender parts. Being sick is part of nearly every report: one BLURGH, off to the side or into a bucket, treated as good manners. Never detail.
- Leave out suicidal feelings, stopping medicines, diagnoses, curses and possession. If a report is mostly those, choose another.
- One true insight a film, small enough to say in a line ("She hadn't finished." "They're only thoughts."), then a joke.
- What was taken comes up in talk as cups or glasses. Never a recipe, ingredients by weight or a method, even when the report has one.
- Ceremony leaders are ordinary, funny, competent people: calm, usually the only one who knows what is happening. Never magical or comic because of where they are from. No face paint, headdresses or copied traditional designs. The line patterns are our own.
- End card (`fin`): title, credit, "Names and dialogue are invented", and the care line about antidepressants and having a sober guide. Keep that line on every film.
- Under 3 minutes. Around 1:40 to 2:05 works well.

## Making one
Work in the `erowid-vids` repo and follow its `CLAUDE.md`. `bash kit/new.sh <dir> aya`, then as for any film. Start `audio.py` with `from aya import *`.

`kit/aya.js`: `maloka` (round house; pass colours so films differ), `jungle` (`{day:1}` too), `mat`, `candle`, `bucket` (`face:1` to make it talk), `cup`, `bottle`, `rattle`, `drumH`, `guitarP`, `frog`, `dogP`, `serpent`, `vine`, `corners`, `flies`, `lattice`, `bloom`, `dark`, `sitP` (sitting on the floor), `abed` (under a blanket), `hd` (a head anywhere), `C_` (a character in one line), `rise` (title words), `fin` (end card).
`kit/aya.py`: `rat` (rattle), `whis` (whistled tune), `song` (both, with a hum), `strings` (whole nylon guitar tune), `vision` (the big moment), `frogs`, `night`, `lights`, `slurp`, `blurgh`, `atitle`, `acard`, `aend`.

## Mistakes to avoid
- Captions cover the bottom 80 px. A bucket or anything short that talks needs lifting to about y 600.
- `dark` goes last in `draw`. Put a light near every face that matters, or it goes grey.
- `lattice` over a busy `bloom` is unreadable. Use one.
- `DECO.tee` is (size, text, colour). For a plain shirt use `DECO.tee(0)`.
- Things rushing past the whole frame flash. Keep them under about 600 px a second and run `kit/check.py`.
