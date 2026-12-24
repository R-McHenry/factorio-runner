"""A mine that moves: the flood tile (flood.py) with a fifth brain that looks at its own ground. When the ore is gone it orders
the tile taken down, all but the pole, and what the robots bring home pays for the next tile. Free bench: python nomad.py [TILES] [still]

`still` leaves the fifth brain out: the same stock, spent once. Both get parts for TILES more tiles (8) and thin ore.
"""
import json, os, sys
from cells import *
from flood import SIDES, ORES, M, TW, TH
LEAST, TILES = 1000, 8


def tile(parent=None, mortal=True):
    c = Cell()
    for i, y in enumerate((0, 3)):
        c.add(f"w{i}", "electric-mining-drill", 0, y, E), c.add(f"e{i}", "electric-mining-drill", 4, y, W)
        c.add(f"c{i}", "passive-provider-chest", 3, y + 1)
    c.add("pole", M, 3, 3)
    spots = [(x, 6, S) for x in range(4)]        # row 6 is the last the pole gives power to
    small = [(5, 6), (6, 6), (5, 7), (6, 7)] + [(x, 8) for x in range(6)] + [(3, 5), (3, 2)]
    bill = {"electric-mining-drill": 4, M: 1, "blueprint-deployer": 5, "constant-combinator": 4, "decider-combinator": 5, "area-scanner": 5, "passive-provider-chest": 2}
    for i, (k, dx, dy) in enumerate(SIDES):
        (ax, ay), (bx, by), (ex, ey) = small[3 * i:3 * i + 3]
        c.add(k + "dep", "blueprint-deployer", ax, ay)
        c.add(k + "say", "constant-combinator", bx, by, **constant(dict(X=dx - ax, Y=dy - ay, P=1 + i, C=1, D=300, S=240)))
        c.add(k + "eye", "area-scanner", ex, ey, **scanner(dx - ex, dy - ey, TW, TH))
        conds = []
        for j, o in enumerate(ORES):
            g = [(o, ">=", LEAST, "green"), ("N", "=", 0), ("B", "=", 0)] + [(n, ">=", v, "red") for n, v in bill.items()]
            conds += [("or",) + g[0]] + g[1:] if j else g
        f = c.add(k + "if", "decider-combinator", *spots[i], **decider(conds, count=True))
        c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
        c.wire(f, GREEN, k + "eye", GREEN), c.wire(f, OGREEN, f, GREEN)
        c.wire(f, OGREEN, k + "dep", GREEN), c.green(k + "dep", k + "say")
        c.red(f, "pole"), c.red(k + "dep", "pole")
    if mortal:      # N is there once the eye has looked: then no ore means no ore
        c.add("knife", "blueprint-deployer", 6, 8), c.add("self", "area-scanner", 3, 0, **scanner(-3, 0, TW, TH - 2))     # the two last rows are the neighbour's to dig
        c.add("end", "decider-combinator", 4, 6, S, **decider([(o, "=", 0) for o in ORES] + [("N", ">", 8)],
              out=[("deconstruction-planner", 1), ("X", -3), ("Y", -4), ("W", TW), ("H", TH), ("I", 2)]))
        c.wire("end", GREEN, "self", GREEN), c.wire("end", OGREEN, "knife", GREEN)
    if parent is not None:
        c.add("before", M, 3 - SIDES[parent][1], 3 - SIDES[parent][2])
        c.red("pole", "before"), c.copper("pole", "before")
    return c


if __name__ == "__main__":
    from g import G
    mortal = "still" not in sys.argv
    TILES = next((int(a) for a in sys.argv[1:] if a.isdigit()), TILES)
    name = ("nomad" if mortal else "nomad_still") + str(TILES)
    g = G(name, fresh=True)
    x0, y0 = -25, 72
    g.lua("""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({-60,80},6) S.force_generate_chunk_requests()
      for n,t in pairs(F.technologies) do if n:find('mining%-productivity') then t.researched=false end end F.mining_drill_productivity_bonus=0
      for _,e in pairs(S.find_entities_filtered{type='resource'}) do e.amount=math.min(e.amount,60) end
      for _,e in pairs(S.find_entities_filtered{force='enemy'}) do e.destroy() end F.worker_robots_speed_modifier=3 rcon.print(1)""")
    c = tile(mortal=mortal)
    bill = tile().bill()
    print(g.lay(encode(c.page("tile")), x0, y0, ghosts=False), "things a tile;", c.bill())
    print(g.lua(f"""local S=game.surfaces.nauvis S.create_entity{{name='electric-energy-interface',position={{{x0}+4,{y0}-16}},force='player'}}
      local P=function(x,y) return S.create_entity{{name='medium-electric-pole',position={{x+.5,y+.5}},force='player'}} end
      local a,b=P({x0}+3,{y0}-5),P({x0}+3,{y0}-13)
      local p=S.find_entity('medium-electric-pole',{{{x0}+3.5,{y0}+3.5}})
      local r=S.create_entity{{name='roboport',position={{{x0}+7,{y0}-13}},force='player'}} r.insert{{name='construction-robot',count=100}}
      r.get_or_create_control_behavior().read_items_mode=defines.control_behavior.roboport.read_items_mode.logistics
      local W=defines.wire_connector_id
      for _,q in pairs{{{{a,p}},{{a,b}},{{b,r}}}} do q[1].get_wire_connector(W.circuit_red,true).connect_to(q[2].get_wire_connector(W.circuit_red,true),false) end
      for i=0,59 do S.create_entity{{name='storage-chest',position={{{x0}+11.5+i%20,{y0}-14.5-math.floor(i/20)}},force='player'}} end
      local q=S.find_entities_filtered{{name='storage-chest',position={{{x0}+11.5,{y0}-14.5}}}}[1]
      for n,k in pairs{{{','.join(f"['{n}']={v * (TILES if n != M else 60)}" for n, v in bill.items())}}} do q.insert{{name=n,count=k}} end
      rcon.print(#S.find_entities_filtered{{name='electric-mining-drill'}})"""))
    g.run(1)     # a tree stood in the way of one ghost
    print("genome", g.genome(x0 + 5, y0 + 6, encode(book([tile(i, mortal).page(SIDES[i][0]) for i in range(4)], "nomad"))))
    rows = []
    for m in range(0, 240, 2):
        g.run(2)
        rows.append(g.j("""(function() local S=game.surfaces.nauvis local w,xs,ys=0,0,0 local d=S.find_entities_filtered{name='electric-mining-drill'} for _,q in pairs(d) do if q.mining_target then w=w+1 xs=xs+q.position.x ys=ys+q.position.y end end
          return {t=game.tick/3600,drills=#d,working=w,x=w>0 and xs/w or 0,y=w>0 and ys/w or 0,ghosts=S.count_entities_filtered{type='entity-ghost'},ore=game.forces.player.get_item_production_statistics(S).get_input_count('iron-ore')} end)()"""))
        json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", name + ".json"), "w"))
        if m % 10 == 8:
            print({k: round(v, 1) for k, v in rows[-1].items()}, flush=True)
    print(g.lua("local t={} for _,l in pairs(remote.call('seed','log')) do t[l.k]=(t[l.k] or 0)+1 end rcon.print(serpent.line(t))"))
    g.g.save("end")
