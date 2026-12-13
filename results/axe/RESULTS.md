# Design QA vs axe-core on 40 real websites

**Question:** on real third-party pages, does Design QA find what the industry-standard checker
(axe-core 4.14.1 by Deque) finds, and are its extra findings real?

## Setup (decided before the held-out run)

- **Pages:** the 46 HTML5 UP templates from `github.com/zce/html5up` at commit `f32c95c` (real, popular, third-party
  sites; not written by us). One page per template (`index.html`) with its own CSS and JavaScript, offline.
- **Split (seed 16, `split.json`):** 6 templates for development, **40 held out**. Development found bugs; the 40 held-out
  pages were run once with the frozen v1.0.0 (`FREEZE_v1.0.0/SHA256SUMS` = `4e2200b9…`).
- **Both tools on the same page:** Chrome, 1280×800, after the same visitor-style scroll (so scroll-reveal animations run
  for both). Design QA = static scan of the source + browser mode. axe-core with tags `wcag2a, wcag2aa, wcag21a, wcag21aa,
  wcag22aa, best-practice`.
- **Matching element by element:** every start tag got a `data-dqid` number before either tool ran; findings are matched
  by (rule class, element). Compared classes are those both tools check: contrast, image alt, form labels, names of
  buttons/links, page language, page title, zoom, heading order, iframe title, target size, tabindex, aria-hidden on
  focusable, links in text, svg names, ARIA roles. Harness: `axe_compare.py`, `score_axe.py`.

## Result

| version | axe-core findings | Design QA also found | share |
|---|---:|---:|---:|
| **v1.0.0, frozen, held-out (blind)** | 694 | 668 | **96.3%** |
| v1.0.1, after fixing what the run exposed (not blind) | 694 | 688 | **99.1%** |

By class (v1.0.0 held-out): contrast 259 of 269, button/link names 326 of 337, page language 40 of 40, zoom 40 of 40,
heading order 1 of 1, target size 2 of 2, image alt 0 of 5.

**What v1.0.0 missed (26), and why**
- 10 × contrast of `<input type="submit|reset" value="…">` buttons: the text is in an attribute, not a text node. *Fixed in v1.0.1.*
- 13 × elements created by JavaScript after load (6 empty links cloned by a script, 2 menu toggles, 5 `<img src="">`):
  the static scan reads the source; browser mode did not check names yet. *Fixed in v1.0.1 for links; the 5 zero-size
  images are still missed.*
- 3 × links in a sidebar whose visibility a script sets at 1280px. *Fixed in v1.0.1 (browser mode checks names).*

## Design QA's extra findings (not axe-core violations) — are they real?

v1.0.1, held-out pages: 289 contrast, 55 names, 1 link-in-text.

| group | count | what it is | check |
|---|---:|---|---|
| contrast that **axe-core marked "needs review"** (it can't compute text on images/gradients) | 272 | Design QA measured the pixels behind the text (10th percentile) | second, independent method (median background pixel): **247 also fail (91%)**, 17 borderline (within 0.2 of the limit), 8 clearly pass (3%, possible false alarms) |
| contrast axe-core neither reported nor marked | 17 | 8 visible, 9 in closed panels / off-canvas menus | the 8 visible ones also fail with the median method; the 9 can't be screenshotted until opened |
| names of links/buttons | 55 | 41 inside content that is hidden at load (closed panels, galleries a script rebuilds) — axe-core skips hidden content; 14 gallery image links whose `href` a lightbox script removes at load (no name, and then mouse-only) | real once the panel is opened; judgement for the 14 |
| link in text | 1 | judgement | — |

**Eye check of a random sample (v1.0.0, 12 "needs review" cases):** 8 clearly right, 2 borderline, 2 false alarms. Both
false alarms came from one bug (text of a child link was not hidden while sampling the background); two more bugs were
found the same way (colour transitions caught mid-fade; positions read after scrolling). All three are fixed in v1.0.1;
after the fix a second sample of 16 had 15 real failures and the 16th no longer reported.

## What this does **not** show

- Findings only Design QA makes (focus indicator removed, click handlers without keyboard, sideways scrolling on mobile,
  design-system drift, fixes) are not compared here: axe-core does not check them. See the blind agent test.
- Rules axe-core checks that Design QA does not (landmarks, list structure, ARIA attribute values, and more) are
  outside the comparison. Use both: Design QA is a reviewer + fixer, not a replacement for a full audit.
- 40 sites from one template author share CSS habits; results on other code may differ.
