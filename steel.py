"""steel.py: ore to steel with no belt between (furnace, hand, furnace); the kilns turned to brick and steel; the Feeder, one hand that puts on the loop whatever the board says it lacks."""
from ring import *

def steelworks(w, n=10):
    N = "steel"; st = "steel1"
    with w.stage(st):
        # ore: a second line in the iron field
        w.belt([(-20, 66), (-20, 62), (-24, 62), (-24, 55)]); w.ug(-24, 54, "N", 4); w.belt([(-24, 49), (-27, 49), (-27, 51)]); w.pole(-22, 60, N); w.pole(-25, 55, N) if False else w.pole(-23, 56, N); w.pole(-23, 49, N)
        f = w.belt([(-25, 52), (-27 - 2 * n, 52)]); read_belt(f[2]); w.hang(f[2], "red", N)
        w.put("requester-chest", -25, 50, request_filters=request(coal=100)); w.put("inserter", -25, 51, "N", on=("coal", "<", 80), wire="red:" + N)
        w.put("requester-chest", -48, 42, request_filters=request(coal=100)); w.put("inserter", -48, 43, "N", on=("coal", "<", 130), wire="green:" + N)
        z = w.belt([(-48, 44), (-26, 44), (-26, 42)]); z[-1].d = "E"; read_belt(z[1]); w.hang(z[1], "green", N)
        w.put("splitter", -25, 42, "E", filter="coal", output_priority="left"); w.put("transport-belt", -24, 41, "E")
        w.belt([(-24, 42), (-22, 42), (-22, 33)])[-1].d = "E"
        w.pole(-23, 37, "main"); w.put("inserter", -23, 39, "E", logi=("steel-plate", "<", 400)); w.put("passive-provider-chest", -24, 39)
        for k in range(n):
            x = -28 - 2 * k
            w.put("inserter", x, 51, "S"); w.put("stone-furnace", x, 50, on=("steel-plate", "<", 50), wire="green:" + N)
            w.put("inserter", x, 48, "S"); w.put("stone-furnace", x, 47, on=("steel-plate", "<", 50), wire="green:" + N)
            w.put("inserter", x, 45, "S"); w.put("inserter", x - 1, 45, "N", on=("coal", ">", 0), wire="green:" + N)
        for x in (-27, -31, -37, -43, -47): w.pole(x, 48, N)
        w.pole(-47, 43, N)
    mine(w, "iron-ore", N, lambda u, v: (-20 + v, 67 + u), [(st, (0, 1))], 84, "N")
    w.r1.gate(-21, 33, "E", "steel-plate", 40, st)

def kilns(w):
    """The opening's kilns stand where they were; their chests ask for something else now."""
    with w.stage("kilns"):
        for item, y, a, req in (("stone-brick", 6, 7, dict(stone=50, coal=10)), ("steel-plate", 12, 12, dict(iron_plate=50, coal=10))):
            w.put("requester-chest", -6, y, request_filters=request(**req))
            for fx in (-8, -3): w.put("stone-furnace", fx, a, logi=(item, "<", 200))

def board(items): return {"sections": [{"index": 1, "filters": [{"index": i + 1, "type": sig(k)["type"], "name": k, "quality": "normal", "comparator": "=", "count": v} for i, (k, v) in enumerate(items.items())]}]}
EACH = {"type": "virtual", "name": "signal-each"}
FEED1 = {"stone-brick": 20, "stone": 20, "coal": 10, "iron-stick": 30, "pipe": 20, "assembling-machine-1": 4, "chemical-science-pack": 40}
def feeder(w, st, x, y, net, items):
    """At x..x+2, y-2..y with the loop's belt at y+2. The board K says what the loop should hold; minus what it holds, that is the hand's filter; and K is what the chest asks the robots for."""
    with w.stage(st):
        c = w.put("requester-chest", x, y, set_requests=True, read_contents=False, request_filters=request()); h = w.put("fast-inserter", x, y + 1, "N", circuit_set_filters=True, use_filters=True, on=("signal-anything", ">", 0))      # nothing lacking: an empty filter would let everything through
        k = w.put("constant-combinator", x + 2, y - 2, sections=board(items))
        a = w.put("arithmetic-combinator", x + 2, y, arithmetic_conditions={"first_signal": EACH, "second_constant": -1, "operation": "*", "output_signal": EACH})
        w.hang(a, "red", net, "in"); w.link(a, k, "green", "out"); w.link(k, h, "green"); w.link(k, c, "red")

def all_():
    w = grown(); ring1(w); steelworks(w); kilns(w); feeder(w, "feed1", 9, 24, "ring", FEED1); return w

if __name__ == "__main__":
    w = all_(); w.write()
    for s in ("steel1", "kilns", "feed1"): print(s, w.bill(s))
