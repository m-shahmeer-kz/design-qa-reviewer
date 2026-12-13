# Blind benchmark cases

| Case | Stack | What it is | Planted problems | Decoys |
|------|-------|------------|------------------|--------|
| case01 | React + Tailwind v3 (.jsx, 2 files) | SaaS landing page: hero and feature grid for a meeting-notes product | 4 | 3 |
| case02 | HTML + CSS (index.html + styles.css, :root tokens) | Pricing section for an invoicing/bookkeeping SaaS | 5 | 2 |
| case03 | React + Tailwind v3 (.tsx, 1 file) | Signup form | 4 | 2 |
| case04 | HTML + CSS + tokens.json | Analytics dashboard KPI card grid | 4 | 3 |
| case05 | Vue 3 SFC (.vue + theme.css) | Account settings page (tabs, profile, sessions) | 5 | 3 |
| case06 | Svelte (2 components + theme.css) | E-commerce product card list | 4 | 4 |
| case07 | React + Tailwind v3 (.tsx, 2 files) | App navbar with mobile menu | 5 | 2 |
| case08 | HTML + CSS (inline style block, :root tokens) | Confirmation modal dialog | 4 | 4 |
| case09 | HTML + CSS (index.html + styles.css, :root tokens) | Engineering blog article page | 5 | 3 |
| case10 | React + Tailwind v3 (.tsx) + tokens.json | Checkout form with order summary | 5 | 3 |

Totals: 45 planted problems, 29 labelled decoys. Answer key: `labels.json`.

Line convention in `labels.json`: for missing-attribute problems (alt, label, name, key handling, tabindex, aria-hidden, link text, lang, heading level, viewport) the line is the element's opening tag (`<` line); for styling problems in CSS it is the offending declaration; for Tailwind class problems it is the line holding the offending class.
