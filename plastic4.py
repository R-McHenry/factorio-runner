"""plastic4.py: half of the new works' plastic goes up to ring 4, by a branch and a gate on its right side."""
from standing import *
from relief2 import *
def plastic4(w):
    with w.stage("plastic4"):
        e = w.at.pop((97, 4)); del w.ents[e.key]; w.put("splitter", 97, 3, "W")
        t = trail(w, (96, 3), (89, -28), "W", start="N", box=(86, -36, 103, 6)); print([(e.x, e.y, e.d) for i, e in enumerate(t) if i == 0 or t[i-1].d != e.d or "under" in e.name])
    w.r4.gate(88, -28, "W", "plastic-bar", 65, "plastic4"); return w
if __name__ == "__main__":
    w = plastic4(stand()); w.write(only=["plastic4"]); print(w.bill("plastic4"))
