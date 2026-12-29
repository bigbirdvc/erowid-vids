# Erowid Vids
Style and workflow: `.claude/skills/erowid1design/SKILL.md`. Adding and remaking films: `README.md`.

- `index.html` and every `<film>/index.html` are generated. Edit `films.json`, `build.py` or `site.css`, then run `python3 build.py`.
- The repo and site (GitHub Pages, `main` root) are public. List a film only when Dan asks for it.
- For new films commit only the web copy (`watch.mp4`), not the full-quality master: files must stay under 100 MB and the site under 1 GB. `zeesersow/Zeesersow.mp4` is the one master kept here, because its old repo is being retired.
- Each film keeps its own copy of the engine. `pink-snow/film/engine.js` is the newest: sitting, held props, hats and colour grading.
- Films stay under 3 minutes. One character gets a real voice; everyone else uses bubbles.
