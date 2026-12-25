"""The meristem: one deployer whose genome also holds the plan of the whole base, a page an organ.

Every page does three things: it lays an organ, it redraws the benches of the mall so that they make what the NEXT page
needs, and it redraws the meristem's own brain: the constant now names the next page, the decider asks for the next page's
bill. So the program is a tape that rewrites its reader, and nothing goes up before the base holds all it is made of.

    python program.py        the pages, their bills, and who makes what
"""
from organs import *
import seed
from seed import BENCHES, LIMIT, AUTO, M, Part, bench_at

ON = True                # False plays the older way: the player lays the organs (run.growth)
import territory, robots, prospect
STANDING = territory.STANDING    # what the mall goes on making when the tape has run out: the next cell of the territory
FIRST = 10               # pages 1 to 9 are cells
STEM = (10, 9)           # the meristem's deployer
WAIT = 600               # ticks the stock must hold the bill
BRAIN = ("dep", "say", "if", "eye", "theirs")
MAKES = {3: ("assembling-machine-1", "electric-mining-drill", "inserter", "blueprint-deployer"),
         6: ("constant-combinator", "decider-combinator", "area-scanner", "arithmetic-combinator")}
KEEP = {"assembling-machine-1": 2, "electric-mining-drill": 4, "inserter": 20, "blueprint-deployer": 1,
        "constant-combinator": 1, "decider-combinator": 1, "area-scanner": 1}
KIT = {"active-provider-chest", "splitter", "fast-inserter", "storage-chest", "requester-chest", "passive-provider-chest", "roboport", "medium-electric-pole", "pipe", "gun-turret", "steel-chest"}


def split(part):
    """a root without its brain, and the brain alone (drawn with the things it is wired to)"""
    body, mind = Cell(), Cell()
    brain_keys = {k for k in part.ents if k.split("_")[-1] in BRAIN}
    near = {k for a, _, b, _ in part.wires if a in brain_keys or b in brain_keys for k in (a, b)}
    for k, e in part.ents.items():
        if k not in brain_keys:
            body.add(k, e["name"], e["x"], e["y"], e["d"], **e["kw"])
        if k in near:
            mind.add(k, e["name"], e["x"], e["y"], e["d"], **e["kw"])
    for w in part.wires:
        if w[0] in body.ents and w[2] in body.ents:
            body.wires.append(w)
        elif w[0] in mind.ents and w[2] in mind.ents:
            mind.wires.append(w)
    return body, mind


def at(page, x, y):
    """page n of the genome's cells, its deployer on the absolute tile x,y"""
    c, o, _ = {1: miner(1, "iron-ore"), 2: smelter(2, "iron-ore", "iron-plate"), 3: miner(3, "copper-ore")}[page]
    return Cell().merge(c, x - o[0], y - o[1], f"p{page}_")


def stem(page=0, bill=None, cut=None, low=None, wait=WAIT, over=False):
    """the meristem as it stands while it waits for `bill` to lay `page`; `cut` is a box x, y, w, h (both sizes odd) its
    second deployer, the knife, orders out (a fifth number: only the hands in it); `low`: it also goes on when the stock of any of these has sunk under a number"""
    c = Cell()
    x, y = STEM
    c.add("s_dep", "blueprint-deployer", x, y)
    c.add("s_say", "constant-combinator", x + 1, y, **constant(dict(P=page, D=wait, **({"U": 1} if over else {}))))
    # each condition looks at the stock's green wire; the count comes back on the red one
    calm = [("G", "<", 60, "green")]
    ways = [[(i, ">=", n, "green") for i, n in sorted((bill or {}).items())]] if bill is not None else []
    ways += [[(i, "<", n, "green")] for i, n in (low or {}).items()]
    ways = ways or [[("G", ">", 100000, "green")]]                       # nothing to wait for: never
    conds = [("or",) * (j > 0 and k == 0) + q for j, w in enumerate(ways) for k, q in enumerate(w + calm)]
    d = decider(conds, count=True)
    for o in d["control_behavior"]["decider_conditions"]["outputs"][:1]:
        o["networks"] = {"red": True, "green": False}
    c.add("s_if", "decider-combinator", x + 2, y, E, **d)
    c.add("s_eye", "area-scanner", x, y + 2, **scanner(-46, -2, 71, 60))
    c.add("s_knife", "blueprint-deployer", x, y + 3)
    order = dict(X=cut[0] + cut[2] // 2 - x, Y=cut[1] + cut[3] // 2 - y - 3, W=cut[2], H=cut[3], **({"I": 1} if len(cut) > 4 else {})) if cut else {}
    c.add("s_cut", "constant-combinator", x + 1, y + 3, **constant({**order, "deconstruction-planner": 1} if cut else {}))
    c.green("s_knife", "s_cut")
    c.add("s_pole", M, x + 1, y + 1)
    c.add("s_near", M, 8, 11)
    c.add("s_port", "roboport", 6, 6, control_behavior={"read_items_mode": 1})
    c.copper("s_pole", "s_near")
    c.green("s_port", "s_if", "s_eye")
    c.wire("s_if", OGREEN, "s_dep", GREEN)
    c.green("s_dep", "s_say")
    c.wire("s_if", ORED, "s_if", RED)
    c.red("s_dep", "s_pole")
    return c


def nerve():
    """the red wire that hands the genome from the meristem to every root"""
    c = Cell()
    def p(x, y):
        if f"{x},{y}" not in c.ents:
            c.add(f"{x},{y}", M, x, y)
        return f"{x},{y}"
    def line(*pts, copper=False):
        k = [p(*a) for a in pts]
        for a, b in zip(pts, pts[1:]):
            assert (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= 81, (a, b)
        c.red(*k)
        if copper:
            c.copper(*k)
    line((11, 10), (3, 10), (0, 13), (-7, 13), (-9, 21), (-16, 21), (-23, 21), (-31, 22), (-32, 30), (-40, 30), copper=False)
    c.copper("11,10", "3,10", "0,13"), c.copper("-7,13", "-9,21", "-16,21", "-23,21")
    line((11, 10), (14, 14), (14, 18), (11, 25), (11, 33), (11, 41), (11, 47), (4, 51), (0, 51), (-7, 51))
    line((0, 51), (4, 58), (4, 66), (-1, 69), (-8, 69))
    line((11, 47), (13, 48), (20, 48), (26, 48), (33, 49), (40, 49))
    line((11, 33), (9, 35), (1, 35)), line((11, 33), (17, 35), (26, 35), (33, 35))
    return c


REDS = {"plastic-bar": 20, "copper-cable": 40, "electronic-circuit": 20}
ENGINE = ("engine-unit", {"steel-plate": 10, "iron-gear-wheel": 10, "pipe": 20}, 50)
BLUE = ("chemical-science-pack", {"advanced-circuit": 12, "engine-unit": 8, "sulfur": 4}, 30)
# the hands of the benches 0 and 4, that change their trade often: taken away before the change, laid anew with it
HANDS, HANDS0, HANDS4, HANDS5 = (0, 22, 1, 5, 1), (0, 22, 1, 3, 1), (0, 25, 1, 3, 1), (-5, 25, 1, 3, 1)
POLES = ("medium-electric-pole", {"steel-plate": 24, "iron-stick": 48, "copper-cable": 40}, 90)      # what the bench does between laps
STEEL = ("steel-chest", {"steel-plate": 40}, 20)
CHESTS = ("passive-provider-chest", {"steel-chest": 10, "electronic-circuit": 15, "advanced-circuit": 5}, 16)
AM2 = {"assembling-machine-1": 4, "steel-plate": 10, "electronic-circuit": 15, "iron-gear-wheel": 25}
ROBOPORT = ("roboport", {"steel-plate": 45, "iron-gear-wheel": 45, "advanced-circuit": 45}, 2)
FRAMES = ("flying-robot-frame", {"steel-plate": 10, "battery": 20, "electronic-circuit": 30, "electric-engine-unit": 10}, 100)
HEAVY = {"steel-plate": 10, "iron-gear-wheel": 20, "electronic-circuit": 20, "pipe": 20}


def steps():
    """[(name, Cell, {bench: (its new recipe, requests, stock limit)}, box to order out, more to wait for)]"""
    P = seed.parts()
    body, mind = {}, {}
    for n in ("coal", "iron", "copper", "copperore", "labs", "packs"):
        body[n], mind[n] = split(P[n])
    first = {p: split(at(p, x, y)) for p, x, y in ((1, -15, 68), (2, -14, 50), (3, -47, 29))}

    def all_of(*cells):
        c = Cell()
        for i, o in enumerate(cells):
            c.merge(o, pre=f"{i}_")
        return c
    T = {i: (b[2], b[1]) for i, b in enumerate(BENCHES)}
    better = Cell()     # the benches that keep their trade from now on, with better machines
    for i, r in ((0, ENGINE[0]), (1, ENGINE[0]), (2, "advanced-circuit"), (5, BLUE[0]), (7, BLUE[0])):
        x, y = bench_at(i)
        better.add(f"am{i}", "assembling-machine-2", x + 2, y, recipe=r)
    for n in ("wafer", "cablemaker"):       # and the makers of circuits
        for k, e in P[n].ents.items():
            if e["name"] == "assembling-machine-1":
                better.add(f"{n}_{k}", "assembling-machine-2", e["x"], e["y"], recipe=e["kw"]["recipe"])
    out = [
        ("ground", all_of(first[1][0], first[2][0], first[3][0]), {}),
        ("works", all_of(P["wafer"], P["makers"], P["kiln"], P["cablemaker"]), {}),
        ("minds of the iron", all_of(nerve(), first[1][1], first[2][1]), {}),
        ("minds of the rest", all_of(first[3][1], mind["coal"], mind["copper"], P["steel"]), {1: T[9]}),
        ("packs", all_of(body["packs"], mind["packs"]), {}),
        ("minds of the labs", all_of(mind["labs"]), {0: T[11]}),
        ("port east", all_of(P["east"]), {}),
        ("port west, pipes", all_of(P["westport"], P["pipes"]), {}),
        ("coal B", all_of(P["bcoal"]), {5: T[10]}, (-20, 58, 5, 5)),   # the packs organ feeds the labs by now, so the red bench is free;      # the old western port goes
        ("iron B", all_of(P["biron"]), {}),
        ("steel", all_of(P["bsteel"]), {}, (59, -10, 3, 7)),       # the furnace works go, bricks come there
        ("bench 2: jacks", Cell(), {2: ("pumpjack", HEAVY, 3)}, (15, 45, 1, 1)),   # the first steel chest goes to the plastic
        ("wells, bricks", all_of(P["wells"], P["bricks"]), {2: ("chemical-plant", HEAVY, 2)}, (9, 43, 1, 3)),   # the red packs' requester goes to the oil
        ("bench 2: refinery", Cell(), {2: ("oil-refinery", dict(HEAVY, **{"stone-brick": 10}), 1)}, None, {"chemical-plant": 2}),
        ("oil", all_of(P["oil"]), {}),
        ("red circuits, engines", all_of(P["coaltap2"]), {2: ("advanced-circuit", REDS, 100), 1: ENGINE, 7: ("assembling-machine-2", AM2, 54)}, None, {"plastic-bar": 10}),
        # the second generation of the packs organ: laid over its first cell, and from there cell by cell
        ("packs II", Cell().merge(flower2(territory.PACKS2, linked=False)[0], 22, 36, "ii_"), {}, None, {"assembling-machine-2": 50}),       # 39 for the packs, 10 for the benches after
        ("blue packs", all_of(P["blue"]), {5: BLUE, 7: BLUE, 4: ("advanced-circuit", REDS, 100), 0: ENGINE}, None,
         {"advanced-circuit": 6, "engine-unit": 4, "sulfur": 2}),
        # both stocks full: one maker of each is enough, and the other bench is free. The recipe works once
        # construction-robotics is known
        ("benches II", better, {}, HANDS, {"advanced-circuit": 95, "engine-unit": 48, "assembling-machine-2": 10}),
        ("roboports", Cell(), {4: ROBOPORT, 0: POLES}),
        ("territory", all_of(P["territory"]), {}, None, {"decider-combinator": 9, "constant-combinator": 9, "area-scanner": 10}),
        # fifty robots of the kit carry everything: the base must make its own. A roboport of its own in stock is the sign
        # that construction-robotics is known
        ("a roboport is made", Cell(), {}, None, {"roboport": 1}),
        ("rest 2", Cell(), {}, HANDS),
        ("chests and plants", Cell(), {0: STEEL, 4: ("chemical-plant", HEAVY, 3)}),
        ("bench 4: refinery", Cell(), {4: ("oil-refinery", dict(HEAVY, **{"stone-brick": 10}), 1)}, HANDS0, {"steel-chest": 12, "chemical-plant": 3}),
        ("provider chests", Cell(), {0: CHESTS}, None, {"oil-refinery": 1}),
        ("rest 3", Cell(), {}, HANDS4, {"passive-provider-chest": 6}),
        ("bench 4: tanks", Cell(), {4: ("storage-tank", {"iron-plate": 40, "steel-plate": 10}, 3)}),
        ("give up a bench", Cell(), {}, (-1, 25, 1, 1), {"storage-tank": 3}),        # the works need a requester chest
        ("robot works", Cell().merge(robots.works(), pre="rw_"), {}, HANDS0),
        ("poles", Cell(), {0: POLES}, None, {"electric-engine-unit": 1, "battery": 2}),
        # a roboport and its ten robots take 65 red circuits: growth goes before science now
        ("rest 4", Cell(), {}, (-15, 25, 1, 3, 1)),
        ("bench 7: red circuits", Cell(), {7: ("advanced-circuit", REDS, 400), 2: ("advanced-circuit", REDS, 400)}),
        ("iron C", all_of(P["ciron"]), {}),          # the first row is dug out by minute 400
    ]
    return P, body, out


def bills():
    """what each step adds that does not stand yet"""
    P, body, S = steps()
    stands = {}
    for n in ("kit", "grid", "trunk", "west", "stone", "coalnorth", "labfeed"):
        for e in P[n].ents.values():
            stands[e["x"], e["y"]] = e["name"]
    for c in (*body.values(), stem()):
        if c is not body["packs"]:
            for e in c.ents.values():
                stands[e["x"], e["y"]] = e["name"]
    out = []
    for name, c, trades, *more in S:
        cut, gate = (more + [None, None])[:2]
        b = {}
        for e in c.ents.values():
            k = (e["x"], e["y"])
            if stands.get(k) != e["name"]:
                b[e["name"]] = b.get(e["name"], 0) + 1
                stands[k] = e["name"]
        if name == "coal B":     # its own bench makes them from now on; the packs row may have eaten the kit's last
            b.pop("underground-belt", None)
        for n, v in (gate or {}).items():    # a page may also wait for a thing it does not lay
            b[n] = max(b.get(n, 0), v)
        out.append((name, c, trades, b, cut))
    return out


def benches(c, trade, bill, changed=(), rest=(), better=()):
    """redraw the mall for a bill: the wants of the wired benches, the stock limits of the others"""
    for i, items in MAKES.items():
        x, y = bench_at(i)
        want = {n: max(KEEP.get(n, 0), bill.get(n, 0)) for n in items}
        c.add(f"want{i}", "constant-combinator", x, y + 1, **constant({k: v for k, v in want.items() if v}))
    for i, (rec, need, *lim) in trade.items():
        if i in AUTO or i == 8:
            continue
        x, y = bench_at(i)
        n = max({r: LIMIT.get(k, 0) for k, (_, _, r, _) in enumerate(BENCHES)}.get(rec, 0), int(bill.get(rec, 0) * 1.2))
        n = {"electronic-circuit": 150, "transport-belt": max(150, n)}.get(rec, n)
        n = max([n] + lim)
        if i in rest and i not in changed:   # about to change its trade: it stops, so that no hand is caught holding the old thing
            c.add(f"out{i}", "inserter", x + 1, y + 2, E, **stock_below(rec, -1000))
        elif i in changed:
            am = "assembling-machine-2" if i in better else "assembling-machine-1"
            b = bench({}, need, rec, hand=True, bar=20, limit=(rec, n), am=am)   # room beside the leftovers of the old trade
            del b.ents["pole"]
            c.merge(b, x, y, f"bench{i}_")
        else:
            c.add(f"out{i}", "inserter", x + 1, y + 2, E, **stock_below(rec, n))


# After the tape the meristem goes round: trades for one bench, which makes poles otherwise, turn by turn, a rest after
# each so that no hand is caught. (name, {bench: trade}, what must lie in stock before the next page)
BETTER = (0, 1, 2, 5, 7)      # benches with assemblers 2 from page 28 on
LAP = [("rest", {}, {}),
       ("steel chests", {0: STEEL}, {"steel-chest": 16}),
       ("rest", {}, {}),
       ("provider chests", {0: CHESTS}, {"passive-provider-chest": 12}),
       ("rest", {}, {}),
       ("turrets", {0: ("gun-turret", {"iron-plate": 40, "copper-plate": 20, "iron-gear-wheel": 20}, 40)}, {"gun-turret": 34}),
       ("rest", {}, {}),
       ("magazines", {0: ("firearm-magazine", {"iron-plate": 60}, 380)}, {"firearm-magazine": 320}),
       ("rest", {}, {}),
       ("home guard", {}, {}),      # drawn again every lap: what biters took comes back, and every turret gets ten magazines more
       ("rest", {}, {}),
       ("poles", {0: POLES}, {"medium-electric-pole": 50}),
       ("rest", {}, {}),
       ("roboports", {0: (*ROBOPORT[:2], 8)}, {"roboport": 6}),
       ("rest", {}, {}),
       ("robot frames", {0: FRAMES}, {"flying-robot-frame": 50}),
       ("rest", {}, {}),
       ("builders", {0: ("construction-robot", {"flying-robot-frame": 10, "electronic-circuit": 20}, 16)}, {"construction-robot": 14}),
       ("rest", {}, {}),
       ("robots", {0: ("logistic-robot", {"flying-robot-frame": 10, "advanced-circuit": 20}, 60)}, {"logistic-robot": 36}),
       ("rest", {}, {}),
       ("poles", {0: POLES}, {"medium-electric-pole": 50}),
       # frames take longest: from the first lap on they have the bench of the blue packs as well (by then `logistic-robotics`
       # is known, for the page of the robots waits for it). Growth goes before science
       ("rest 5", {}, {}),
       ("frames, bench 5", {5: FRAMES}, {}),
       ("wait", {}, {})]
# what the territory takes may keep a stock from ever reaching its number: these pages also end when the raw thing is spent
GUARD = [(-25, -20), (-25, -24), (10, -37), (-62, 13), (-62, 18), (-62, 23), (6, 84)]      # posts of four turrets round the home: the oil, the north, the west (where m15 was overrun), the south
SPENT = {"roboports": {"advanced-circuit": 1}, "provider chests": {"steel-chest": 1}, "builders": {"flying-robot-frame": 34}, "robots": {"flying-robot-frame": 1}}
LOW = {"passive-provider-chest": 6, "gun-turret": 5, "logistic-robot": 5, "construction-robot": 2, "roboport": 1}


def program():
    """the pages FIRST, FIRST+1, ... and the first bill"""
    B = bills()
    trade = {i: (b[2], b[1]) for i, b in enumerate(BENCHES) if i in (0, 1, 2, 4, 5, 7)}
    pages = []
    loop = FIRST + len(B)
    assert loop == territory.LOOP, loop
    guard = Cell()
    for i, (x, y) in enumerate(GUARD):
        guard.merge(prospect.post(), x, y, f"guard{i}_")
    turns = [(f"loop: {n}", guard if n == "home guard" else Cell(), t, w, {"rest": HANDS0, "rest 5": HANDS5}.get(n)) for n, t, w in LAP]
    for k, (name, c, trades, _, cut) in enumerate(B + turns):
        nxt = B[k + 1][3] if k + 1 < len(B) else STANDING
        p = Cell()
        p.merge(c, pre="o_")
        trade.update(trades)
        coming = B[k + 1:k + 3] if k < len(B) else (B + turns)[k + 1:k + 3]
        benches(p, trade, nxt, trades, [i for b in coming for i in b[2]], BETTER if FIRST + k > 28 else ())
        if k + 1 < len(B):
            q = stem(FIRST + k + 1, nxt, cut, over=B[k + 1][0].endswith("II"), wait=1800 if cut else WAIT)      # the robots need a while with what is ordered out
        elif k + 1 == len(B):   # the lap begins
            q = stem(loop, {}, cut)
        elif k + 1 < len(B) + len(turns):
            q = stem(FIRST + k + 1, turns[k - len(B)][3], cut, low=SPENT.get(name[6:]), wait=1800 if cut or name[6:] in SPENT else WAIT)
        else:               # and the last of the lap names the first again, once something runs short
            q = stem(loop, low=LOW)
        for key, e in q.ents.items():           # the brain is drawn again whole
            same = p.taken.get((e["x"], e["y"]))
            assert same is None or p.ents[same]["name"] == e["name"], (name, key, same)
        p.merge(q)
        pages.append(p.page(f"{FIRST+k} {name}", STEM))
    return pages + territory.pages(), B[0][3]


if __name__ == "__main__":
    B = bills()
    made = {n for v in MAKES.values() for n in v} | {b[2] for b in BENCHES}
    for i, (n, c, t, b, _) in enumerate(B):
        print(FIRST + i, n, len(c.ents), b, "| trades", {k: v[0] for k, v in t.items()}, "| NOT MADE" if set(b) - made - KIT else "", set(b) - made - KIT)
    pages, first = program()
    print("genome", len(encode(genome(pages))), "characters")
