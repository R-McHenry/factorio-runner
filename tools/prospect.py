"""Territory that prospects: the roboport cell of lattice.py with four more brains. Each looks at one site beside an arm;
where there is ore it plants the first tile of flood.py, which then covers the patch by itself. One book, nine pages:
1 the cell, 2-5 the mining tile for its four sides, 6-9 the tile as an arm plants it. Free bench: python prospect.py [MINUTES]
"""
import json, os, sys
from cells import *
import flood, lattice
M = "medium-electric-pole"
SITES = dict(e=(13, 1, (16, 0)), s=(1, 13, (0, 16)), w=(-19, 1, (-16, 0)), n=(1, -19, (0, -16)))   # tile's corner, the arm's pole


NEAR = 72                  # a nest within so many tiles calls for a post
POST = {"gun-turret": 4, "firearm-magazine": 40}


def post():
    """four turrets by the port, each with ten magazines the robots bring"""
    c = Cell()
    for x in (0, 2):
        for y in (0, 2):
            c.add(f"t{x}{y}", "gun-turret", x, y, items=[{"id": {"name": "firearm-magazine"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": 10}]}}])
    return c


def cell(page=1, find=6, guard=None, first=True, more={}):
    """page: its own; find: the first of the four pages that plant a mine; guard: the page of the post, or none.
    first: only one port may put the stock on the long red wire, for the wire adds up what many put there"""
    n = 9 if guard else 8
    c = lattice.cell(page, bill={"roboport": 1, M: 14, "blueprint-deployer": n, "constant-combinator": n, "decider-combinator": n, "area-scanner": n + bool(guard), **more})
    c.add("p2", M, 0, -7), c.copper("mid", "p2"), c.red("mid", "p2")
    last = "nif"               # the stock goes on from brain to brain: the port itself is out of a wire's reach
    for i, (k, (x, y, _)) in enumerate(SITES.items()):
        r = -6 - i
        d, a, e, f = k + "Pdep", k + "Psay", k + "Peye", k + "Pif"
        c.add(d, "blueprint-deployer", 1, r), c.add(a, "constant-combinator", 2, r, **constant(dict(X=x - 1, Y=y - r, P=find + i, C=1, D=300)))
        c.add(e, "area-scanner", 5, r, **scanner(x - 5, y - r, flood.TW, flood.TH))
        conds = []
        for j, o in enumerate(flood.ORES):
            g = [(o, ">=", 3000, "green"), ("N", "=", 0), ("B", "=", 0)] + [(n, ">=", v, "red") for n, v in flood.BILL.items()]
            conds += [("or",) + g[0]] + g[1:] if j else g
        c.add(f, "decider-combinator", 3, r, E, **decider(conds, count=True))
        c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
        c.wire(f, GREEN, e, GREEN), c.wire(f, OGREEN, f, GREEN), c.wire(f, OGREEN, d, GREEN), c.green(d, a)
        c.wire(f, RED, last, RED), c.red(d, "p2")
        last = f
    if first:
        c.red("port", "mid")   # the tiles read the stock off the same wire that hands down the genome
    if guard:                  # turrets where a nest is near; again when one is lost
        d, a, f = c.add("Gdep", "blueprint-deployer", 1, -10), c.add("Gsay", "constant-combinator", 2, -10, **constant(dict(X=8, Y=4, P=guard, C=1, D=300))), "Gif"
        c.add("Geye", "area-scanner", 5, -10, **scanner(4, 4, 4, 4)), c.add("Gfar", "area-scanner", 6, -10, **scanner(-6 - NEAR, 10 - NEAR, 2 * NEAR, 2 * NEAR, nests=True))
        c.add(f, "decider-combinator", 3, -10, E, **decider([("E", ">", 0, "green"), ("N", "<", 4, "green"), ("G", "=", 0, "green"), ("B", "=", 0, "green")]
                                                            + [(n, ">=", v, "red") for n, v in POST.items()], count=True))
        c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
        c.wire(f, GREEN, "Geye", GREEN), c.green("Geye", "Gfar"), c.wire(f, OGREEN, f, GREEN), c.wire(f, OGREEN, d, GREEN), c.green(d, a)
        c.wire(f, RED, last, RED), c.red(d, "p2")
    return c


def genome():
    return book([cell(first=False).page("territory")] + [flood.tile(i, base=2).page("ore " + flood.SIDES[i][0]) for i in range(4)]
                + [flood.tile(base=2, before=(p[0] - x, p[1] - y)).page("find " + k) for k, (x, y, p) in SITES.items()], "prospector")


if __name__ == "__main__":
    from g import G
    minutes = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    g = G("b9", fresh=True)
    x0, y0 = 90, -40
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{40,20}},9) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end F.worker_robots_speed_modifier=3 rcon.print(1)""")
    print(g.lay(encode(cell().page("cell")), x0, y0, ghosts=False), "things a cell; genome", len(encode(genome())), "characters")
    print(g.lua(f"""local S=game.surfaces.nauvis S.create_entity{{name='electric-energy-interface',position={{{x0}+10,{y0}-3}},force='player'}}
      local r=S.find_entities_filtered{{name='roboport',position={{{x0}+3,{y0}+3}}}}[1] r.insert{{name='construction-robot',count=300}}
      for i,n in ipairs{{'roboport','medium-electric-pole','blueprint-deployer','constant-combinator','decider-combinator','area-scanner','electric-mining-drill','passive-provider-chest'}} do
        for k=0,2 do S.create_entity{{name='storage-chest',position={{{x0}+6+i,{y0}+4.5+k}},force='player'}}.insert{{name=n,count=2400}} end end rcon.print(r.get_item_count('construction-robot'))"""))
    g.genome(x0 + 1, y0 - 2, encode(genome()))
    rows = []
    for m in range(minutes):
        g.run(1)
        rows.append(g.j("""(function() local S=game.surfaces.nauvis local o={t=game.tick/3600,ports=S.count_entities_filtered{name='roboport',force='player'},drills=S.count_entities_filtered{name='electric-mining-drill',force='player'},on={}}
          for _,d in pairs(S.find_entities_filtered{name='electric-mining-drill',force='player'}) do local t=d.mining_target if t then o.on[t.name]=(o.on[t.name] or 0)+1 end end return o end)()"""))
        print(m + 1, rows[-1]["ports"], rows[-1]["drills"], rows[-1]["on"], flush=True)
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "prospect.json"), "w"))
    g.g.save("end")
