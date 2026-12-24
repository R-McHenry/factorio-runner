"""labs.py: the third loop holds nothing but science packs, with labs on every side; and the bridges, hands that carry from one loop what the next one lacks."""
from guard import *

def bridge(w, st, hands, net_from, net_to, belt, board_, k, a):
    """hands: [(x, y, dir)]. Their filter is the board at k minus what the far loop and the bridge's own belt hold (the belt is read onto the far loop's ledger), so what is on its way counts as there."""
    with w.stage(st):
        read_belt(belt); w.hang(belt, "red", net_to)
        kc = w.put("constant-combinator", *k, sections=board(board_))
        ar = w.put("arithmetic-combinator", *a, arithmetic_conditions={"first_signal": EACH, "second_constant": -1, "operation": "*", "output_signal": EACH})
        w.hang(ar, "red", net_to, "in"); w.link(ar, kc, "green", "out"); last = kc
        for x, y, d in hands:
            h = w.at.get((x, y)) or w.put("fast-inserter", x, y, d); h.attrs = dict(circuit_set_filters=True, use_filters=True, circuit_enabled=True, circuit_condition=cond(("signal-anything", ">", 0)))
            w.todo = [t for t in w.todo if t[0] is not h]; w.link(last, h, "green"); last = h

PACKS = ["automation-science-pack", "logistic-science-pack", "chemical-science-pack"]
def ring3(w):
    st = "ring3_a"; r = Ring(w, 46, "ring3", n=12, st=st, x0=52); w.r3 = r
    # from the first loop to the second: steel, and now the packs
    g = w.at[43, 33]; g.attrs = {}; w.todo = [t for t in w.todo if t[0] is not g]; g.stage = st
    bridge(w, st, [(35, 33, "W")], "ring", "ring2", w.at[42, 33], {"steel-plate": 30, PACKS[0]: 25, PACKS[1]: 25}, (42, 37), (42, 36))
    with w.stage(st):
        b = w.belt([(83, 38), (83, 45)])
    bridge(w, st, [(83, 37, "N"), (84, 37, "N")], "ring2", "ring3", b[3], {p: 50 for p in PACKS}, (85, 40), (86, 41))
    with w.stage(st): w.put("transport-belt", 84, 38, "W"); w.pole(88, 41, "main")
    for row in "TB":
        for k in range(12):
            if row == "T" and k in (9, 10): continue
            r.lab(row, k, "labs3_" + ("a" if k < 7 else "b"), gate=("chemical-science-pack", ">", 2))
    return r

def labrow(w, r, row, ks, st):
    for k in ks:
        x = r.xc(k); u = row == "U"
        with w.stage(st): w.put("lab", x, r.y0 + (3 if u else 9)); w.put("inserter", x, r.y0 + (1 if u else 11), "N" if u else "S", on=("chemical-science-pack", ">", 2), wire="red:" + r.net)

def iron1b(w):
    """A second way in for iron, from the eastern smelter: the western one feeds the steel and the first loop and is not enough for both."""
    with w.stage("iron1b"):
        e = w.at.pop((40, 32)); del w.ents[e.key]; w.put("splitter", 40, 32, "N"); w.put("transport-belt", 39, 31, "W"); w.belt([(38, 31), (36, 31)])
    w.r1.gate(35, 31, "W", "iron-plate", 170, "iron1b")

def ring1c(w):
    """The loop on fast belts (yellow trunks can then never fill a lane, so what joins further on finds gaps); the cable and circuit makers of the first hour give way to packs."""
    r = w.r1; plan = []
    for row, k in (("T", 2), ("T", 3), ("T", 4), ("B", 12), ("B", 13)):
        x, y = r.xc(k), (22 if row == "T" else 39); plan.append(w.clear(x - 1, y, x + 1, y + 3))
    st = "ring1c"; A = dict(am="assembling-machine-2")
    r.outer("T", 2, "iron-gear-wheel", 70, st, inp="fast-inserter", out="fast-inserter", **A)
    for row, k, i in (("T", 3, "automation-science-pack"), ("T", 4, "automation-science-pack"), ("B", 12, "automation-science-pack"), ("B", 13, "logistic-science-pack")): r.outer(row, k, i, 40, st, **A)
    r.inner("U", 15, "fast-transport-belt", 150, st, chest="passive-provider-chest", inp="fast-inserter")
    plan.append(w.clear(-24, 39, -23, 39))
    e = w.at[r.xc(1), 23]; new = dict(e.attrs["circuit_condition"], constant=40); hand = w.at[r.xc(1) + 1, 25]; e.attrs["circuit_condition"] = hand.attrs["circuit_condition"] = new; w.retune("cable40", [e, hand])
    return plan

def am2up(w):
    """The makers of ring 1, a kind up."""
    r = w.r1; es = []
    for row in "TB":
        for k in range(r.n):
            e = w.at.get((r.xc(k), r.y0 - 3 if row == "T" else r.y0 + 15))
            if e and e.name == "assembling-machine-1": e.name = "assembling-machine-2"; es.append(e)
            if e and e.attrs.get("recipe") == "inserter":
                for dx in (-1, 1):
                    h = w.at[r.xc(k) + dx, 25 if row == "T" else 39]; h.name = "fast-inserter"; es.append(h)
    w.retune("am2up", es); print("am2up", len(es))

def fastring(w, r, name):
    """The loop's own belts, a kind up. The robots change them as they stand."""
    es = []
    for (x, y), e in w.at.items():
        if e.name == "transport-belt" and (y in (r.y0, r.y0 + 12) and r.X0 <= x <= r.x1 or x in (r.X0, r.x1) and r.y0 <= y <= r.y0 + 12): e.name = "fast-transport-belt"; es.append(e)
    w.retune(name, es); print(name, len(es))

def all_labs():
    w = all_blue(); guard(w); w.plan1c = ring1c(w); iron1b(w); r = ring3(w); labrow(w, r, "U", range(12), "labs3_c"); labrow(w, r, "L", range(12), "labs3_c"); return w

if __name__ == "__main__":
    w = all_labs(); w.write(); recap(w); am2up(w); fastring(w, w.r1, "fast1"); fastring(w, w.r2, "fast2"); print("\n".join(w.plan1c))
    for s in ("ring1c", "ring3_a", "labs3_a", "labs3_b", "labs3_c"): print(s, w.bill(s))
