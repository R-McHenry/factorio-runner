"""A cell that makes a cell: 48 by 48, with its own mines, furnaces, mall and brains. Free bench: python replicator.py [MINUTES]

The world is made for it: a flat surface with the same ore under every site. Given from outside ("vitamins", as with the
printers that print printers): roboports, requester and provider chests, robots, electricity. All else a cell is made of
it digs, smelts and assembles itself: drills, furnaces, assemblers, inserters, poles, deployers, combinators, scanners.
Goods go by robots, so nothing in the cell needs a belt.
"""
import json, os, sys, math

OLD = "old" in sys.argv     # the first cell: ore, plates and cable all by robot
FAST = "fast" in sys.argv   # no lock on ghosts elsewhere, and three cells' worth of parts wanted in stock instead of one
from cells import *
from organs import bench, stock_below
M, P = "medium-electric-pole", 48
VITAMINS = ("roboport", "requester-chest", "passive-provider-chest")
ROBOTS = {"logistic-robot": 50}
SIDES = dict(e=(P, 0), s=(0, P), w=(-P, 0), n=(0, -P))
ORE = {}      # tile box of each field, relative to the middle pole


def requests(d):
    return {"request_filters": {"sections": [{"index": 1, "filters": [
        {"index": i + 1, "name": n, "quality": "normal", "comparator": "=", "count": k} for i, (n, k) in enumerate(d.items())]}]}}


def drills(c, key, x, y, ore, both=True):
    c.add(key + "a", "electric-mining-drill", x, y, E)
    if both:
        c.add(key + "b", "electric-mining-drill", x + 4, y, W)
    c.add(key + "c", "passive-provider-chest", x + 3, y + 1, bar=4)
    c.add(key + "pole", M, x + 3, y + 2)
    ORE.setdefault(ore, []).append((x, y, 7, 3))


def smelt(c, key, x, y, ore, out, limit):
    """two furnaces about a requester chest, 7 by 4"""
    c.add(key + "r", "requester-chest", x + 3, y, **requests({ore: 20 if ore != "iron-plate" else 30, "coal": 6}))
    c.add(key + "pole", M, x + 3, y + 2)
    for k, fx, ix, d in (("w", x, x + 2, E), ("e", x + 5, x + 4, W)):
        c.add(key + k, "stone-furnace", fx, y)
        c.add(key + k + "i", "inserter", ix, y, d)
        c.add(key + k + "o", "inserter", fx, y + 2, N, **stock_below(out, limit))
        c.add(key + k + "p", "passive-provider-chest", fx, y + 3, bar=6)


def drop(c, key, x, y, ore, out, limit, poles=True):
    """two drills that dig straight into their furnaces, 13 by 3: only coal comes and plates go by robot"""
    c.add(key + "r", "requester-chest", x + 6, y, **requests({"coal": 6}))
    c.add(key + "p", "passive-provider-chest", x + 6, y + 1, bar=8)
    if poles:           # one row of them serves two units
        c.add(key + "polew", M, x + 4, y + 2), c.add(key + "polee", M, x + 8, y + 2)
    for k, dx, fx, ix, d in (("w", 0, 3, 5, E), ("e", 10, 8, 7, W)):
        c.add(key + k + "d", "electric-mining-drill", x + dx, y, d)
        c.add(key + k, "stone-furnace", x + fx, y)
        c.add(key + k + "i", "inserter", x + ix, y, d)              # picks up from the middle column
        c.add(key + k + "o", "inserter", x + ix, y + 1, W if d == E else E, **stock_below(out, limit))
        ORE.setdefault(ore, []).append((x + dx, y, 3, 3))


def twin(c, key, x, y, limit):
    """cable machine handing on to a circuit machine, 11 by 3"""
    c.add(key + "cr", "requester-chest", x, y, **requests({"copper-plate": 30})), c.add(key + "ci", "inserter", x + 1, y, W)
    c.add(key + "c", "assembling-machine-1", x + 2, y, recipe="copper-cable")
    for j in range(2):
        c.add(key + f"h{j}", "inserter", x + 5, y + j, W)
    for i, (a, b) in enumerate(((1, 1), (5, 2), (9, 2))):
        c.add(key + f"pole{i}", M, x + a, y + b)
    c.add(key + "e", "assembling-machine-1", x + 6, y, recipe="electronic-circuit")
    c.add(key + "ir", "requester-chest", x + 10, y, **requests({"iron-plate": 20})), c.add(key + "ii", "inserter", x + 9, y, E)
    c.add(key + "o", "inserter", x + 9, y + 1, W, **stock_below("electronic-circuit", limit)), c.add(key + "op", "passive-provider-chest", x + 10, y + 1, bar=4)


D_ITEMS = ("assembling-machine-1", "electric-mining-drill", "inserter", "blueprint-deployer")
E_ITEMS = ("constant-combinator", "decider-combinator", "area-scanner", "arithmetic-combinator")


def body(want):
    c = Cell()
    c.add("mid", M, 0, 0)
    for k, (sx, sy) in SIDES.items():
        last = "mid"
        for r in (8, 16, 24):
            p = c.add(f"p{k}{r}", M, sx // P * r, sy // P * r)
            c.copper(last, p), c.red(last, p)
            last = p
    if OLD:
        # mines in the north-east, 21 by 21
        kinds = ["iron-ore"] * 4 + ["copper-ore"] * 2 + ["coal", "stone", "iron-ore"]
        for i, o in enumerate(kinds):
            drills(c, f"d{i}", 2 + 7 * (i % 3), -22 + 4 * (i // 3), o)
        # furnaces in the south-east
        jobs = [("iron-ore", "iron-plate", 400)] * 6 + [("copper-ore", "copper-plate", 300)] * 3 + [("iron-plate", "steel-plate", 100)] * 3
        for i, (o, out, lim) in enumerate(jobs):
            smelt(c, f"f{i}", 2 + 7 * (i % 3), 6 + 4 * (i // 3), o, out, lim)
    else:
        for i, (o, out) in enumerate([("iron-ore", "iron-plate")] * 5 + [("copper-ore", "copper-plate")] * 2):
            drop(c, f"g{i}", 2, -22 + 3 * i, o, out, 600, i % 2 == 0)
        drills(c, "coal", 16, -22, "coal"), drills(c, "stone", 16, -18, "stone")
        for i in range(2):
            smelt(c, f"f{i}", 2 + 7 * i, 6, "iron-plate", "steel-plate", 100)
        for i in range(3):
            twin(c, f"t{i}", 2, 11 + 4 * i, 150)
    # the mall in the south-west
    I, C, G_, X, K, S_, ST = "iron-plate", "copper-plate", "iron-gear-wheel", "electronic-circuit", "copper-cable", "steel-plate", "iron-stick"
    fixed = [({I: 40}, G_, 100), ({C: 40}, K, 200), ({I: 20, K: 60}, X, 100), ({I: 20, K: 60}, X, 100), ({"stone": 30}, "stone-furnace", want.get("stone-furnace", 1)),
             ({I: 20}, ST, 60), ({S_: 10, ST: 20, K: 10}, M, want.get(M, 1)), ({I: 40}, G_, 100)]
    if not OLD:
        fixed = [f for f in fixed if f[1] != X] + [({I: 40}, G_, 100)]
    n = 0
    for need, rec, lim in fixed:
        b = bench({}, need, rec, hand=True, bar=4, limit=(rec, lim))
        c.merge(b, -22 + 6 * (n % 3), 2 + 4 * (n // 3), f"m{n}_")
        n += 1
    c.add("neg", "arithmetic-combinator", -3, 3, W, control_behavior={"arithmetic_conditions": {
        "first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": -1, "operation": "*",
        "output_signal": {"type": "virtual", "name": "signal-each"}}})
    last = None
    for items, need in ((D_ITEMS, {I: 60, G_: 40, X: 30}), (D_ITEMS, {I: 60, G_: 40, X: 30}), (E_ITEMS, {X: 30, K: 30})):
        b = bench({k: want[k] for k in items if want.get(k)}, need, bar=8)
        c.merge(b, -22 + 6 * (n % 3), 2 + 4 * (n // 3), f"m{n}_")
        if last:
            c.red(last, *(["m7_pole", "m6_pole"] if n == 9 else []), f"m{n}_pole")
        else:
            c.wire("neg", ORED, "m2_pole", RED), c.red("m2_pole", "m5_pole", *(["m8_pole"] if n > 8 else []), f"m{n}_pole") if n != 8 else c.red("m2_pole", "m5_pole", "m8_pole")
        last = f"m{n}_pole"
        n += 1
    for e in c.ents.values():
        if e["name"] == "fast-inserter":      # nothing in the cell makes those
            e["name"] = "inserter"
    # the middle: port, the eye that tells every cell of ghosts, and the gate from the long wire to the cell's own
    # a cell brings its own carriers: without them the 26 cells of the first try shared 200 robots, and none was ever free
    c.add("port", "roboport", 1, 1, control_behavior={"read_items_mode": 1}, items=[
        {"id": {"name": n}, "items": {"in_inventory": [{"inventory": 1, "stack": 6 - i, "count": k}]}} for i, (n, k) in enumerate(ROBOTS.items())])
    c.red("port", "neg")
    c.add("watch", "area-scanner", -2, -2, **scanner(-24, -24, P + 4, P + 4))
    c.red("watch", "mid")
    c.add("busy", "decider-combinator", -4, -2, W, **decider([("G", ">", 0)], out="L"))
    c.red("busy", "mid")
    c.wire("busy", ORED, "port", RED)
    for a, ca, b, cb in c.wires:       # a wire that is too long is silently left out by the game
        d = math.dist(*[(c.ents[k]["x"], c.ents[k]["y"]) for k in (a, b)])
        assert d <= 9.5, (a, b, d)
    return c


def cell():
    """the cell carries four brains that wait for its own bill, so the bill is found by drawing it twice"""
    want = {k: 1 for k in D_ITEMS + E_ITEMS + ("stone-furnace", M)}
    for _ in range(2):
        c = body({k: v * 3 for k, v in want.items()} if FAST else want)
        for i, (k, (sx, sy)) in enumerate(SIDES.items()):
            y = -5 - i
            d, a, e, f = k + "dep", k + "say", k + "eye", k + "if"
            c.add(d, "blueprint-deployer", -2, y)
            c.add(a, "constant-combinator", -3, y, **constant(dict(X=sx + 2, Y=sy - y, P=1, C=1, D=300, S=400)))
            c.add(e, "area-scanner", -4, y, **scanner(sx + 4 - 4, sy - y - 6, 12, 12))
            conds = [(n, ">=", v, "red") for n, v in want.items()] + ([] if FAST else [("L", "=", 0, "red")]) + [("N", "=", 0, "green"), ("B", "=", 0, "green")]
            c.add(f, "decider-combinator", -6, y, W, **decider(conds, count=True))
            c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
            c.wire(f, RED, "port", RED), c.wire(f, GREEN, e, GREEN), c.wire(f, OGREEN, f, GREEN), c.wire(f, OGREEN, d, GREEN)
            c.green(d, a), c.red(d, "mid")
        c.add("lamp", M, -5, -3)
        # every pole joins the nearest one that already hangs on the middle
        P_ = {k: (e["x"], e["y"]) for k, e in c.ents.items() if e["name"] == M}
        done = {k for k in P_ if k == "mid" or k[0] == "p" and k[2:].isdigit()}
        while len(done) < len(P_):
            r, a, b = min((math.dist(P_[a], P_[b]), a, b) for a in P_ if a not in done for b in done)
            assert r <= 9, (a, b, r)
            c.copper(a, b), done.add(a)
        want = c.bill()
    return c, want


if __name__ == "__main__":
    from g import G
    c, bill = cell()
    print(len(c.ents), "things a cell", bill)
    s = encode(book([c.page("cell")], "replicator"))
    print("genome", len(s), "characters")
    if len(sys.argv) < 2:
        raise SystemExit
    minutes, R = int(sys.argv[1]), 4
    g = G("rep2" if FAST else "rep", fresh=True)
    fields = " ".join(f"o('{n}',{x},{y},{w},{h})" for n, v in ORE.items() for x, y, w, h in sorted(set(v)))
    g.lua(f"""local F=game.forces.player F.research_all_technologies() game.map_settings.pollution.enabled=false
      local S=game.create_surface('tiled',{{default_enable_all_autoplace_controls=false,property_expression_names={{elevation=10000}},autoplace_settings={{entity={{treat_missing_as_default=false}},decorative={{treat_missing_as_default=false}}}},starting_area=0}})
      S.always_day=true S.request_to_generate_chunks({{0,0}},{math.ceil((R+.6)*1.5)}) S.force_generate_chunk_requests() rcon.print(1)""")
    g.lua(f"""local S=game.surfaces.tiled for cx=-{R},{R} do for cy=-{R},{R} do local function o(n,x,y,w,h) for i=0,w-1 do for j=0,h-1 do
      S.create_entity{{name=n,position={{cx*{P}+x+i+.5,cy*{P}+y+j+.5}},amount=100000}} end end end {fields} end end rcon.print(1)""")
    g.text(encode(c.page("cell")))
    print(g.lua(f"""local S=game.surfaces.tiled local i=game.create_inventory(1) i[1].import_stack(table.concat(_G.T))
      local m=i[1].build_blueprint{{surface=S,force='player',position={{.5,.5}},build_mode=defines.build_mode.forced,raise_built=true}}
      for pass=1,3 do for _,q in pairs(m) do if q.valid then q.silent_revive{{raise_revive=true}} end end end
      local w=0 for _,t in pairs(S.find_tiles_filtered{{area={{{{-220,-220}},{{220,220}}}},collision_mask='water_tile'}}) do w=w+1 end
      S.create_entity{{name='electric-energy-interface',position={{-2,-11}},force='player'}}
      local r=S.find_entities_filtered{{name='roboport'}}[1] r.insert{{name='construction-robot',count=150}} r.insert{{name='logistic-robot',count=350}}
      F=game.forces.player F.worker_robots_speed_modifier=2 F.worker_robots_storage_bonus=3
      for i,n in ipairs{{'roboport','requester-chest','passive-provider-chest','logistic-robot'}} do for k=0,3 do local b=S.create_entity{{name='passive-provider-chest',position={{-15.5+i,-10.5-k}},force='player'}} b.insert{{name=n,count=2400}} end end
      rcon.print(#m..' laid, ghosts left '..S.count_entities_filtered{{type='entity-ghost'}}..', water '..w)"""))
    g.text(s)
    print("genome in:", g.lua("rcon.print(tostring(remote.call('seed','import',-2,-5,table.concat(_G.T),'tiled')))"))
    rows = []
    for m in range(0, minutes, 2):
        g.run(2)
        rows.append(g.j("""(function() local S,F=game.surfaces.tiled,game.forces.player local w=F.logistic_networks.tiled[1] local h={} for _,n in pairs{'iron-plate','copper-plate','steel-plate','coal','stone','iron-ore','copper-ore','iron-gear-wheel','electronic-circuit','assembling-machine-1','electric-mining-drill','inserter','stone-furnace','medium-electric-pole','decider-combinator','blueprint-deployer','area-scanner','constant-combinator'} do h[n]=w.get_item_count(n) end
          return {t=game.tick/3600,cells=S.count_entities_filtered{name='roboport'},ghosts=S.count_entities_filtered{type='entity-ghost'},drills=S.count_entities_filtered{name='electric-mining-drill'},ams=S.count_entities_filtered{name='assembling-machine-1'},have=h,laid=remote.call('seed','count')} end)()"""))
        r = rows[-1]
        print(m + 2, "free robots", g.lua("local w=game.forces.player.logistic_networks.tiled[1] rcon.print(w.available_logistic_robots..'/'..w.all_logistic_robots)"), "cells", r["cells"], "ghosts", r["ghosts"], "drills", r["drills"], "ams", r["ams"], " ".join(f"{k[:9]}{v}" for k, v in r["have"].items()), flush=True)
        json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "replicator_fast.json" if FAST else "replicator.json"), "w"))
    g.g.save("end")
