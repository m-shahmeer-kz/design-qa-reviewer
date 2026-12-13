"""Compare Design QA (static + browser) with axe-core 4.14.1 on real pages, element by element.

usage: python axe_compare.py <skill_scripts_dir> <out.json> <template> [<template> ...]
Each template folder is copied, every start tag in index.html gets data-dqid="N", then both tools run on the same file.
"""
import json, os, re, shutil, sys, time

SCRIPTS = os.path.abspath(sys.argv[1])
sys.path.insert(0, SCRIPTS)
import designqa  # noqa
from render import render  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "html5up")
WORK = os.path.join(HERE, "work")
AXE = open(os.path.join(HERE, "node_modules", "axe-core", "axe.min.js"), encoding="utf-8").read()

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


def main():
    out_path = sys.argv[2]
    names = sys.argv[3:]
    from playwright.sync_api import sync_playwright
    results = {}
    with sync_playwright() as p:
        from render import _launch
        browser = _launch(p)
        for name in names:
            t0 = time.time()
            dst = os.path.join(WORK, name)
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(os.path.join(SRC, name), dst)
            idx = os.path.join(dst, "index.html")
            html = open(idx, encoding="utf-8", errors="replace").read()
            open(idx, "w", encoding="utf-8").write(tag_ids(html))
            css = [os.path.join(dp, f) for dp, _, fs in os.walk(dst) for f in fs if f.endswith(".css")]
            # ours: static
            prj, system, st_f, stats, _ = designqa.scan(dst, None, [idx] + css)
            # ours: browser
            rf, rstats, url = render(idx, os.path.join(dst, ".designqa"), browser=browser)
            # axe + selector mapping in one page
            page = browser.new_page(viewport={"width": 1280, "height": 800})
            page.goto("file://" + idx, wait_until="load")
            try:
                page.wait_for_load_state("networkidle", timeout=4000)
            except Exception:
                pass
            page.wait_for_timeout(500)
            from render import _scroll_through
            _scroll_through(page)   # same visitor scroll as our browser mode: reveal animations run for both tools
            page.add_script_tag(content=AXE)
            ax = page.evaluate("""async () => {
                const r = await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']},
                                                   resultTypes: ['violations','incomplete']});
                const dq = (t) => { try { const e = document.querySelector(Array.isArray(t) ? t[0] : t); const x = e && e.closest('[data-dqid]'); return x ? x.getAttribute('data-dqid') : null; } catch (e) { return null; } };
                const pick = (arr) => arr.map(v => ({id: v.id, nodes: v.nodes.map(n => ({dq: dq(n.target[0]), html: n.html.slice(0, 120)}))}));
                return {violations: pick(r.violations), incomplete: pick(r.incomplete)};
            }""")
            sel2dq = page.evaluate("""(sels) => sels.map(s => { try { const e = document.querySelector(s); const x = e && e.closest('[data-dqid]'); return x ? x.getAttribute('data-dqid') : null; } catch (e) { return null; } })""",
                                   [f.get("selector") or "" for f in rf])
            page.close()
            ours = {}
            for f in st_f:
                cls = OURS_MAP.get(f["rule"])
                if not cls or f["severity"] not in ("error", "warn"):
                    continue
                m = re.search(r'data-dqid="(\d+)"', f.get("element") or "")
                key = "page" if cls in PAGE_LEVEL else (m.group(1) if m else f"line{f['line']}")
                ours.setdefault(cls, {})[key] = {"via": "static", "msg": f["message"], "el": f.get("element", "")[:100]}
            for f, dq in zip(rf, sel2dq):
                cls = OURS_MAP.get(f["rule"])
                if not cls:
                    continue
                key = "page" if cls in PAGE_LEVEL else (dq or f.get("selector"))
                d = ours.setdefault(cls, {})
                if key in d:
                    d[key]["via"] = "both"
                else:
                    d[key] = {"via": "render", "msg": f["message"], "el": f.get("element", "")[:100]}
            axe = {}
            for v in ax["violations"]:
                cls = AXE_MAP.get(v["id"])
                if not cls:
                    continue
                for nd in v["nodes"]:
                    key = "page" if cls in PAGE_LEVEL else (nd["dq"] or nd["html"][:60])
                    axe.setdefault(cls, {})[key] = {"rule": v["id"], "html": nd["html"]}
            inc = {}
            for v in ax["incomplete"]:
                cls = AXE_MAP.get(v["id"])
                if cls:
                    for nd in v["nodes"]:
                        inc.setdefault(cls, []).append(nd["dq"])
            other_axe = sorted({v["id"] for v in ax["violations"] if v["id"] not in AXE_MAP})
            our_only_rules = sorted({f["rule"] for f in st_f + rf if f["rule"] not in OURS_MAP and f["severity"] in ("error", "warn")})
            results[name] = {"ours": ours, "axe": axe, "axe_incomplete": inc, "axe_other_rules": other_axe,
                             "our_other_rules": our_only_rules, "seconds": round(time.time() - t0, 1),
                             "tab_stops": rstats.get("tab_stops")}
            print(f"{name:20s} axe={sum(len(v) for v in axe.values()):3d} ours={sum(len(v) for v in ours.values()):3d}  {time.time() - t0:.1f}s", flush=True)
        browser.close()
    json.dump(results, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()
