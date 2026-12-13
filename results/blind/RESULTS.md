# Blind test: 10 small projects, agent with the skill vs agent without

Protocol: `PROTOCOL.md` (committed before the arms finished). Cases written by a separate agent that never saw the skill.
Labels sealed before the runs: sha256 `176ca2aa…` (checked again before scoring). Skill frozen at v1.0.1.

## Result (frozen v1.0.1, one run per arm)

| | agent **with** the skill (S) | agent **without** the skill (B) |
|---|---|---|
| planted problems found | **45 / 45** | **45 / 45** |
| false alarms on the 29 decoys | **4** | **0** |
| findings reported | 49 | 47 |
| findings not in the key | 0 | 2 (both real, see below) |
| time / tool calls | 4.1 min / 17 | 4.0 min / 12 |

Per type, both arms found every planted item: contrast 9/9, colour tokens 4/4, form labels 4/4, button/link names 4/4,
image alt 3/3, link purpose 3/3, type scale 3/3, focus visible 3/3, keyboard 3/3, heading order 2/2, spacing 2/2,
aria-hidden on focusable 2/2, zoom 1/1, page language 1/1, positive tabindex 1/1.

**Honest reading:** on 10 small projects (≤160 lines per file) a careful agent reads everything and does as well as with the skill.
The skill did not add detections here.

- **S's 4 false alarms were all one kind:** a value typed by hand that equals a token exactly (`24px` = `--space-6`,
  `14px` = `--font-size-sm`, `#2563eb` = the primary token). The skill (v1.0.1) reported these as design drift; the key counts
  them as correct code.
- **B found a serious bug S missed:** in case08 a CSS rule (`display: grid`) overrides the `hidden` attribute, so the "hidden"
  dialog is shown on load and blocks the page. B also noted the dialog has no Escape / focus return.

## What changed afterwards (v1.0.2 — NOT blind, the key was open)

- New rule `A11Y-HIDDEN-OVERRIDDEN` (hidden attribute beaten by CSS display).
- Raw values equal to a token are now a "tidy-up" note, not drift.
- Contrast is reported once at its cause (the CSS declaration or the class line), with the affected elements listed.
- Responsive Tailwind variants (`md:flex` over `hidden`), state-switching classes (`active ? 'text-white' : 'text-indigo-300'`),
  JSX inside `{…}`, Svelte `{…}` attributes, Vue `:aria-label`, component files without their own background.

Scanner alone on the same cases after these changes (not blind): 45/45 planted, 0 decoys hit, 0 other findings
(`v102_scanner_after_unsealing.txt`). On the 40 real sites v1.0.2 still matches 99.1% of axe-core (no regression).
