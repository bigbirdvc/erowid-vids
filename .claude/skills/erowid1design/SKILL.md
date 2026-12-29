---
name: erowid1design
description: Dan's Erowid1Design animation style (from the Zeesersow film). Use for animated sitcom-style cartoon videos with thick ink outlines, bendy arms, big eyes, pop-in speech bubbles and hard cuts.
---

# Erowid1Design

A code-drawn cartoon sitcom: puppets on a 1280x720 canvas, filmed to 1080p MP4 at 30 fps, with a synthesised soundtrack. Look at `assets/style-preview.jpg` first.

## The look
- **Line:** ink `#1d1630`, 6 px outline on everything, round caps and joins. Flat fills, no gradients, no shading. Soft 25% ink ellipse as a floor shadow.
- **Characters:** egg-shaped head about a third of body height, big white oval eyes with small pupils, short floating brows, bendy one-curve arms, round hands, bean torso. Each has one signature colour and one silhouette feature (hoodie, robe and moustache, backwards cap, bed hair and glasses).
- **Everyday palette:** teal wall `#3a9c95` / `#348c87`, wood `#d98f4e`, cream `#f3e6d2`, coral `#f26b4e`, yellow `#ffc23d`, purple `#7d5bd0`.
- **Weird palette:** rainbow wobble rings `#ff4f8b #ff9a3d #ffe14d #34d1a6 #3f7bff #8f45e6` over a moving black-and-white checker floor. The characters stay in their normal colours, so they always read against it.
- **Lettering:** Lilita One only. White bubbles with ink outline; yellow for shouting; pink for uncanny lines.

## The storytelling
- Short scenes that hard cut. No dissolves and no bridging scenes. Jump time with a black card ("TWO HOURS LATER", about 1.3 s) and a bass lick.
- Deadpan dialogue: 2 to 7 words a bubble. Let a silence run 1 to 1.5 s after a big event before anyone speaks.
- Shot pattern: wide to establish, close-up (zoom 1.5 to 1.8) for a punchline, back to wide. Every shot drifts slightly.
- Near the start, let the substance and amount come out in dialogue if the report gives them and it suits the scene. Never as a list or stats screen.
- Plant props early and pay them off (the lamp and the cap).
- Everyone speaks in bubbles with a babble sound. Only a god-like character gets a real voice, with yellow captions and no bubble.
- Comic sound words (GULP!, CRASH!) for big hits only, placed clear of faces.
- Music stops dead on the turn of a scene.

## Files
- `assets/engine.js`: cast (`CAST`), puppet rig, `act()` (a character for one frame), `person()`, `bones()`, `skull()`, sets (`dorm`, `rings`, `checker`, `door`, `lamp`), `bubble()`, `word()`, `caption()`.
- `example/scenes.json`: scene order, lengths and every line as `[start, end, who, text]`. Picture and sound both read it.
- `example/scenes.js`: the whole Zeesersow film. Each scene has `cam(t)`, `draw(t)` returning head positions for the bubbles, and optional `over(t)` for sound words.
- `example/audio.py`: soundtrack, plus `env.json` (mouth movement for the voiced character).
- `example/voice.py`: the god voice, using Kokoro.
- `assets/render.py`, `assets/join.sh`: filming and joining.

## Making a new film
In the erowid-vids repo, use its `kit/` folder and `CLAUDE.md` instead of steps 1 to 4 and 7 to 8. The steps below work anywhere.

1. Copy `assets/*` and `example/*` into one working folder. Read `scenes.js` before writing new scenes.
2. Write `scenes.json` first and total the lengths. Allow a bubble at least 0.9 s, plus about 0.05 s per character.
3. Rewrite `scenes.js`. Add characters in `CAST`; add new sets as functions. Keep the `T0`, `card` and `frame` code at the end of the file.
4. If there is a voice: `pip install kokoro-onnx soundfile`, download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the kokoro-onnx GitHub releases (`model-files-v1.0`), and run `voice.py`. Invented words need phonemes, not spelling. Check each clip fits its slot.
5. Edit `audio.py` to match and run it. It must run before filming, because mouths use `env.json`.
6. `python3 render.py stills four:4.7,9.7 god:8.5` makes `sheet.jpg`. Look at every scene this way before filming.
7. `python3 render.py film <scene ids>` writes one clip per scene to `clips/`. Split the scenes over two processes. Expect roughly 0.1 s a frame.
8. Write `list.txt` (`file 'clips/<id>.mp4'` in order), then `bash join.sh out.mp4`. To change one scene, film that clip again and rejoin.

## Mistakes to avoid
- Tight shots crop the sides, so check the speaker's head and bubble are both in frame.
- Keep characters off yellow skin and away from existing cartoon casts. They should look like their own show.
- White stroke on small lettering clogs it; the engine skips it under 60 px.
- Do not reuse the Zeesersow characters or plot for a different story unless Dan asks.

Needs Python with Playwright (Chromium), numpy, scipy and soundfile, plus ffmpeg.
