"""tl.py RECORD [FROM TO]: when each paste, recipe and research line was given and when its paste stood."""
import json, sys
a, b = (float(x) for x in (sys.argv[2:4] or (0, 999)))
for l in open(sys.argv[1]):
    j = json.loads(l); w = j.get("words", "")
    if j.get("row") == "action" and ("paste" in w or "queue" in w or "recipe" in w) and a <= j["started"] / 3600 <= b: print(f"{j['started']/3600:.1f} built {(j.get('built') or 0)/3600:.1f} {w[:70]}")
