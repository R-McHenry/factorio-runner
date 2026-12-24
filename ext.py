"""prints what the scripts of a play said: ext.py PLAN WORD [N]"""
import json, sys
last = None; out = []
for l in open(f"../.game/main/plays/{sys.argv[1]}.jsonl"):
    try: d = json.loads(l)
    except Exception: continue
    c = d.get("changed")
    if sys.argv[2] in d.get("words", "") and isinstance(c, dict):
        s = " / ".join(map(str, c.get("lines") or []))
        if s != last: out.append(f"{d['started']/216000:.2f}h {s[:330]}"); last = s
print("\n".join(out[-int(sys.argv[3] if len(sys.argv) > 3 else 20):]))
