# Erowid Vids
Style and workflow: `.claude/skills/erowid1design/SKILL.md`. Adding and remaking films: `README.md`.

- `index.html` and every `<film>/index.html` are generated. Edit `films.json`, `build.py` or `site.css`, then run `python3 build.py`.
- The repo and site (GitHub Pages, `main` root) are public. List a film only when Dan asks for it.
- For new films commit only the web copy (`watch.mp4`), not the full-quality master: files must stay under 100 MB and the site under 1 GB. `zeesersow/Zeesersow.mp4` is the one master kept here, because its old repo is being retired.
- Each film keeps its own copy of the engine. `nutmeg/film/engine.js` is the newest: it adds headphones, tears, a sick face, and hiding body parts one at a time. Its `scenes.js` has the flat, the lamp with spider legs, the bears, the bus and the wood. `dont-answer-the-door/film/engine.js` has lying in a chair, bare feet, shorts, stubble, sitting, held props, colour grading and thought bubbles (a 5th value on a line in `scenes.json`). Its `scenes.js` has the cat, the garden (day, glowing, dusk), the dancers and the talking door. `there-is-no-why` has the ducks, the lake and the walking street.
- Soft rule from Dan: near the start, say what was taken and how much, when the report gives it and it can come out in the story (someone asks, or people take it together). Never a stats screen or a plain list. Skip it if it doesn't fit. `nutmeg` is the example.
- Films stay under 3 minutes. One character gets a real voice; everyone else uses bubbles.
