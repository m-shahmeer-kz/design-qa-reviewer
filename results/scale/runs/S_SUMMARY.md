# Accessibility review: 4 Start Bootstrap sites (WCAG 2.2 AA)

How I checked: I followed the skill-design-qa workflow (`designqa.py scan` and `designqa.py render`, both at 1280px). Then I checked every finding with my own Playwright scripts in `work/tools/`:
- **Contrast:** each text element is measured against the real pixels behind it. Text is hidden first, and the page is scrolled through once.
- **Keyboard:** Tab is pressed through every page, comparing screenshots of each element focused and unfocused.
- **Reflow:** checked at 320px wide.

Line numbers come from an annotated copy of each page (a `data-l` attribute on every tag). The original site files were not changed. No third-party checkers were used.

| site | findings | main issues |
|---|---|---|
| coming-soon | 4 | 3 icon-only social links with no name; background video autoplays and loops with no pause |
| grayscale | 24 | 11 contrast (navbar at top of page, gradient h1, masthead subtitle, Get Started button, text-black-50 text, teal link); 4 `alt="..."` images; 3 unnamed social links; focus indicator hidden on the input and buttons by `box-shadow !important`; h1 clipped at 320px (reflow); 2 heading jumps (h2 to h4) |
| new-age | 12 | `.text-muted` on `#f8f9fa` at 4.45:1 (×2); "Download for free" at 3.8:1 on the CTA overlay (image does not load); 6 `alt="..."` images, 4 of them the only content of badge links; 2 looping autoplay videos; heading jump h1 to h3 |
| resume | 17 | 6 side-nav links at 2.39:1; 6 `.text-primary` dates at 4.39:1; profile image `alt="..."` is the only name of the brand link; 4 unnamed social links |

## Skill results I did not use (false alarms)
- **coming-soon:** the render step reported "white on white 1.00:1" for the h1 and paragraph. The real background is the dark masthead overlay, and they measure about 19:1.
- **Disabled-looking "Notify Me!" buttons:** low contrast is allowed for inactive controls.
- **new-age:**
  - the duplicate SVG gradient id is not a 2.2 criterion (4.1.1 was removed);
  - the modal has `aria-hidden` but is `display:none`;
  - the footer links have small targets but pass the 24px spacing exception.

## Uncertain calls
- I judged grayscale nav contrast at the top of the page, where the navbar is transparent. After scrolling it turns white with black text and passes.
- Two choices depend on reviewing the page as it renders: I did not report Font Awesome icons that do not load (for example resume's skill icons). For new-age's "Download for free" I used the overlay without the missing image.
