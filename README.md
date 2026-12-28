# 潮汐学苑 · Tide Academy / ClawHunt #8461
A bilingual offline learning-platform Visual Coding benchmark (hard). Original fictional brief, independent input assets and executable reference, deterministic binary rubric. 12 courses, 48 lessons, 60 questions, 3 categories.

## Run / 启动
Open `03-reference/index.html` in a modern Chromium browser or Edge; no install and no network required. For stable origin/localStorage during clean automated testing:
```sh
python -m http.server 8765 --bind 127.0.0.1
# open http://127.0.0.1:8765/03-reference/
node --test tests/core.test.cjs
```
The local URL is only a reproduction method, not the delivery location. Browser persistence may vary for file:// URLs; the local HTTP method is preferred for repeatability. No runtime dependencies, no accounts, no real payment. Course data and reference script are generated from the independent input JSON.

## Structure
- `01-brief/commission.md` : original bilingual synthetic requirements
- `02-input/` : design tokens, wide/narrow SVG mockups, synthetic curriculum JSON and original authoring script
- `03-reference/` : runnable HTML/CSS/JS reference
- `04-rubric/acceptance.md` : binary visual, functional and quantitative acceptance
- `tests/` : repeatable tests
- `evidence/` : real executed evidence (see reports)
- `RIGHTS.md` : rights & provenance

This complete reference is a fictional local learning website, not a live accredited educational provider. Browser persistence is local only; switching browsers does not sync data. All learning records can be reset explicitly.
