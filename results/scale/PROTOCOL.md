# Scale test: real, large pages (pre-registered before the arms ran)

Why: the small blind test showed a careful agent can read 10 small projects as well as the skill. Real pages are bigger.
This test asks whether the skill helps when the CSS is ~11,000 lines.

1. **Skill frozen:** v1.0.2 (`FREEZE_v1.0.2/SHA256SUMS` = `06f24906…`), frozen before these pages were chosen or opened.
2. **Pages:** 4 StartBootstrap templates (MIT) picked at random with seed 1313 from 10 on npm (`pick.txt`):
   coming-soon 6.0.7, grayscale 7.0.6, new-age 6.0.7, resume 7.0.6 (`npm pack startbootstrap-<name>`, the `dist/` folder).
   Never seen before by the skill or its author. Offline (web fonts/CDN icons don't load; same for every arm).
3. **Reference (truth) = axe-core 4.14.1 violations** in the shared classes (contrast, names of buttons/links, form labels,
   image alt, heading order, page language, zoom), after a visitor scroll, element line in the original `index.html`
   (`make_ref.py`). 32 items; sealed (`REFERENCE_HASH.txt` = `d0f24c9b…`). axe-core is third-party, so neither arm shapes the truth.
4. **Arms (same instructions, separate copies):** S = agent with the frozen skill; B = equally capable agent without it.
   Both may use Python, Node, Chrome, Playwright and write their own scripts, but **neither may install or run a ready-made
   accessibility checker** (axe-core, pa11y, Lighthouse, WAVE, HTML_CodeSniffer, IBM Equal Access), because the reference is axe-core.
   Each writes `findings.json` per site, one entry per failing element (line in `index.html`).
5. **Score (`score_scale.py`, written now):** a reference item is found when an arm reports the same class within ±2 lines.
   Recall over the 32 items per arm. Findings outside the reference are counted and judged afterwards (many are expected to be
   real problems axe-core does not check, e.g. missing focus indicators); they are not counted as errors automatically.
6. One run per arm, no changes afterwards.
