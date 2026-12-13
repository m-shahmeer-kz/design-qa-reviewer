"""Independent second method for every contrast finding axe-core did not report:
hide all text in the element (transitions off), screenshot its box, take the MEDIAN background pixel,
and compute WCAG contrast of the computed text colour against it. Agreement = the median method also fails."""
import json, sys
from collections import Counter
sys.path.insert(0, '/home/claude/proj/designqa/skill/design-qa/scripts')
from render import _scroll_through, _png_pixels, _launch
from colors import parse, contrast, Color, blend
from playwright.sync_api import sync_playwright
d = json.load(open(sys.argv[1]))
items = []
for page, r in d.items():
    a = r['axe'].get('contrast', {}); inc = set(str(x) for x in r['axe_incomplete'].get('contrast', []))
    for k, v in r['ours'].get('contrast', {}).items():
        if k not in a and k.isdigit():
            items.append((page, k, 'needs-review' if k in inc else 'silent', v))
out = []
with sync_playwright() as p:
    b = _launch(p); pg = b.new_page(viewport={'width': 1280, 'height': 800}); cur = None
    for page, k, cat, v in sorted(items):
        if page != cur:
            pg.goto(f'file:///home/claude/bench/work/{page}/index.html'); pg.wait_for_timeout(500); _scroll_through(pg); cur = page
        try:
            el = pg.locator(f'[data-dqid="{k}"]').first
            el.scroll_into_view_if_needed(timeout=2000); pg.wait_for_timeout(100)
            info = pg.evaluate('''(dq)=>{const e=document.querySelector('[data-dqid="'+dq+'"]'); const cs=getComputedStyle(e);
                let o=1,x=e; while(x&&x.nodeType===1){o*=parseFloat(getComputedStyle(x).opacity); x=x.parentElement;}
                const v = e.tagName==='INPUT' ? 1 : 0;
                return {color: cs.color, size: parseFloat(cs.fontSize), weight: parseInt(cs.fontWeight)||400, op: o};}''', k)
            bb = el.bounding_box()
            if not bb or bb['width'] < 2 or bb['height'] < 2:
                out.append((page, k, cat, v['via'], 'not-visible', None)); continue
            pg.evaluate('''(dq)=>{const e=document.querySelector('[data-dqid="'+dq+'"]'); for(const x of [e,...e.querySelectorAll('*')]){
                for (const [p,val] of [['transition','none'],['animation','none'],['color','transparent'],['-webkit-text-fill-color','transparent'],['text-shadow','none'],['text-decoration-color','transparent']]) x.style.setProperty(p,val,'important');}}''', k)
            pg.wait_for_timeout(40)
            png = pg.screenshot(clip={'x': bb['x'], 'y': bb['y'], 'width': bb['width'], 'height': bb['height']})
            pg.evaluate('''(dq)=>{const e=document.querySelector('[data-dqid="'+dq+'"]'); for(const x of [e,...e.querySelectorAll('*')]) x.removeAttribute('style');}''', k)
            w, h, rows = _png_pixels(png)
            px = sorted((c for r_ in rows for c in r_), key=lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2])
            med = Color(*px[len(px) // 2])
            fg = parse(info['color']); fg = Color(fg.r, fg.g, fg.b, fg.a * info['op'])
            ratio = contrast(fg, med)
            large = info['size'] >= 24 or (info['size'] >= 18.66 and info['weight'] >= 700)
            need = 3.0 if large else 4.5
            out.append((page, k, cat, v['via'], 'fails' if ratio < need else 'passes', round(ratio, 2)))
        except Exception as e:
            out.append((page, k, cat, v['via'], 'error', str(e)[:40]))
    b.close()
c = Counter((o[2], o[4]) for o in out)
for kk, n in sorted(c.items()): print(n, kk)
for o in out:
    if o[4] == 'passes': print('  median says PASS:', o)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
