"""The reusable pieces, one blueprint string each, into designs/: what a player would keep in a book. Drawn from railkit alone."""
from railkit import *
import railkit, math, os, sys
from checks import clashes, tiles
def picture(s, w=110):
    """A small text picture: one letter a cell of 2 tiles."""
    L = {"straight-rail": "#", "curved-rail-a": "#", "curved-rail-b": "#", "half-diagonal-rail": "#", "rail-signal": "o", "rail-chain-signal": "c", "train-stop": "T", "steel-chest": "C", "fast-inserter": "i", "inserter": "i", "transport-belt": "=", "radar": "R", "arithmetic-combinator": "a", "decider-combinator": "d", "pump": "p", "storage-tank": "O", "pipe": "-", "constant-combinator": "k", "medium-electric-pole": "+"}
    rank = "#=-+ipOCadkRocT"; g = {}
    for k in s.e:
        c = L.get(k[0], "?"); 
        for p in {(a // 2, b // 2) for a, b in tiles(*k)}:
            if p not in g or rank.find(c) >= rank.find(g[p]): g[p] = c
    xs = [p[0] for p in g]; ys = [p[1] for p in g]
    return "\n".join("".join(g.get((x, y), " ") for x in range(min(xs), max(xs) + 1)).rstrip() for y in range(min(ys), max(ys) + 1))
def T0(): s = Sheet(); return s, Turtle(s, 0, 0, 4)
def pieces():
    out = {}
    s, t = T0(); n = layby(t); out["layby"] = (s, "One stopping track beside a lane, 58 tiles long. Chain signal before the fork, block signals behind it.")
    s, t = T0(); layby(t, 2, names=["Depot"] * 2); out["depot-2"] = (s, "Two stopping tracks, both called `Depot`. Put more of them anywhere: trains choose a free one.")
    s, t = T0(); lane(t, 2); loop(t); out["loop"] = (s, "The end of a double line: the way out becomes the way in.")
    s = Sheet(); tee(s, 0, 0, 4); out["tee"] = (s, "Three-way junction of double lines, all six turns, chain signals in, block signals out.")
    s, t = T0(); shift(t, 1, 6); out["shift-6"] = (s, "Moves a lane 24 tiles sideways round a lake or a cliff.")
    for kind in ("load", "drop"):
        s, t = T0(); n = layby(t); station(s, n[0], "iron-plate", kind, **({"keep": 2} if kind == "drop" else {})); out[f"station-{kind}"] = (s, {"load": "Pickup: always called `Load`. Its belt runs into twelve chests of twelve slots. It opens only when a full trainload waits and some Drop wants one. For another good change the item in its combinators.", "drop": "Delivery of one good: `Drop [item=...]`. Empties two wagons onto two joined belts (a full belt) and tells the radars how many trains it can take."}[kind])
    for kind in ("load", "drop"):
        s, t = T0(); n = layby(t); station(s, n[0], "crude-oil", kind); out[f"tank-station-{kind}"] = (s, {"load": "The same stop for a fluid: pumps, six tanks, the same combinators. Always called `Load fluid`.", "drop": "`Drop [fluid=...]`: takes 100,000 off two tank wagons in forty seconds."}[kind])
    s, t = T0(); n = layby(t); fuel_stop(s, n[0]); out["fuel-stop"] = (s, "`Fuel`: coal off a belt into the locomotive; trains come by themselves below 25 pieces.")
    s = Sheet()
    for i in range(12): s.put("straight-rail", 1 + 2 * i, 1, 4)
    train(s, (24, 1, 4)); out["cargo-train"] = (s, "The one kind of train: group `Cargo`, timetable `Load` (full), `Depot`; interrupts Deliver (wildcard) and Refuel. Copy it as often as you like.")
    s = Sheet()
    for i in range(12): s.put("straight-rail", 1 + 2 * i, 1, 4)
    train(s, (24, 1, 4), wagon="fluid-wagon"); out["tank-train"] = (s, "The other kind: group `Tank`, the same timetable with the fluid wildcard. Interrupts are shared by NAME in the whole game: hence `Deliver fluid` beside `Deliver`.")
    return out
if __name__ == "__main__":
    H = os.path.join(HERE, "designs"); md = ["# The railway pieces", "", "Right-hand traffic, lanes four tiles apart, one locomotive and two wagons. Each `.txt` is a blueprint string for Factorio 2.1.", "Pictures: a letter stands for 2 by 2 tiles (`#` rail, `c` chain signal, `o` signal, `T` stop, `C` chest, `i` hand, `=` belt, `R` radar, `a d k` combinators, `O` tank, `p` pump).", ""]
    for n, (s, why) in pieces().items():
        c = [q for q in clashes(s)]; xs = [k[1] for k in s.e]; ys = [k[2] for k in s.e]
        open(f"{H}/{n}.txt", "w").write(s.string() + "\n")
        md += [f"## {n}", "", why, "", f"{len(s.e)} pieces, {math.ceil(max(xs) - min(xs)) + 2} by {math.ceil(max(ys) - min(ys)) + 2} tiles" + (f", CLASHES {c[:2]}" if c else "") + ". " + ", ".join(f"{v} {k}" for k, v in sorted(s.bill().items(), key=lambda q: -q[1])[:8]) + ".", "", "```", picture(s), "```", ""]
    open(f"{H}/README.md", "w").write("\n".join(md)); print("\n".join(md)[:6500])
