"""Flood mining: a tile of four drills that copies itself to every side where there is ore. Free bench: python flood.py [MINUTES]

Tile 7 by 9: two chests in the middle column take what the drills dig. Four pages, one for each side, equal but for the
pole of the parent drawn again (it gives the wires). The patch may have any shape; the tiles find it.
Red wire, pole to pole: the genome and the stock. Green: each brain's own eye and count.
"""
import json, os, sys
from cells import *
M, TW, TH = "medium-electric-pole", 7, 9
SIDES = [("e", TW, 0), ("s", 0, TH), ("w", -TW, 0), ("n", 0, -TH)]
ORES = ("iron-ore", "copper-ore", "coal", "stone")
BILL = {"electric-mining-drill": 4, M: 1, "blueprint-deployer": 4, "constant-combinator": 4, "decider-combinator": 4, "area-scanner": 4, "passive-provider-chest": 2}


def tile(parent=None, least=3000, base=1, before=None, needs=None, shy=0):
    """needs: {ore: stock} mines an ore only while the network holds less than that"""
    c = Cell()
    for i, y in enumerate((0, 3)):
        c.add(f"w{i}", "electric-mining-drill", 0, y, E), c.add(f"e{i}", "electric-mining-drill", 4, y, W)
        c.add(f"c{i}", "passive-provider-chest", 3, y + 1)
    c.add("pole", M, 3, 3)
    spots = [(0, 6, E), (2, 6, E), (4, 6, E), (6, 6, S)]             # the deciders; the rest stands where power is not needed
    small = [(x, 7) for x in range(6)] + [(x, 8) for x in range(6)]
    for i, (k, dx, dy) in enumerate(SIDES):
        (ax, ay), (bx, by), (ex, ey) = small[3 * i:3 * i + 3]
        c.add(k + "dep", "blueprint-deployer", ax, ay)
        c.add(k + "say", "constant-combinator", bx, by, **constant(dict(X=dx - ax, Y=dy - ay, P=base + i, C=1, D=300, **({"S": shy} if shy else {}))))
        c.add(k + "eye", "area-scanner", ex, ey, **scanner(dx - ex, dy - ey, TW, TH))
        conds = []
        for j, o in enumerate(ORES):
            g = [(o, ">=", least, "green"), ("N", "=", 0), ("B", "=", 0)] + [(n, ">=", v, "red") for n, v in BILL.items()]
            if needs:
                g.append((o, "<", needs[o], "red"))
            conds += [("or",) + g[0]] + g[1:] if j else g
        f = c.add(k + "if", "decider-combinator", *spots[i], **decider(conds, count=True))
        c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
        c.wire(f, GREEN, k + "eye", GREEN), c.wire(f, OGREEN, f, GREEN)
        c.wire(f, OGREEN, k + "dep", GREEN), c.green(k + "dep", k + "say")
        c.red(f, "pole"), c.red(k + "dep", "pole")
    if parent is not None:
        before = 3 - SIDES[parent][1], 3 - SIDES[parent][2]
    if before:
        c.add("before", M, *before)
        c.red("pole", "before"), c.copper("pole", "before")
    return c


if __name__ == "__main__":
    from g import G
    minutes = float(sys.argv[1]) if len(sys.argv) > 1 else 15
    g = G("b8", fresh=True)
    x0, y0 = -25, 72
    g.lua("""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({-60,80},6) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{force='enemy'}) do e.destroy() end F.worker_robots_speed_modifier=3 rcon.print(1)""")
    c = tile()
    print(g.lay(encode(c.page("tile")), x0, y0, ghosts=False), "things a tile;", c.bill())
    print(g.lua(f"""local S=game.surfaces.nauvis S.create_entity{{name='electric-energy-interface',position={{{x0}+4,{y0}-16}},force='player'}}
      local P=function(x,y) return S.create_entity{{name='medium-electric-pole',position={{x+.5,y+.5}},force='player'}} end
      local a,b=P({x0}+3,{y0}-5),P({x0}+3,{y0}-13)
      local p=S.find_entity('medium-electric-pole',{{{x0}+3.5,{y0}+3.5}})
      local r=S.create_entity{{name='roboport',position={{{x0}+7,{y0}-13}},force='player'}} r.insert{{name='construction-robot',count=100}}
      r.get_or_create_control_behavior().read_items_mode=defines.control_behavior.roboport.read_items_mode.logistics
      local W=defines.wire_connector_id
      a.get_wire_connector(W.circuit_red,true).connect_to(p.get_wire_connector(W.circuit_red,true),false)
      a.get_wire_connector(W.circuit_red,true).connect_to(b.get_wire_connector(W.circuit_red,true),false)
      b.get_wire_connector(W.circuit_red,true).connect_to(r.get_wire_connector(W.circuit_red,true),false)
      for i,n in ipairs{{{','.join(f"'{n}'" for n in BILL)}}} do S.create_entity{{name='storage-chest',position={{{x0}+10+i,{y0}-15.5}},force='player'}}.insert{{name=n,count=2000}} end
      rcon.print(#S.find_entities_filtered{{name='electric-mining-drill'}})"""))
    g.genome(x0, y0 + 7, encode(book([tile(i).page(SIDES[i][0]) for i in range(4)], "flood")))
    rows = []
    for m in range(int(minutes)):
        g.run(1)
        rows.append(int(g.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='electric-mining-drill'})")))
    print("drills by minute", rows)
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "flood.json"), "w"))
