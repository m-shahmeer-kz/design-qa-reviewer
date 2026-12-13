"""Summarise an axe comparison run: per rule class, agreement and disagreements."""
import json, sys
from collections import defaultdict

data = json.load(open(sys.argv[1]))
show = int(sys.argv[2]) if len(sys.argv) > 2 else 4
tot = defaultdict(lambda: {"both": 0, "axe_only": 0, "ours_only": 0})
ex = defaultdict(lambda: {"axe_only": [], "ours_only": []})
for page, r in data.items():
    classes = set(r["axe"]) | set(r["ours"])
    for c in classes:
        a = r["axe"].get(c, {})
        o = r["ours"].get(c, {})
        inc = set(str(x) for x in r["axe_incomplete"].get(c, []))
        for k in set(a) | set(o):
            if k in a and k in o:
                tot[c]["both"] += 1
            elif k in a:
                tot[c]["axe_only"] += 1
                ex[c]["axe_only"].append((page, k, a[k]["html"][:110]))
            else:
                tot[c]["ours_only"] += 1
                ex[c]["ours_only"].append((page, k, o[k]["via"], ("axe:needs-review " if k in inc else "") + o[k]["msg"][:90], o[k]["el"][:80]))
print(f"{'class':18s} both axe_only ours_only")
for c, t in sorted(tot.items()):
    print(f"{c:18s} {t['both']:4d} {t['axe_only']:8d} {t['ours_only']:9d}")
for c in sorted(ex):
    for kind in ("axe_only", "ours_only"):
        for e in ex[c][kind][:show]:
            print(f"  [{c}] {kind}: {e}")
