---
name: erowidmushroomdesign
description: Dan's ErowidMushroomDesign animation style, a small shift of Erowid1Design for magic mushroom stories. Use for cartoon films of mushroom trip reports; use erowid1design for LSD.
---

# ErowidMushroomDesign

Erowid1Design with the dial turned a tiny bit, from electric to earthy. Someone who knows the LSD films should feel it is the same show on a different night. Read the `erowid1design` skill first: everything there holds unless a line below changes it.

## What stays exactly the same
Same puppets and engine, 6 px ink outline, flat fills, Lilita One, white speech bubbles, hard cuts, deadpan lines of 2 to 7 words, one real voice with yellow captions, music that stops dead on the turn, comic sound words for big hits only. People keep their ordinary bright clothes.

## What shifts, and by how much
| | LSD (Erowid1Design) | Mushrooms |
|---|---|---|
| Strange colours | neon rainbow | clay `#d9654a`, honey `#eda04a`, cream `#f6dc8a`, moss `#8fb565`, lichen `#3f8f86`, dusk `#875c9e` |
| Trip pattern | wobbling rainbow rings | gills and growth rings, fine lines running to the middle |
| Floor | black-and-white checker | moss |
| Movement | spins, wobbles, zooms | breathes: everything swells and settles together, about once every 6 seconds |
| Edges of the frame | tabs, eyes, stars | mushrooms sprouting in corners, drifting spores, root threads joining things up |
| Light | clean and cool | a light warm wash (`#ffe3b4`, about a third strength), candle glow |
| Time cards | black, white letters | loam brown `#2b231f`, cream letters, a mushroom or two growing |
| Title and end card | rings, checker | big honey and cream words that pop in one by one; dark moss green end card |
| Music | synths, bass, wub | thumb piano, wooden flute, hand drum, soft hum |
| Comedy | mania, cosmic nonsense | giggles, politeness, being very moved by a carpet |

Keep each shift small. If a scene is an ordinary room before anything kicks in, draw it as in Erowid1Design with slightly warmer walls. A club scene can still have a wub.

## The voice
The one real voice belongs to something living, humble or overlooked: a river, a carpet, a houseplant, a beanbag, a spider with a suitcase, a cooking pot. It is gentle, dry and unhurried, and usually wiser than the people. It never lectures. Kokoro speed about 0.82 to 0.9.

## Drawing mushrooms
- Gold or tan cap, cream stem, a small blue bruise near the base. Never the red cap with white spots: that is a different, poisonous species.
- Two or three in a corner is plenty. They sprout with a small overshoot, then sway.

## Story rules
- Choose the funny, beautiful and strange parts. Leave out what is dark or private, such as suicidal feelings, medical details and sex.
- Near the start let what was taken and how much come up in talk, if the report gives it and it suits the scene. Never a list, never a recipe or a method.
- Keep one true, slightly tender beat about two thirds in, then undercut it with a small joke.
- End card: title, "Based on ... by ..., a report on Erowid", "Names and dialogue are invented", and one honest line of care from the report itself (a sitter, a warning about mixing).
- Under 3 minutes. No strobing: nothing full-screen flashes or jumps more than about twice a second.

## Making one
Work in the `erowid-vids` repo (github.com/bigbirdvc/erowid-vids) and follow its `CLAUDE.md`.

1. `bash kit/new.sh <dir> mush` copies the shared kit plus the mushroom parts.
2. Write `script.txt`, run `gen.py`, then write `scenes.js`, run `look.py` and look at a still of every line.
3. Write `audio.py` starting with `from mush import *`, and run it before filming.
4. Film, look at a contact sheet, then `kit/pub.py` with `"drug":"Magic Mushrooms"` in the details so the homepage label and dropdown are right.

`kit/mush.js` draws: `shroom` (one mushroom), `sprouts` (several growing on cue), `gills` (trip background), `mossF` (floor), `spores`, `thread`, `fern`, `drop` (title words), `glowM` (candle light), `endM` (end card), `br_` (the shared breath), `WARM` (the light).
`kit/mush.py` plays: `kal` (thumb piano), `flute`, `drum`, `tapd`, `shake`, `wood` (a whole tune in this style), `hum`, `grow` (sprouting), `twinkle`, `mtitle`, `mcard`, `birds`, `leaves`, `stream`, `laugh`.

## Mistakes to avoid
- Captions sit low in the middle. Keep the speaking creature's face above or beside them.
- Gill colours that match a character's clothes swallow them. Change the middle ring.
- Cream sound words vanish on cream gills. Use clay or honey.
- Do not reuse a film's characters for a different story unless Dan asks.
