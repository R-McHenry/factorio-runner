"""grid.py: the coal station and its coal drills on a grid of their own, tied to the base by a power switch. A latch reads the station's four accumulators (their percents add up, 0 to 400 on signal-A):
the base is let on over 240 and let go under 80, so the station can never be dragged down by what it feeds. Written after the blackout of 24 h, whose restart is told in NOTES.md.
Hand-written stages: grid1 (big poles from the coal field to the station), grid2 (the oil works' link to the base), grid3 (switch, latch, and the boilers' hands now fire under 380).
The copper links to cut (lua/cutplan.lua do=1) are listed there."""
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
S = lambda n: {"type": "virtual", "name": n}
c = lambda a, op, k: {"first_signal": S(a), "comparator": op, "constant": k}
H = "38.5,48.5;38.5,52.5;41.5,45.5;47.5,42.5;44.5,50.5;33.5,48.5;38.5,46.5;42.5,44.5"
def grid3():
    L = ["fkp 3 grid3", "w 0 copper w/base w/sw.left", "w 1 copper w/sw.right w/n", "w 2 red w/n w/latch.in", "w 3 green w/latch.out w/latch.in", "w 4 green w/latch.out w/sw",
         "e w/base big-electric-pole 97,-36", "e w/n medium-electric-pole 98,-33",
         "e w/latch decider-combinator 100,-33 decider_conditions=" + J({"conditions": [c("signal-A", ">", 240), {**c("signal-S", ">", 0), "compare_type": "or"}, {**c("signal-A", ">", 80), "compare_type": "and"}], "outputs": [{"signal": S("signal-S"), "copy_count_from_input": False}]}),
         "e w/sw power-switch 96,-33 circuit_enabled=true circuit_condition=" + J(c("signal-S", ">", 0))]
    open(os.path.join(OUT, "grid3.fkp"), "w").write("\n".join(L) + "\n")
    L = ["fkp 3 grid4"]
    for k in range(8):
        for y, d in ((-15, " S"), (-13, "")): L.append(f"e w/h{k}{-y} inserter {109 + 3 * k},{y}{d} circuit_enabled=true circuit_condition=" + J(c("signal-A", "<", 380)))
    open(os.path.join(OUT, "grid4.fkp"), "w").write("\n".join(L) + "\n")
if __name__ == "__main__": grid3()
