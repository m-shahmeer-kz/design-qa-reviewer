# Accessibility review: 4 Start Bootstrap sites (WCAG 2.2 AA)

The pages were checked at 1280x800 after one full scroll, opened as local files with CDN fonts, icons and scripts blocked. I used only my own scripts (Playwright with Chrome, plus Python/PIL), saved in `work/`:
- **Line mapping:** each DOM element is matched to the line of its opening tag in the original index.html (parsed with html.parser).
- **Contrast:** for every text run I took a screenshot of its background with the text hidden, blended in the text colour and its alpha, and calculated the WCAG ratio. Fixed-position and gradient-clipped text were checked again by hand.
- **Focus:** I tabbed to each focusable element (keyboard modality) and compared screenshots with and without focus, plus the computed outline and box-shadow.
- **Other checks:** accessible names, image alt text, heading order, target sizes, and reflow at a 320px viewport.

| Site | Findings | Main issues |
|---|---|---|
| coming-soon | 9 | 3 empty social icon links; focus rings almost invisible on the dark/teal background; background video autoplays and loops with no way to pause it |
| grayscale | 24 | Nav, subtitle and h1 have low contrast over the masthead photo; low contrast on .btn-primary, the email link and .text-black-50 text; alt="..." on 4 images; .btn{box-shadow:...!important} and the signup input styles remove the focus indicator; h2->h4 heading skips; 3 empty social links; h1 overflows at 320px |
| new-age | 12 | alt="..." on badges, logo and portrait (the badge links therefore have the name "..."); .text-muted on #f8f9fa is 4.45:1; the CTA button is 3.8:1; h1->h3 heading skip; 2 device videos autoplay and loop |
| resume | 17 | Side-nav links are 2.39:1 (white at 55% on #bd5d38); date spans are 4.39:1 (.text-primary); 4 empty social links; alt="..." on the profile photo |

Items I checked and did not report:
- html lang, the zoom/viewport meta, tabindex, aria-hidden on focusable content, and target size (all pass).
- The modal form labels (they pass).
- The "disabled" Notify buttons, which are treated as inactive components for contrast.
- Icons that fail only because Font Awesome did not load. The empty social links are reported because they have no accessible name at all.
