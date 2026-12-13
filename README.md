# Design QA & Accessibility Reviewer

**Design QA for the interfaces your AI builds.** A paid AI-agent skill (Claude Code, Codex, Cursor, Gemini CLI) that reviews a website
or app the way a product designer and an accessibility specialist would: **WCAG 2.2 AA** checks in the code and in the real browser,
**design-system drift** against your own tokens, and an exact **file:line fix** for every problem, which the agent applies and re-checks.
Works on HTML, CSS, React/JSX/TSX, Vue, Svelte and Tailwind.

**[Get it on Agensi ($12)](https://www.agensi.io/skills/design-qa-accessibility-reviewer-for-ai-built-uis)** · **[Results page](https://m-shahmeer-kz.github.io/design-qa-reviewer/)**

This repository is the public showcase: true results, all three tests with their data, and example reports. The skill itself is sold on Agensi.

## What it checks

- **Contrast:** text against its real background (Tailwind and CSS, responsive and state classes, CSS variables); in the browser also text
  on photos and gradients, measured from the pixels; the fix is the closest passing colour in the same hue
- **Names and labels:** image alt text, form labels (placeholder-only too), icon-only buttons and links, iframes, SVGs
- **Keyboard and focus:** click handlers on divs/spans, links without href, removed focus outlines, a real Tab pass that checks every stop
  has a visible focus indicator, positive tabindex, aria-hidden on focusable content, "hidden" dialogs that CSS actually shows
- **Page:** language, title, zoom not blocked, heading order, 24×24px targets (with WCAG's spacing exception), no sideways scrolling at 390px
- **Design system:** colours, spacing, font sizes, fonts and radii off your tokens (tokens.json, CSS variables or the Tailwind theme),
  near-duplicate values, too many sizes/radii/shadows
- **Designer's review:** hierarchy, spacing rhythm, type scale, colour use and the "generic AI look" (purple gradients, emoji icons,
  card soup), always labelled as suggestions

## True results

| Test | Result |
|---|---|
| vs axe-core (Deque) on 40 real HTML5 UP websites, element by element, frozen v1.0.0, sites held out | **668 / 694** of axe-core's findings (**96.3%**) |
| same 40 sites, v1.0.2 (improved using that run, so not blind) | **689 / 695** (**99.1%**) |
| contrast on photos/gradients where axe-core only says "needs review" (272 cases) | **247** confirmed failing by a second, independent method, 17 borderline, **8** clearly pass (possible false alarms) |
| blind test, 10 projects written by a separate agent (45 planted problems, 29 decoys), frozen v1.0.1 | agent + skill **45/45**, 4 false alarms · agent alone **45/45**, 0 false alarms |
| blind test, 4 large StartBootstrap sites (~11,000 lines of CSS), axe-core's 32 violations sealed, frozen v1.0.2 | agent + skill **32/32** · agent alone **32/32** (10 filed under another type) |

**Honest notes.** A careful agent that reads everything and writes its own Playwright scripts found the same problems as the agent with
the skill in both blind tests (and was a little faster on the large sites). The skill did not find more; it packages that method so the
same checks run the same way every time, with browser measurements, design-system drift and fixes in one report. The skill's 4 false
alarms were all "a value typed by hand that equals a token" (now a tidy-up note), and the agent alone caught a "hidden" dialog that CSS
shows (now rule `A11Y-HIDDEN-OVERRIDDEN`); both changes are in v1.0.2, measured after the labels were opened, so not blind.
An eye check of v1.0.0's pixel measurements found 2 false alarms in 12 from 3 bugs, fixed in v1.0.1.
Details: [`results/axe/RESULTS.md`](results/axe/RESULTS.md), [`results/blind/RESULTS.md`](results/blind/RESULTS.md),
[`results/scale/RESULTS.md`](results/scale/RESULTS.md).

## Folders

- `results/axe/` - the axe-core comparison: split (seed 16), harness, scoring, raw results of every version, the second-method check
- `results/blind/` - protocol and scorer (committed before the runs), the 10 cases, sealed labels, both agents' answers, score
- `results/scale/` - pages picked by seed, axe-core reference (sealed), both agents' answers, score
- `results/freeze/` - hashes of every frozen version
- `examples/` - a real report: code scan and browser scan of a pricing page
- `docs/` - the results page (built from `results/` by `docs/build.py`)

Made by [Muhammad Shahmeer](https://m-shahmeer-kz.github.io/) · UI/UX designer and AI engineer · Data Science MSc, University of Naples Federico II.
Test sites belong to their authors: HTML5 UP (CC BY 3.0, `github.com/zce/html5up` at `f32c95c`), StartBootstrap (MIT, npm versions in
`results/scale/PROTOCOL.md`); they are referenced, not copied. © 2026, all rights reserved.
