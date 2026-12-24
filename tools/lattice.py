"""Territory: one cell, a roboport with four brains, one for each side. Free bench: `python lattice.py [MINUTES]`.

Step 48 both ways, so neighbours share their outermost pole: the same page laid by two parents on one site is the same
cell twice, which the game takes as nothing. No cell needs to know who else is growing. A side is open while the site is
dry, empty of our things, and the network can pay for a whole cell.
"""
import sys
from cells import *
M, STEP = "medium-electric-pole", 48
SIDES = dict(e=(STEP, 0), s=(0, STEP), w=(-STEP, 0), n=(0, -STEP))
WAIT = 300
BILL = {"roboport": 1, M: 17, "blueprint-deployer": 4, "constant-combinator": 4, "decider-combinator": 4, "area-scanner": 4}


def cell(page=1, reserve=0, bill=None):
    """tile 0,0 is the pole in the middle; the port stands south-east of it"""
    c = Cell()
    c.add("mid", M, 0, 0)
    c.add("port", "roboport", 1, 1, control_behavior={"read_items_mode": 1})
    for k, (sx, sy) in SIDES.items():
        last = "mid"
        for r in (8, 16, 24, 32):      # 24 is shared, 32 is the neighbour's own: a cell laid again after a loss finds the wires itself
            p = c.add(f"p{k}{r}", M, sx // STEP * r, sy // STEP * r)
            c.copper(last, p), c.red(last, p)
            last = p
    bill = bill or BILL
    for i, (k, (sx, sy)) in enumerate(SIDES.items()):
        y = -2 - i
        d, s, f, e = c.add(k + "dep", "blueprint-deployer", 1, y), c.add(k + "say", "constant-combinator", 2, y), None, None
        c.ents[s]["kw"] = constant(dict(X=sx - 1, Y=sy - y, P=page, C=1, D=WAIT))
        f = c.add(k + "if", "decider-combinator", 3, y, E, **decider(
            [(n, ">=", v + reserve, "red") for n, v in bill.items()] + [("N", "=", 0), ("B", "=", 0), ("E", "=", 0)], count=True))
        o = c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]
        o["networks"] = {"red": False, "green": True}
        e = c.add(k + "eye", "area-scanner", 5, y, **scanner(sx - 5 - 4, sy - y - 6, 12, 12))
        # the port's stock comes in on red, one wire for all four; each brain's own eye and count on its own green
        c.wire(f, GREEN, e, GREEN), c.wire(f, RED, "port", RED)
        c.wire(f, OGREEN, d, GREEN), c.green(d, s), c.wire(f, OGREEN, f, GREEN)
        c.red(d, "mid")
    return c


if __name__ == "__main__":
    from g import G
    import json, os
    minutes = float(sys.argv[1]) if len(sys.argv) > 1 else 40
    folder = sys.argv[2] if len(sys.argv) > 2 else "b6"
    g = G(folder, fresh=True)
    c = cell()
    x0, y0 = 90, -40     # open ground
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{{x0},{y0}}},14) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end game.map_settings.enemy_expansion.enabled=false
      F.worker_robots_speed_modifier=3 rcon.print(1)""")
    print(g.lay(encode(c.page("territory")), x0, y0, ghosts=False), "things;", c.bill())
    print(g.lua(f"""local S=game.surfaces.nauvis S.create_entity{{name='electric-energy-interface',position={{{x0}+4,{y0}-9}},force='player'}}
      local r=S.find_entities_filtered{{name='roboport',position={{{x0}+3,{y0}+3}}}}[1] r.insert{{name='construction-robot',count=100}}
      for i,n in ipairs{{'roboport','medium-electric-pole','blueprint-deployer','constant-combinator','decider-combinator','area-scanner'}} do
        local b=S.create_entity{{name='storage-chest',position={{{x0}+6+i,{y0}+2.5}},force='player'}} b.insert{{name=n,count=2000}} end rcon.print(r.get_item_count('construction-robot'))"""))
    g.genome(x0 + 1, y0 - 2, encode(book([c.page("territory", (0, 0))])))
    # the other brains of the first cell copy the book from the first one by the wire
    rows = []
    while g.g.tick() < minutes * 3600:
        g.run(1)
        rows.append(g.j("{t=game.tick/3600,ports=game.surfaces.nauvis.count_entities_filtered{name='roboport',force='player'},ghosts=game.surfaces.nauvis.count_entities_filtered{type='entity-ghost'},laid=remote.call('seed','count')}"))
    print([(round(r["t"]), r["ports"]) for r in rows])
    json.dump(rows, open(os.path.join(os.path.dirname(__file__), "..", "out", "lattice.json"), "w"))
    print(g.lua(f"""local S=game.surfaces.nauvis local m={{}} for _,e in pairs(S.find_entities_filtered{{name='roboport',force='player'}}) do m[math.floor((e.position.x-{x0})/48)..','..math.floor((e.position.y-({y0}))/48)]='#' end
      local o={{}} for y=-9,9 do local r='' for x=-9,9 do local c=m[x..','..y] if not c then c=S.count_tiles_filtered{{area={{{{{x0}+x*48-4,{y0}+y*48-4}},{{{x0}+x*48+8,{y0}+y*48+8}}}},collision_mask='water_tile'}}>0 and '~' or '.' end r=r..c end o[#o+1]=r end rcon.print(table.concat(o,'\\n'))"""))
    g.g.save("end")
