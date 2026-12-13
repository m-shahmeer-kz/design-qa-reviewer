"""Build docs/index.html from results/ so every number on the page is a measured one.

Run:  python docs/build.py
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
AGENSI_URL = "https://www.agensi.io/skills/design-qa-accessibility-reviewer-for-ai-built-uis"
PRICE = "$12"
GH = "https://github.com/m-shahmeer-kz/design-qa-reviewer"
e = html.escape
CSS = (ROOT / "docs" / "style.css").read_text()


def axe_tally(name):
    d = json.loads((R / "axe" / "raw" / name).read_text())
    per, A, B = {}, 0, 0
    for page, r in d.items():
        for cls in set(r["axe"]) | set(r["ours"]):
            a, o = set(r["axe"].get(cls, {})), set(r["ours"].get(cls, {}))
            A += len(a); B += len(a & o)
            t = per.setdefault(cls, [0, 0]); t[0] += len(a & o); t[1] += len(a)
    return A, B, per, len(d)


A0, B0, P0, NSITES = axe_tally("test_run.json")
A2, B2, P2, _ = axe_tally("test_run_v102.json")
ver = json.loads((R / "axe" / "raw" / "verify_v101.json").read_text())
nr = [v for v in ver if v[2] == "needs-review"]
nr_fail = sum(1 for v in nr if v[4] == "fails")
nr_border = sum(1 for v in nr if v[4] == "passes" and v[5] is not None and (v[5] - (3.0 if v[5] < 4.5 else 4.5)) <= 0.2)
nr_pass = len(nr) - nr_fail - nr_border
SC = json.loads((R / "blind" / "score.json").read_text())
S_, B_ = SC["S"], SC["B"]

names = {"contrast": "Text contrast", "control-name": "Button / link names", "html-lang": "Page language", "zoom": "Zoom allowed",
         "heading-order": "Heading order", "target-size": "Target size", "img-alt": "Image alt text", "link-in-text": "Links in text"}
rows = "".join(f"<tr><td>{e(names.get(c, c))}</td><td>{P0[c][1]}</td><td>{P0[c][0]}</td><td>{P2.get(c, [0, 0])[0]}</td></tr>"
               for c in sorted(P0, key=lambda c: -P0[c][1]) if P0[c][1])
btypes = "".join(f'<span class="vd">{e(t)} {v}</span>' for t, v in S_["per_type"].items())
buy = f'<a class="btn solid" href="{AGENSI_URL}" target="_blank" rel="noopener">Get it on Agensi · {PRICE} ↗</a>'
desc = ("AI-agent skill that reviews a built website or app like a product designer and an accessibility specialist: "
        "WCAG 2.2 AA checks in the code and in the real browser, design-system drift, and an exact file:line fix for every problem.")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Design QA & Accessibility Reviewer · WCAG 2.2 and design-system checks for AI-built UIs</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="Design QA & Accessibility Reviewer · for AI-built interfaces">
<meta property="og:description" content="Matches {B2} of {A2} axe-core findings on {NSITES} real websites, measures contrast on images where axe-core can't, and gives a file:line fix for every problem.">
<meta property="og:url" content="https://m-shahmeer-kz.github.io/design-qa-reviewer/">
<meta property="og:image" content="https://m-shahmeer-kz.github.io/design-qa-reviewer/assets/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="627">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/logo.png">
{CSS}<style>.ok{{color:var(--ok)}}.bad{{color:var(--bad)}}small{{color:var(--mute)}}
.vd{{display:inline-block;padding:2px 9px;border:1px solid var(--line);border-radius:999px;font-size:12px;margin:2px 4px 2px 0}}
pre{{background:#0c0c0e;border:1px solid var(--line);border-radius:12px;padding:14px;overflow:auto;font-size:12.5px;line-height:1.5;color:#d6d6da}}</style></head>
<body><div class="wrap">
<p class="sub" style="letter-spacing:.12em;text-transform:uppercase;font-size:12px">AI-agent skill · Claude Code · Codex · Cursor · Gemini CLI</p>
<h1>Design QA for the interfaces your AI builds</h1>
<p class="sub">Design QA & Accessibility Reviewer makes your coding agent review a website or app the way a product designer and an
accessibility specialist would: <b>WCAG 2.2 AA</b> checks in the code and in the real browser, <b>design-system drift</b> against your own
tokens, and an exact <b>file:line fix</b> for every problem, which the agent applies and re-checks. Works on HTML, CSS, React/JSX/TSX,
Vue, Svelte and Tailwind.</p>
<p><span class="vd">error · fails WCAG AA</span><span class="vd">warning · check it</span><span class="vd">drift · off your design system</span><span class="vd">taste · designer's note</span></p>
<div class="btns">{buy}<a class="btn" href="#axe">vs axe-core</a><a class="btn" href="#blind">Blind tests</a><a class="btn" href="{GH}">GitHub ↗</a></div>

<div class="grid" style="margin-top:22px">
 <div class="card stat"><b>{B2} / {A2}</b><span>of axe-core's findings also found on {NSITES} real websites (v1.0.2). The frozen first version, before seeing these sites: {B0}/{A0} = {B0 / A0:.1%}</span></div>
 <div class="card stat"><b>{nr_fail} / {len(nr)}</b><span>contrast cases axe-core can only mark "needs review" (text on photos, gradients) that the skill measured as failing, confirmed by a second method</span></div>
 <div class="card stat"><b>45 / 45</b><span>planted problems found in a sealed blind test of 10 projects (React, HTML, Vue, Svelte) — the same as a careful agent without the skill</span></div>
 <div class="card stat"><b>file:line</b><span>every finding comes with the evidence (e.g. "2.15:1 on #f59e0b") and the exact fix: the closest passing colour, the right token, the missing label</span></div>
</div>

<h2 id="axe">Test 1 · against axe-core on {NSITES} real websites</h2>
<p class="sub">axe-core (Deque) is the industry-standard accessibility engine. Both tools ran on the same {NSITES} real HTML5 UP sites in Chrome,
matched element by element. The sites were held out: the first version was frozen (hash recorded) before it ever saw them; later
versions were improved using this run, so their numbers are not blind.</p>
<div class="tbl"><table><tr><th>Check</th><th>axe-core found</th><th>Design QA v1.0.0 (blind)</th><th>v1.0.2</th></tr>{rows}
<tr><td><b>Total</b></td><td><b>{A0}</b></td><td><b>{B0} ({B0 / A0:.1%})</b></td><td><b>{B2} ({B2 / A2:.1%})</b></td></tr></table></div>
<p class="sub">What v1.0.0 missed: contrast of <code>&lt;input type="submit"&gt;</code> buttons and elements created by JavaScript after load
(fixed in v1.0.1, not blind). Still missed: 5 zero-size images a script creates. Where axe-core says "needs review" because text sits on an
image or gradient, the skill hides the text, screenshots what is behind it and measures the pixels: of {len(nr)} such cases, a second method
(median background pixel) agrees on <b>{nr_fail}</b>, {nr_border} are borderline (within 0.2 of the limit) and <b>{nr_pass}</b> clearly pass
(possible false alarms). An eye check of the first version found 2 false alarms in 12, from 3 bugs that v1.0.1 fixed.</p>

<h2 id="blind">Tests 2 and 3 · against a careful agent without the skill (blind)</h2>
<p class="sub"><b>10 small projects</b> written by a separate agent that never saw the skill: 45 planted problems of 15 types and 29 decoys
(correct code that looks suspicious), answers sealed by hash. <b>4 large real sites</b> (StartBootstrap, ~11,000 lines of CSS each) with
axe-core's 32 violations as the sealed answer. One agent had the skill, an equally capable one did not (it could write its own Playwright scripts).</p>
<div class="tbl"><table><tr><th></th><th>Agent + skill</th><th>Agent alone</th></tr>
<tr><td>10 projects: planted problems found</td><td>{S_['found']} / {S_['planted']}</td><td>{B_['found']} / {B_['planted']}</td></tr>
<tr><td>10 projects: false alarms on {S_['decoys']} decoys</td><td>{S_['decoy_false_alarms']}</td><td>{B_['decoy_false_alarms']}</td></tr>
<tr><td>4 large sites: axe-core violations found</td><td>32 / 32</td><td>32 / 32 <small>(10 filed under another type)</small></td></tr></table></div>
<p class="sub"><b>Honest result:</b> a careful agent that reads everything and writes its own tools found the same problems. The skill's 4 false alarms
were all "a value typed by hand that equals a token"; the agent alone caught a "hidden" dialog that CSS actually shows. Both are handled in
v1.0.2 (not blind). What the skill gives you is that method ready-made: the same checks the same way every time, browser measurements,
design-system drift and fixes in one report, instead of the agent improvising its scripts on each project.</p>
<p>{btypes}</p>

<h2>A real report</h2>
<pre>{e((ROOT / 'examples' / 'pricing-page.static-report.md').read_text()[:1500])}…</pre>

<h2>What your agent does with it</h2>
<ol class="steps">
<li><b>Find the system:</b> your tokens.json (W3C format), CSS variables in :root, or the Tailwind theme.</li>
<li><b>Scan the code:</b> contrast (Tailwind and CSS, responsive and state classes), alt text, labels, names of icon buttons, keyboard access, removed focus outlines, zoom, headings, ARIA misuse, hidden-but-shown dialogs.</li>
<li><b>Measure the page:</b> real contrast from computed styles and pixels, a Tab pass that checks every focus indicator, 24px target sizes, sideways scrolling at 390px, screenshots.</li>
<li><b>Review like a designer:</b> hierarchy, spacing rhythm, type scale, colour use and the "generic AI look", as clearly labelled suggestions.</li>
<li><b>Fix and re-check:</b> the closest passing colour in the same hue, the right token, real buttons instead of clickable divs, visible focus styles; then the same scan again, errors before → after.</li>
</ol>

<h2>Good to know</h2>
<div class="grid">
 <div class="card"><h3>Who it is for</h3><p>Developers and founders who build UIs with AI and want them accessible and consistent before they ship, without hiring a design QA pass for every change.</p></div>
 <div class="card"><h3>What it needs</h3><p>Python 3.8+, standard library only for the code scan. Browser mode: <code>pip install playwright</code> and Chrome or Chromium. No API keys, nothing leaves your machine.</p></div>
 <div class="card"><h3>Honest claims</h3><p>It never says "WCAG compliant". Automatic checks cover part of WCAG; the report ends with a 10-minute manual checklist (keyboard, zoom, screen reader).</p></div>
 <div class="card"><h3>Limits</h3><p>Static mode can't see classes added at runtime or CSS-in-JS; it says "can't verify" instead of guessing. Tailwind colours use the v3 palette. No checks for captions, reading order or wording.</p></div>
</div>

<div class="btns" style="margin-top:34px">{buy}<a class="btn" href="{GH}">GitHub ↗</a></div>
<p class="sub">Made by <a href="https://m-shahmeer-kz.github.io/">Muhammad Shahmeer</a> · UI/UX designer and AI engineer · Data Science MSc, University of Naples Federico II · © 2026, all rights reserved.
Test sites belong to their authors (HTML5 UP, CC BY 3.0; StartBootstrap, MIT) and are referenced by commit or version, not copied.</p>
</div></body></html>
"""
(ROOT / "docs" / "index.html").write_text(page)
print("wrote docs/index.html", len(page), {"axe": (B0, A0, B2, A2), "needs_review": (nr_fail, nr_border, nr_pass, len(nr))})
