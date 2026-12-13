# Design QA / accessibility review: summary

There are 47 findings across 10 cases. Errors are WCAG 2.2 AA failures. Warnings are design-token problems, plus a few accessibility issues that are real but less clear-cut. Each case has its own `findings.json`, written before any file was changed, so the line numbers match the original files. All fixes have been applied.

| Case | Findings | Fixed |
|---|---|---|
| case01 (React/Tailwind) | 4: arbitrary badge colour `bg-[#6b5b95]`; gray-400 footnote at 2.54:1; dashboard `<img>` with no alt; "Read more" links repeated with no context (warning) | badge changed to indigo-600; text changed to gray-500; alt added; `sr-only` "about {feature}" added |
| case02 (HTML/CSS) | 5: viewport blocks zoom; h1 jumps to h3; `padding: 22px`; white text on amber badge at 2.15:1; `font-size: 15px` | viewport fixed; plan names changed to h2 (selector updated); `--space-5`; badge text changed to `--color-text`; `--font-sm` |
| case03 (React/Tailwind) | 4: email field with no label; password field `focus:outline-none` with no replacement; country select with no label; white on emerald-500 at 2.54:1 | real `<label htmlFor>` and ids added; same focus classes as the other inputs; button changed to emerald-700/800 |
| case04 (HTML/CSS + tokens) | 4: no `lang`; revenue card is a mouse-only clickable div; `--color-subtle` labels at 2.26:1; hard-coded `#c2410c` | `lang="en"`; same role/tabindex/key handler as the customers card; labels changed to `--color-muted`; `--color-danger` |
| case05 (Vue) | 5: `<li @click>` tabs (keyboard); unlabelled display-name input; unnamed revoke icon button; `aria-hidden` danger zone that contains a focusable button; `13px` | buttons inside the tabs with `aria-current`; label and id; dynamic `aria-label`; `aria-hidden` removed; `--font-size-sm` (the hard-coded `14px` was also changed to its token) |
| case06 (Svelte) | 4: product image with no alt; unnamed wishlist button; ambiguous "More" link (warning); `--color-sale` #f87171 at 2.77:1 | `alt={product.name}`; `aria-label` + `aria-pressed`; `sr-only` context; `--color-sale` changed to #dc2626 (4.83:1) in theme.css |
| case07 (React/Tailwind) | 5: `aria-hidden` banner that contains a Dismiss button; indigo-300 on indigo-600 at 3.15:1; `px-[13px]`; unnamed hamburger button; mobile links `focus:outline-none` with no replacement | `aria-hidden` removed; text changed to indigo-100; `px-3`; `aria-label`/`aria-expanded`/`aria-controls` (plus an id on MobileMenu); `focus-visible` ring |
| case08 (HTML) | 6: `.overlay {display:grid}` overrides `[hidden]`, so the dialog always shows and blocks the page; `--color-faint` hint at 2.52:1; `.modal-close:focus` outline removed; dialog has no Escape, focus trap or focus return (warning); unnamed close button; `tabindex="2"` | `.overlay[hidden]{display:none}`; `--color-muted`; `:focus-visible` outline; Escape, Tab trap and focus restore added; `aria-label`; tabindex removed |
| case09 (HTML/CSS) | 5: h1 jumps to h3; "click here" (warning); chart with no alt; `--color-meta` byline at 2.5:1; hard-coded `#6c5ce7` | h2; descriptive link text; alt added; `--color-meta` changed to #5b6470 (5.75:1); `var(--color-link)` |
| case10 (React/Tailwind + tokens) | 5: gray-400 helper text; unlabelled CVC field; `<span onClick>` Apply; `bg-[#6c4ab6]` not in the tokens; `text-[15px]` | gray-600 (`text-muted`); sr-only label and id; `<button type="button">`; blue-600/700 (primary/primary-hover); `text-sm` |

## Checks
- In case08, Chrome/Playwright confirmed that the page is clickable after the fix, that Tab wraps inside the dialog, and that Escape closes it and returns focus to the button that opened it. The other HTML pages were not re-run in a browser.
- All contrast ratios were computed with the WCAG relative-luminance formula.

## Uncertain points and deliberate omissions
- **"Read more" (case01), "More" (case06) and "click here" (case09) are marked as warnings.** Strictly, each one has programmatic context (the heading before it, or the paragraph it sits in), so it may pass SC 2.4.4 and only fail 2.4.9 (AAA). I reported them because screen-reader link lists cannot tell them apart.
- **Not reported:**
  - The case09 dek (#7c8590 on #fafafa) is 3.58:1, but it is 24px text, so the large-text threshold of 3:1 applies.
  - Indigo-500 hover states with white text are 4.47:1, but only on hover.
  - Some hard-coded values equal a token but are written as raw values:
    - case05 `14px`
    - case06 `gap: 24px`
    - case09 `margin-bottom: 32px`
    - case10 `text-[#2563eb]`
  - Border radii (no radius tokens exist).
  - `<h3>` inside `<dt>` in case01 (invalid HTML, but not a WCAG 2.2 failure).
  - The case03 password hint is not linked with `aria-describedby`.
- **Choices to review:**
  - Card 1 in case04 now copies card 2's `role="button"` pattern for consistency. A stretched link inside the heading would keep the h2 semantics better.
  - In case05, the danger zone no longer has `aria-hidden`. `.collapsed` has no styles, so the section is visible; if it is meant to collapse, it needs real hiding (`v-show`).
  - The case09 chart alt text describes a downward trend implied by the article. Check it against the actual chart.
  - In case02 the badge keeps its amber fill and switches to dark text, rather than darkening the brand accent.
