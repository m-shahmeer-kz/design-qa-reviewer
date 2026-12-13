"""Reference for the scale test: axe-core 4.14.1 violations (shared rule classes), element line in the ORIGINAL index.html."""
import json, os, re, shutil, sys
AXE_MAP = {"color-contrast": "contrast", "image-alt": "img-alt", "input-image-alt": "img-alt", "role-img-alt": "img-alt",
           "svg-img-alt": "svg-name", "label": "form-label", "select-name": "form-label", "button-name": "control-name",
           "link-name": "control-name", "input-button-name": "control-name", "html-has-lang": "html-lang",
           "document-title": "page-title", "meta-viewport": "zoom", "meta-viewport-large": "zoom",
           "heading-order": "heading-order", "frame-title": "iframe-title", "target-size": "target-size",
           "tabindex": "tabindex", "aria-hidden-focus": "aria-hidden-focus", "link-in-text-block": "link-in-text",
           "aria-roles": "aria-role"}
OURS_MAP = {"A11Y-CONTRAST": "contrast", "A11Y-IMG-ALT": "img-alt", "A11Y-SVG-NAME": "svg-name",
            "A11Y-FORM-LABEL": "form-label", "A11Y-CONTROL-NAME": "control-name", "A11Y-HTML-LANG": "html-lang",
            "A11Y-PAGE-TITLE": "page-title", "A11Y-ZOOM-DISABLED": "zoom", "A11Y-HEADING-ORDER": "heading-order",
            "A11Y-IFRAME-TITLE": "iframe-title", "A11Y-TARGET-SIZE": "target-size", "A11Y-TABINDEX-POSITIVE": "tabindex",
            "A11Y-ARIA-HIDDEN-FOCUSABLE": "aria-hidden-focus", "A11Y-LINK-DISTINGUISH": "link-in-text",
            "A11Y-ARIA-ROLE": "aria-role"}
PAGE_LEVEL = {"html-lang", "page-title", "zoom"}


def tag_ids(html):
    out, n = [], [0]
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->)", html, flags=re.S | re.I)
    for i, part in enumerate(parts):
        if i % 2 == 1:
            # keep the <script>/<style> open tag tagged too (harmless), body untouched
            out.append(part)
            continue

        def rep(m):
            n[0] += 1
            return f'<{m.group(1)} data-dqid="{n[0]}"{m.group(2)}'
        out.append(re.sub(r"<([a-zA-Z][a-zA-Z0-9-]*)(\s|/?>)", rep, part))
    return "".join(out)


sys.path.insert(0, '/home/claude/proj/designqa/benchmarks/FREEZE_v1.0.2/design-qa/scripts')
from render import _scroll_through, _launch
from playwright.sync_api import sync_playwright
AXE = open('/home/claude/bench/node_modules/axe-core/axe.min.js').read()
names = sys.argv[1:]
ref = {}
with sync_playwright() as p:
    b = _launch(p)
    for name in names:
        dst = f'work/{name}'
        if os.path.exists(dst): shutil.rmtree(dst)
        shutil.copytree(f'src/{name}/package/dist', dst)
        idx = f'{dst}/index.html'
        tagged = tag_ids(open(idx, encoding='utf-8').read())
        open(idx, 'w', encoding='utf-8').write(tagged)
        line_of = {}
        for i, ln in enumerate(tagged.split('\n'), 1):
            for m in re.finditer(r'data-dqid="(\d+)"', ln): line_of[m.group(1)] = i
        pg = b.new_page(viewport={'width': 1280, 'height': 800})
        pg.goto('file://' + os.path.abspath(idx), wait_until='load'); pg.wait_for_timeout(600); _scroll_through(pg)
        pg.add_script_tag(content=AXE)
        ax = pg.evaluate("""async () => { const r = await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}, resultTypes: ['violations','incomplete']});
            const dq = (t) => { try { const e = document.querySelector(Array.isArray(t) ? t[0] : t); const x = e && e.closest('[data-dqid]'); return x ? x.getAttribute('data-dqid') : null; } catch (e) { return null; } };
            const pick = (a) => a.map(v => ({id: v.id, nodes: v.nodes.map(n => ({dq: dq(n.target[0]), html: n.html.slice(0, 140)}))}));
            return {violations: pick(r.violations), incomplete: pick(r.incomplete)}; }""")
        pg.close()
        items, inc = [], []
        for v in ax['violations']:
            cls = AXE_MAP.get(v['id'])
            if not cls: continue
            for nd in v['nodes']:
                items.append({'class': cls, 'axe_rule': v['id'], 'line': line_of.get(nd['dq']), 'dq': nd['dq'], 'html': nd['html']})
        for v in ax['incomplete']:
            cls = AXE_MAP.get(v['id'])
            if cls:
                for nd in v['nodes']: inc.append({'class': cls, 'line': line_of.get(nd['dq']), 'html': nd['html']})
        other = sorted({v['id'] for v in ax['violations'] if v['id'] not in AXE_MAP})
        ref[name] = {'violations': items, 'needs_review': inc, 'other_axe_rules': other}
        print(name, len(items), 'violations', {c: sum(1 for x in items if x['class'] == c) for c in {x['class'] for x in items}}, 'needs-review', len(inc))
    b.close()
json.dump(ref, open('reference.json', 'w'), indent=1)
