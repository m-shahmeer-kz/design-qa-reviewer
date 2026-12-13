# Design QA report — file:///tmp/ex/pricing-page/index.html

**1 errors** (fail WCAG 2.2 AA) · **0 warnings** · **0 design-system drift** · **0 taste notes**

Design system: measured in the browser
Checked: 25 text elements (25 contrast measured, 0 need the browser), 3 buttons/links, 0 form fields, 0 images; 0 colours, 0 font sizes, 0 spacing values.

## Errors — must fix (WCAG 2.2 AA) (1)

1. **A11Y-CONTRAST** `body > main.pricing > div.plans > article.plan-card.featured:nth-of-type(2) > span.badge` — WCAG 1.4.3 Contrast (Minimum) (AA) _(browser)_
   Text contrast 2.15:1 is below 4.5:1 (normal text, 12px/600; computed styles).
   Element: `<span> Most popular`
   **Fix:** text colour #ffffff → #444444 (4.54:1 on #f59e0b)


_Automatic checks cannot judge everything (meaning of alt text, reading order, captions, error messages). See references/manual-checklist.md for the 10-minute manual pass._