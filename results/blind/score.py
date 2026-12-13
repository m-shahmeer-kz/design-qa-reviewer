"""Score agent findings against the sealed answer key.

usage: python score.py sealed/labels.json <arm_dir> [<arm_dir> ...]
Each arm_dir contains caseNN/findings.json = [{"file", "line", "type", ...}, ...]
A finding matches a key item when case, file (basename), type are equal and |line difference| <= 3.
"""
import json, os, sys
from collections import Counter, defaultdict

TOL = 3
labels = json.load(open(sys.argv[1]))


def base(p):
    return os.path.basename(str(p)).strip()


def score(arm):
    planted = [l for l in labels if not l["decoy"]]
    decoys = [l for l in labels if l["decoy"]]
    found = set()
    decoy_hits = set()
    extra = []
    per_type = defaultdict(lambda: [0, 0])
    n_findings = 0
    for case in sorted({l["case"] for l in labels}):
        fp = os.path.join(arm, case, "findings.json")
        try:
            fs = json.load(open(fp))
        except Exception:
            fs = []
        n_findings += len(fs)
        for f in fs:
            try:
                line = int(f.get("line") or 0)
            except (TypeError, ValueError):
                line = 0
            t = str(f.get("type", "")).strip()
            hit = False
            for i, l in enumerate(labels):
                if l["case"] == case and base(l["file"]) == base(f.get("file", "")) and l["type"] == t and abs(l["line"] - line) <= TOL:
                    if l["decoy"]:
                        decoy_hits.add(i)
                    else:
                        found.add(i)
                    hit = True
            if not hit:
                extra.append({"case": case, **f})
    for i, l in enumerate(labels):
        if not l["decoy"]:
            per_type[l["type"]][1] += 1
            if i in found:
                per_type[l["type"]][0] += 1
    return {"planted": len(planted), "found": len(found), "recall": round(len(found) / len(planted), 3),
            "decoys": len(decoys), "decoy_false_alarms": len(decoy_hits), "findings": n_findings,
            "not_in_key": len(extra), "per_type": {k: f"{v[0]}/{v[1]}" for k, v in sorted(per_type.items())},
            "missed": [labels[i] for i in range(len(labels)) if not labels[i]["decoy"] and i not in found],
            "decoys_hit": [labels[i] for i in sorted(decoy_hits)], "extra": extra}


if __name__ == "__main__":
    out = {}
    for arm in sys.argv[2:]:
        r = score(arm)
        out[os.path.basename(arm.rstrip("/"))] = r
        print(f"\n== {arm}: found {r['found']}/{r['planted']} planted ({r['recall']:.0%}), "
              f"decoy false alarms {r['decoy_false_alarms']}/{r['decoys']}, findings {r['findings']}, not in key {r['not_in_key']}")
        print("   per type:", r["per_type"])
    json.dump(out, open("score.json", "w"), indent=1, default=str)
