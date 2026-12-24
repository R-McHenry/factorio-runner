"""The vanilla way, no mod entity: a carpet of ghosts laid once, whose roboports wake one after another. Free bench.

A roboport reaches 55 tiles, a cell is 48 long: port k builds cell k+1 and cannot touch cell k+2. Port k+1 stands behind a
power switch that closes, for good, when the network holds the bill of one more cell. So growth is paced by the stock,
but the length is fixed the day the carpet is laid, and nobody looks at the ground.
"""
import json, os, sys
from cells import *
M = "medium-electric-pole"
BILL = {"roboport": 1, M: 7, "power-switch": 1, "decider-combinator": 1}


def carpet(n):
    c, last = Cell(), None
    for k in range(n):
        y = 48 * k
        for j in range(6):
            p = c.add(f"p{k}_{j}", M, 0, y + 8 * j)
            if last:
                c.copper(last, p), c.green(last, p)
            last = p
        c.add(f"port{k}", "roboport", 9, y + 1, control_behavior={"read_items_mode": 1})
        c.add(f"q{k}", M, 8, y)                      # the port's own pole, off the main
        if k == 0:
            c.copper("p0_0", "q0"), c.green("port0", "p0_0")     # one port reads the stock for all
        else:
            c.add(f"sw{k}", "power-switch", 4, y + 1, control_behavior={"circuit_enabled": True,
                  "circuit_condition": {"first_signal": sig("L"), "comparator": ">", "constant": 0}})
            conds = [(i, ">=", v, "green") for i, v in BILL.items()]
            d = decider(conds + [("or", "L", ">", 0, "red")], out="L")
            c.add(f"if{k}", "decider-combinator", 2, y + 1, S, **d)
            c.green(f"p{k}_0", f"if{k}")
            c.wire(f"if{k}", ORED, f"if{k}", RED)     # once open, always open
            c.wire(f"if{k}", ORED, f"sw{k}", RED)
            c.wire(f"p{k}_0", COPPER, f"sw{k}", 5), c.wire(f"sw{k}", 6, f"q{k}", COPPER)
    return c


if __name__ == "__main__":
    from g import G
    n = 6
    g = G("b7", fresh=True)
    x0, y0 = 90, -40
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{{x0},{y0}+150}},8) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end F.worker_robots_speed_modifier=3 rcon.print(1)""")
    print(g.lay(encode(carpet(n).page("carpet")), x0, y0), "ghosts laid at once")
    print(g.lua(f"""local S=game.surfaces.nauvis for _,e in pairs(S.find_entities_filtered{{type='entity-ghost',area={{{{{x0}-1,{y0}-1}},{{{x0}+14,{y0}+42}}}}}}) do e.silent_revive{{raise_revive=true}} end
      S.create_entity{{name='electric-energy-interface',position={{{x0}-3,{y0}+3}},force='player'}} local r=S.find_entities_filtered{{name='roboport',position={{{x0}+11,{y0}+3}}}}[1] r.insert{{name='construction-robot',count=30}}
      _G.box=nil S.create_entity{{name='storage-chest',position={{{x0}+14.5,{y0}+3.5}},force='player'}} rcon.print(tostring(r.energy))"""))
    out = []
    for m in range(16):       # every second minute the bill of one cell arrives
        if m % 2 == 0:
            g.lua(f"local b=game.surfaces.nauvis.find_entity('storage-chest',{{{x0}+14.5,{y0}+3.5}}) " + " ".join(f"b.insert{{name='{i}',count={v}}}" for i, v in BILL.items()) + " rcon.print(1)")
        g.run(1)
        out.append(g.j("""(function() local o={t=game.tick/3600,awake=0,ports=0,ghosts=game.surfaces.nauvis.count_entities_filtered{type='entity-ghost'}}
          for _,r in pairs(game.surfaces.nauvis.find_entities_filtered{name='roboport',force='player'}) do if r.position.x>50 then o.ports=o.ports+1 if r.energy>1e6 then o.awake=o.awake+1 end end end return o end)()"""))
    print([(round(r["t"]), r["ports"], r["awake"], r["ghosts"]) for r in out])
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "carpet.json"), "w"))
