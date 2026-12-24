"""Power that grows with the need. Free bench: `python solar.py`.

A territory cell (lattice.py) filled with solar panels and accumulators. Its four brains read one accumulator of their own
cell: only a cell whose batteries have once been half full (the latch) and now stand under LOW % counts the ticks. The four sides
have four patiences, so a short dip lays one cell and a long dark night lays four: the field answers in proportion.
"""
import json, os
from cells import *
import lattice
SUB, PAN, ACC, M = "substation", "solar-panel", "accumulator", lattice.M
LOW, PATIENCE = 30, dict(e=600, s=5000, w=9400, n=13800)


def cell(first=False):
    c = lattice.cell()
    taken = {(0, r * s) for r in (8, 16, 24, 32) for s in (1, -1)} | {(r * s, 0) for r in (8, 16, 24, 32) for s in (1, -1)}
    taken |= {(x, y) for x in range(-1, 8) for y in range(-7, 6)}
    taken |= {(-24, 0), (0, -24)}
    if first:
        taken |= {(x, y) for x in range(6, 17) for y in range(0, 6)}       # chests of the bench
    last = "mid"
    grid = [(x, y) for x in (-4, -20, 12) for y in (-4, -20, 12)]
    for i, (x, y) in enumerate(grid):
        c.add(f"s{i}", SUB, x, y)
        taken |= {(x + a, y + b) for a in (0, 1) for b in (0, 1)}
    c.copper("mid", "s0")
    for i, a in enumerate(grid):            # a tree over the nine
        if i:
            j = next(j for j, b in enumerate(grid[:i]) if abs(a[0] - b[0]) + abs(a[1] - b[1]) in (16,))
            c.copper(f"s{i}", f"s{j}")
    load, n = [], {PAN: 0, ACC: 0}

    def fits(x, y, k):
        return x + k <= 24 and y + k <= 24 and not any((x + a, y + b) in taken for a in range(k) for b in range(k))

    def take(name, x, y, k):
        taken.update((x + a, y + b) for a in range(k) for b in range(k))
        n[name] += 1
        return c.add(f"{name}{n[name]}", name, x, y)
    own = None
    for y in range(-24, 24):
        for x in range(-24, 24):
            if n[ACC] * 25 >= n[PAN] * 21 and fits(x, y, 3):
                if first and x > 1:
                    load.append((x + 1.5, y + 1.5))
                    taken.update((x + a, y + b) for a in range(3) for b in range(3))
                    continue
                take(PAN, x, y, 3)
            elif fits(x, y, 2) and n[ACC] * 25 < n[PAN] * 21:
                k = take(ACC, x, y, 2)
                if own is None and abs(x + 3) + abs(y + 3) < 9:      # near enough for a wire to the middle
                    own = k
    c.ents[own]["kw"] = {"control_behavior": {"output_signal": sig("A")}}
    # the latch: once half full, for ever awake
    c.add("latch", "decider-combinator", 3, -6, E, **decider([("A", ">=", 50), ("or", "S", ">=", 1)], out="S"))
    c.red("latch", own), c.wire("latch", ORED, "latch", RED), c.wire("latch", RED, "port", RED)
    bill = c.bill()
    for k, p in PATIENCE.items():
        f = c.ents[k + "if"]["kw"]["control_behavior"]["decider_conditions"]
        f["conditions"] += decider([("A", "<", LOW, "red"), ("S", ">=", 1, "red")])["control_behavior"]["decider_conditions"]["conditions"]
        c.ents[k + "say"]["kw"] = constant(dict(X=lattice.SIDES[k][0] - 1, Y=lattice.SIDES[k][1] + 2 + list(lattice.SIDES).index(k), P=1, C=1, D=p))
        f["conditions"] = [q for q in f["conditions"] if q["first_signal"]["name"] not in lattice.BILL] + \
            decider([(i, ">=", v, "red") for i, v in bill.items()])["control_behavior"]["decider_conditions"]["conditions"]
    return c, load


if __name__ == "__main__":
    from g import G
    c, load = cell(True)
    d, _ = cell()
    print(c.bill(), "| a cell:", d.bill(), "| places for load", len(load))
    g = G("sol", fresh=True)
    x0, y0 = 90, -40
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{{x0},{y0}}},9) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end game.map_settings.enemy_expansion.enabled=false
      F.worker_robots_speed_modifier=3 rcon.print(1)""")
    print(g.lay(encode(c.page("solar")), x0, y0, ghosts=False), "things")
    print(g.lua(f"""local S=game.surfaces.nauvis local r=S.find_entities_filtered{{name='roboport',position={{{x0}+3,{y0}+3}}}}[1] r.insert{{name='construction-robot',count=200}}
      for i,n in ipairs{{'roboport','medium-electric-pole','blueprint-deployer','constant-combinator','decider-combinator','area-scanner','solar-panel','accumulator','substation'}} do
        local b=S.create_entity{{name='storage-chest',position={{{x0}+6.5+i,{y0}+2.5}},force='player'}} b.insert{{name=n,count=2400}} end rcon.print(S.count_entities_filtered{{name='accumulator'}})"""))
    g.genome(x0 + 1, y0 - 2, encode(book([d.page("solar", (0, 0))])))
    rows, put = [], 0
    STEPS = {0: 4, 60: 20, 150: 60}             # minute: beacons that draw 480 kW each, day and night
    for m in range(0, 260):
        if m in STEPS:
            for x, y in load[put:STEPS[m]]:
                g.lua(f"game.surfaces.nauvis.create_entity{{name='beacon',position={{{x0}+{x},{y0}+{y}}},force='player'}} rcon.print(1)")
            put = STEPS[m]
        g.run(1)
        r = g.j("""(function() local S=game.surfaces.nauvis local a=S.find_entities_filtered{name='accumulator'} local e,n=0,0 for _,q in pairs(a) do e=e+q.energy n=n+q.electric_buffer_size end
          local b=S.find_entities_filtered{name='beacon'}[1] return {t=game.tick/3600,ports=S.count_entities_filtered{name='roboport'},ghosts=S.count_entities_filtered{type='entity-ghost'},panels=S.count_entities_filtered{name='solar-panel'},
          acc=#a,charge=100*e/n,load=S.count_entities_filtered{name='beacon'}*0.48,fed=b and b.energy/b.electric_buffer_size or 0,dark=S.darkness} end)()""")
        rows.append(r)
        if m % 5 == 4:
            print({k: round(v, 2) for k, v in r.items()}, flush=True)
        json.dump(rows, open(os.path.join(os.path.dirname(__file__), "..", "out", "solar.json"), "w"))
    g.g.save("end")
