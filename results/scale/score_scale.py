import json, sys
TYPE2CLASS = {"contrast": "contrast", "img-alt": "img-alt", "form-label": "form-label", "control-name": "control-name",
              "heading-order": "heading-order", "html-lang": "html-lang", "zoom": "zoom"}
ref = json.load(open(sys.argv[1]))
for arm in sys.argv[2:]:
    tot = hit = nfind = outside = 0
    per = {}
    for site, r in ref.items():
        try:
            fs = json.load(open(f"{arm}/{site}/findings.json"))
        except Exception:
            fs = []
        nfind += len(fs)
        used = set()
        for it in r["violations"]:
            tot += 1
            ok = False
            for j, f in enumerate(fs):
                c = TYPE2CLASS.get(str(f.get("type", "")))
                try:
                    ln = int(f.get("line") or -99)
                except (TypeError, ValueError):
                    ln = -99
                if c == it["class"] and it["line"] is not None and abs(ln - it["line"]) <= 2:
                    ok = True; used.add(j)
            hit += ok
            per.setdefault(it["class"], [0, 0]); per[it["class"]][1] += 1; per[it["class"]][0] += ok
        outside += len([f for j, f in enumerate(fs) if j not in used])
    print(f"{arm}: found {hit}/{tot} axe-core violations ({hit / tot:.0%}); findings {nfind}, outside the reference {outside}; "
          + ", ".join(f"{k} {v[0]}/{v[1]}" for k, v in sorted(per.items())))
