"""For every Design QA finding that axe-core did NOT report and did NOT mark needs-review: is the element rendered at load?"""
import json, sys
from collections import Counter
from playwright.sync_api import sync_playwright
sys.path.insert(0, '/home/claude/proj/designqa/skill/design-qa/scripts')
from render import _scroll_through
d = json.load(open(sys.argv[1]))
items = []
for page, r in d.items():
    for cls in r['ours']:
        a = r['axe'].get(cls, {}); inc = set(str(x) for x in r['axe_incomplete'].get(cls, []))
        for k, v in r['ours'][cls].items():
            if k not in a and k not in inc:
                items.append((page, cls, k, v))
out = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1280, 'height': 800})
    cur = None
    for page, cls, k, v in sorted(items):
        if page != cur:
            pg.goto(f'file:///home/claude/bench/work/{page}/index.html'); pg.wait_for_timeout(500); _scroll_through(pg); cur = page
        st = pg.evaluate('''(dq) => { const e = document.querySelector('[data-dqid="'+dq+'"]'); if (!e) return 'not-in-dom';
            const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return 'not-rendered';
            let x = e; while (x && x.nodeType === 1) { const c = getComputedStyle(x); if (c.display === 'none' || c.visibility === 'hidden' || parseFloat(c.opacity) === 0) return 'hidden'; x = x.parentElement; }
            return 'visible'; }''', k) if k.isdigit() else 'no-id'
        out.append({'page': page, 'class': cls, 'dq': k, 'via': v['via'], 'state': st, 'msg': v['msg'][:90], 'el': v['el'][:80]})
    b.close()
c = Counter((o['class'], o['state']) for o in out)
for k, n in sorted(c.items()): print(n, k)
for o in out:
    if o['state'] == 'visible': print('  VISIBLE:', o['page'], o['dq'], o['via'], o['msg'][:70], '|', o['el'][:50])
json.dump(out, open(sys.argv[2], 'w'), indent=1)
