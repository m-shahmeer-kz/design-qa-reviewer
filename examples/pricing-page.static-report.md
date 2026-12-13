# Design QA report — pricing-page

**2 errors** (fail WCAG 2.2 AA) · **1 warnings** · **3 design-system drift** · **0 taste notes**

Design system: CSS custom properties in :root (styles.css)
Checked: 25 text elements (25 contrast measured, 0 need the browser), 3 buttons/links, 0 form fields, 0 images; 1 colours, 1 font sizes, 2 spacing values.

## Errors — must fix (WCAG 2.2 AA) (2)

1. **A11Y-ZOOM-DISABLED** `index.html:5` — WCAG 1.4.4 Resize Text (AA)
   The viewport blocks pinch-zoom (user-scalable=no / maximum-scale<2).
   Element: `<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-`
   **Fix:** index.html:5: <meta name="viewport" content="width=device-width, initial-scale=1">

2. **A11Y-CONTRAST** `styles.css:93` — WCAG 1.4.3 Contrast (Minimum) (AA)
   Text contrast 2.15:1 is below 4.5:1 (normal text, 12px/600).
   Element: `<span class="badge">Most popular`
   **Fix:** styles.css:93 (rule `.badge`): color #ffffff → #444444 (4.54:1 on #f59e0b, same hue, closest passing shade)

## Warnings — check and fix (1)

1. **A11Y-HEADING-ORDER** `index.html:19` — WCAG 1.3.1 Info and Relationships (A)
   Heading jumps from h1 to h3.
   Element: `<h3>Starter`
   **Fix:** index.html:19: use <h2> here and keep the look with a class (headings are for structure, classes for size)

## Design-system drift (3)

1. **DS-SPACING-OFF-SCALE** `styles.css:71`
   Spacing 22px is off the design system scale (used 1×).
   **Fix:** 22px → var(--space-5) at styles.css:71

2. **DS-TYPE-OFF-SCALE** `styles.css:106`
   Font size 15px is not on the type scale.
   **Fix:** font-size 15px → 14px (type scale) at styles.css:106

3. **DS-RADIUS-OFF-SYSTEM** `styles.css:125`
   Corner radius 8px is not a system radius.
   **Fix:** use 12px at styles.css:125


_Automatic checks cannot judge everything (meaning of alt text, reading order, captions, error messages). See references/manual-checklist.md for the 10-minute manual pass._