# openhouse at home

Prototype marketing site — a catalogue of at-home, one-to-one, play-based courses (ages 5–8 & 8–12).

- `index.html` — the deployable site (self-contained: fonts + photos embedded as base64). This is what Vercel serves.
- `build_site.py` — generator. Rebuild with `python3 build_site.py` (reads `photos/`).
- `photos/` — source images used by the build.

## Deploy
Vercel serves `index.html` at the repo root — no build step needed. Connect this repo to a Vercel project (root directory = repo root, framework = "Other").
