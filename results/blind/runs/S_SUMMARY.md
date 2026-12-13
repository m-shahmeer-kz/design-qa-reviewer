# Design QA summary: case01 to case10

How I worked: I followed `skill-design-qa/SKILL.md`. I ran a static scan of every case (`designqa.py scan`, with `--tokens` for case04 and case10) and a browser render of the HTML cases (02, 04, 08, 09). Then I read each file by hand to confirm or drop each scanner finding and to add the ones it missed. I wrote `findings.json` before editing anything, so line numbers refer to the original files. After fixing, I scanned and rendered again.

Line convention: each finding is reported once. Where one CSS rule or token causes it, it sits at the CSS declaration. Otherwise it sits at the element's opening tag or at the line holding the offending Tailwind class.

## Findings and fixes per case

### case01 (React + Tailwind): 4 findings
- Hero.jsx:37 contrast: text-gray-400 at 12px measures 2.54:1. Fixed with text-gray-500 (4.83:1).
- Hero.jsx:42 img-alt: the dashboard screenshot had no alt. Added alt text, with a TODO to check it against the real image.
- Features.jsx:47 link-purpose (warning): three identical "Read more" links. Added an sr-only span with the feature name to each.
- Hero.jsx:15 color-token (warning): bg-[#6b5b95] is off the palette. Changed to bg-indigo-600 (6.29:1).

### case02 (HTML/CSS): 5 findings
- index.html:5 zoom: maximum-scale=1, user-scalable=no blocked zooming. Removed.
- styles.css:93 contrast: white badge text on amber #f59e0b measures 2.15:1. Text is now var(--color-text) (8.26:1); the amber background is kept.
- index.html:19 heading-order (warning): the headings jumped from h1 to h3. Plan names are now h2, and the CSS selector is updated to match.
- styles.css:71 spacing-token: 22px. Now var(--space-5).
- styles.css:106 type-token: 15px. Now var(--font-sm).

### case03 (React TSX): 4 findings
- :59 form-label: the email field was labelled by a <p>. It is now a <label htmlFor="email"> with id="email".
- :79 focus-visible: the password field had focus:outline-none and no replacement. It now uses the same focus classes as the other inputs.
- :94 form-label: the country select was labelled by a <span>. It is now a <label htmlFor="country"> with an id on the select.
- :119 contrast: emerald-500 button measured 2.54:1. Now emerald-700 with an emerald-800 hover (5.48:1).

### case04 (HTML/CSS + tokens.json): 4 findings
- index.html:2 html-lang: added lang="en".
- index.html:25 keyboard: the MRR card had onclick only. It now uses role="button", tabindex="0" and an Enter/Space handler, the same pattern as the customers card.
- styles.css:96 contrast: card labels used --color-subtle (2.26:1). They now use --color-muted.
- styles.css:118 color-token: raw #c2410c. Now var(--color-danger).
- Extra fix, not in findings: .card {cursor:pointer} made the two non-clickable cards look clickable. The pointer and hover styles now apply only to .card[role="button"].

### case05 (Vue): 6 findings
- :29 keyboard: the tabs were <li @click>. Each is now a <button> with aria-current, and the CSS is moved onto the buttons.
- :43 form-label: "Display name" was a <span>. It is now a <label for> with an id on the input.
- :63 control-name: the icon-only revoke button had no name. Added :aria-label="Sign out <device>" and aria-hidden on the svg.
- :77 aria-hidden-focus: the danger section was aria-hidden="true" but visible, and it contains a button. Removed the attribute.
- :132 type-token: 13px. :120 type-token (warning): 14px hard-coded instead of the token. Both now use var(--font-size-sm).

### case06 (Svelte): 5 findings
- ProductCard:14 img-alt: added alt={product.name}.
- ProductCard:15 control-name: the heart button had no name. Added an aria-label with the product name, aria-pressed={saved}, and aria-hidden on the svg.
- ProductCard:111 contrast: --color-sale #f87171 measured 2.77:1. Changed the token in theme.css to #dc2626 (4.83:1). This is the only place it is used.
- ProductCard:47 link-purpose (warning): "More". Added an sr-only span with the product name.
- ProductList:93 spacing-token (warning): hard-coded 24px. Now var(--space-6).

### case07 (React TSX): 5 findings
- Navbar:19 aria-hidden-focus: the banner was aria-hidden but contains a Dismiss button. Removed the attribute.
- Navbar:52 contrast: indigo-300 on indigo-600 measured 3.15:1. Now text-indigo-100.
- Navbar:83 control-name: the hamburger button had no name. Added an aria-label, aria-expanded, and aria-hidden on the icons.
- MobileMenu:19 focus-visible: focus:outline-none had no replacement. Added focus-visible:ring-2 ring-white.
- Navbar:78 spacing-token: px-[13px]. Now px-3.

### case08 (HTML): 4 findings
- :64 contrast: the modal hint used --color-faint #a3a3a3 (2.52:1). Now --color-muted.
- :77 focus-visible: .modal-close:focus {outline:none}. Replaced with a :focus-visible outline.
- :117 control-name: the close button had no name. Added aria-label="Close" and an aria-hidden svg.
- :130 tabindex: tabindex="2" broke the focus order. Removed.

### case09 (HTML/CSS): 6 findings
- styles.css:79 contrast: byline --color-meta #9aa1ab on #fafafa measured 2.50:1. Changed the token to #6d747d (4.53:1).
- index.html:46 img-alt: the chart had no alt. Added a summary alt plus a TODO comment for the author to confirm the numbers.
- index.html:32 heading-order (warning): an h3 followed the h1 directly. Changed to h2.
- index.html:42 link-purpose (warning): "click here". Rewrote the link as "infrastructure inventory template".
- styles.css:121 color-token: #6c5ce7. Now var(--color-link).
- styles.css:76 spacing-token (warning): 32px. Now var(--space-6).

### case10 (React TSX + tokens.json): 6 findings
- :30 contrast: gray-400 hint measured 2.54:1. Now gray-600, which is the text-muted token.
- :50 form-label: the CVC field had a placeholder only. Added an sr-only label and an id.
- :65 keyboard: the "Apply" control was a <span onClick>. It is now a <button type="button">.
- :76 color-token: bg-[#6c4ab6]. Now bg-blue-600 (primary) with a blue-700 hover (primary-hover).
- :110 type-token: text-[15px]. Now text-sm.
- :116 color-token (warning): hard-coded text-[#2563eb]. Now text-blue-600.

## Re-check
- Static scan after the fixes: no errors in 8 of the 10 cases. The ones left over are tool limitations, not real problems:
  - case05 still shows a control-name error on the revoke button. The name is set with a Vue binding (:aria-label), which the static scan cannot read.
  - case07 still shows contrast errors on MobileMenu and nav lines. Those were false from the start: the white text sits on the parent bg-indigo-600 (6.29:1), and the scanner resolved the background as white or as the bare <nav>.
- Browser render after the fixes: 0 errors in cases 02, 04, 08 and 09.

## Scanner findings I dropped
- case04: the scanner flagged cards 3 and 4 as clickable but not keyboard-reachable. They have no handler at all, so this is only the misleading cursor, which I fixed but did not report.
- case07: the MobileMenu and Navbar:31 contrast findings, for the background reason given above.
- case02 styles.css:125, button radius 8px against --radius 12px: left alone. There is only one radius token, and a smaller radius for buttons inside cards looks intentional.

## Things I was unsure about
- Which line to cite for shared tokens. For case04, case06 and case09, I cited the CSS line that uses the failing colour rather than every element. For case06 the fix itself went into theme.css:6.
- Hard-coded values that match a token. These are case05 font-size 14px, case06 gap 24px, case09 margin 32px and case10 #2563eb. I reported them as warnings because they skip the token, though their values are already on the scale.
- Link purpose. case01 "Read more", case06 "More" and case09 "click here" might pass WCAG 2.4.4 through their surrounding context, so they are warnings only.
- Alt text in case01 and case09 was written without seeing the images. Both carry TODOs to confirm.
- case08 dialog behaviour. It does not return focus or close on Escape. I did not report or change this: it is not a clear AA failure, and the user would need to decide.
