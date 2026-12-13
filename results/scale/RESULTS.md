# Scale test: 4 real StartBootstrap sites (~11,000 lines of CSS each)

Protocol: `PROTOCOL.md` (committed before the arms ran). Skill frozen at v1.0.2. Reference = axe-core 4.14.1 violations
(32 items), sealed (`d0f24c9b…`, checked again before scoring). Neither arm could use a third-party checker.

## Result (one run per arm)

| | agent **with** the skill (S) | agent **without** the skill (B) |
|---|---|---|
| axe-core violations found, pre-registered scoring | **32 / 32** | **22 / 32** |
| axe-core violations found, counting what was actually reported | **32 / 32** | **32 / 32** |
| contrast | 19/19 | 19/19 |
| names of links/buttons | 10/10 | 10/10 reported as "link-purpose" (scored 0/10 by the pre-registered type rule) |
| heading order | 3/3 | 3/3 |
| all findings | 57 | 62 |
| time / tool calls | 9.5 min / 36 | 7.0 min / 32 |

**Honest reading:** the agent without the skill found the same problems. Its 10 "misses" are empty social-icon links that
it reported under "link-purpose" (WCAG 2.4.4) instead of "control-name" (4.1.2); an empty link fails both, and the type
list had no definitions, so this is a labelling difference, not a missed problem.

Beyond the reference the two arms were nearly identical: 26 contrast failures each (axe-core reports 19, and marks more as
"needs review"), 11 placeholder `alt="..."` images each, 3 heading jumps each, the same autoplaying videos and the same
narrow-screen heading. B reported more missing focus indicators (8 vs 3); S was slower (it re-measured every skill result
with its own scripts).

## What the three tests say together

- **Against axe-core on 40 real sites:** the skill finds 96.3% (frozen v1.0.0, held-out) to 99.1% (v1.0.2) of what axe-core
  finds, and measures contrast on images/gradients where axe-core only says "needs review" (91% confirmed by a second method).
- **Against a careful agent with no skill (two blind tests):** no difference in what was found. A strong agent that writes its
  own Playwright scripts reaches the same results; the skill packages that method so the same checks run the same way every
  time, with fixes in the report, but it did not find more and it was not faster.
