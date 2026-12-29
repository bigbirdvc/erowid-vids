# Erowid Vids
Style and workflow: `.claude/skills/erowid1design/SKILL.md`. Adding and remaking films: `README.md`.

- `index.html` and every `<film>/index.html` are generated. Edit `films.json`, `build.py` or `site.css`, then run `python3 build.py`.
- The repo and site (GitHub Pages, `main` root) are public. List a film only when Dan asks for it.
- For new films commit only the web copy (`watch.mp4`), not the full-quality master: files must stay under 100 MB and the site under 1 GB. `zeesersow/Zeesersow.mp4` is the one master kept here, because its old repo is being retired.
- Start new films from `kit/`: `new.sh` makes a working folder, `gen.py` turns `script.txt` into timings and voice, `look.py` draws every line, `film.sh` films, `pub.py` makes the web copy, lists it, commits and pushes. `new.sh`, `film.sh` and `pub.py` have this machine's paths at the top (`/home/claude/f`, `/home/claude/erowid-vids`), so check those first.
- Each film keeps its own copy of the kit. Fix a shared problem in `kit/`, not only in one film.
- Whatever a scene changes in `CAST` is undone before each frame. Anything else a scene changes needs undoing in `RESET`.
- No strobing: nothing full-screen may flash or jump more than about twice a second. Turn or drift it instead.
- Look at stills of every line before filming, then a contact sheet of the finished film.
- Things to reuse, by film. `nutmeg` has headphones, tears, a sick face, and hiding body parts one at a time. Its `scenes.js` has the flat, the lamp with spider legs, the bears, the bus and the wood. `dont-answer-the-door` has lying in a chair, bare feet, shorts, stubble, sitting, held props, colour grading and thought bubbles (a 5th value on a line in `scenes.json`). Its `scenes.js` has the cat, the garden (day, glowing, dusk), the dancers and the talking door. `there-is-no-why` has the ducks, the lake and the walking street.
- Newer films: `captain-acid-hat` (talking hat), `hurled-into-the-deep-end` (fern), `it-can-be-whatever-i-want-it-to-be` (talking poster, pen-on-white drawing), `cars-are-so-loud-and-unfortunate` (toad, cars), `galaxy-quest` (galaxy, glow in the dark, creek), `state-your-emergency` (emergency phone, monkey), `skating-through-the-fractal-trees` (game show, skateboard, fractal trees), `probability-alteration` (robot cartoon, telly inside a telly), `you-and-you` (moon, garden, beach, sea).
- Soft rule from Dan: near the start, say what was taken and how much, when the report gives it and it can come out in the story (someone asks, or people take it together). Never a stats screen or a plain list. Skip it if it doesn't fit. `nutmeg` is the example.
- Films stay under 3 minutes. One character gets a real voice; everyone else uses bubbles.
