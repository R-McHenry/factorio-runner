"""Posts that heal each other. Free bench: python guard.py

A post is four gun turrets in a ring of wall with one brain. The brain does not watch itself, for a dead brain sees nothing:
it watches its twin, 16 tiles off, and when anything of the twin is missing (or the cartridges of the two run low) it
lays the twin's page again. A twin rebuilt from nothing comes with an empty deployer, which copies the book back by the wire.
Ghosts on death are switched off here, as they are before `construction-robotics`.
"""
import json, os
from cells import *
M, D = "medium-electric-pole", 16
W0, H0 = 12, 12


def post(side):
    """side 0 stands west and watches east, side 1 the other way about"""
    c = Cell()
    s = 1 if side == 0 else -1
    for i in range(W0):
        for j in range(H0):
            if i in (0, W0 - 1) or j in (0, H0 - 1):
                c.add(f"w{i},{j}", "stone-wall", i, j)
    for x in (1, 9):
        for y in (1, 9):
            c.add(f"t{x}{y}", "gun-turret", x, y, items=[{"id": {"name": "firearm-magazine"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": 10}]}}],
                  control_behavior={"read_ammo": True})
    c.add("pole", M, 5, 5)
    c.add("link", M, 10 if s > 0 else 1, 5)      # reaches the twin's over the gap
    full = 44 + 4 + 2 + 4
    c.add("dep", "blueprint-deployer", 5, 4)
    c.add("say", "constant-combinator", 6, 4, **constant(dict(X=s * D, Y=0, P=2 - side, C=1, D=60)))
    c.add("eye", "area-scanner", 4, 4, **scanner(s * D - 4, -4, W0, H0))
    c.add("if", "decider-combinator", 5, 6, E, **decider([("N", "<", full, "green"), ("G", "=", 0, "green"), ("or", "firearm-magazine", "<", 60, "red"), ("G", "=", 0, "green")], count=True))
    c.ents["if"]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
    c.red("if", "pole")                          # the cartridges of both posts, off the turrets
    for t in ("t11", "t91", "t19", "t99"):
        c.red("pole", t)
    c.wire("if", GREEN, "eye", GREEN), c.wire("if", OGREEN, "if", GREEN), c.wire("if", OGREEN, "dep", GREEN), c.green("dep", "say")
    c.red("dep", "pole", "link"), c.copper("pole", "link")
    return c


def pair():
    """both posts with the wires between them; a page of one post also carries the far pole, drawn again"""
    a, b = post(0), post(1)
    a.add("far", M, D + 1, 5), b.add("far", M, -D + 10, 5)
    a.add("main", M, 13, 7), b.add("main", M, -3, 7)       # where the mains come in, in the gap: both pages know it
    for c in (a, b):
        c.red("link", "far"), c.copper("link", "far"), c.copper("link", "main", "far")
    return a, b


if __name__ == "__main__":
    from g import G
    a, b = pair()
    g = G("grd", fresh=True)
    x0, y0 = 90, -40
    book_ = book([a.page("west", (5, 4)), b.page("east", (5, 4))], "guard")
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() F.create_ghost_on_entity_death=false S.request_to_generate_chunks({{{x0},{y0}}},5) S.force_generate_chunk_requests() game.map_settings.enemy_expansion.enabled=false S.always_day=true
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end for _,e in pairs(S.find_entities_filtered{{type='tree',area={{{{60,-70}},{{140,-10}}}}}}) do e.destroy() end rcon.print(1)""")
    print(g.lay(encode(a.page("a")), x0, y0, ghosts=False), g.lay(encode(b.page("b")), x0 + D, y0, ghosts=False))
    print(g.lua(f"""local S=game.surfaces.nauvis S.create_entity{{name='electric-energy-interface',position={{{x0}+14,{y0}+20}},force='player'}}
      local r=S.create_entity{{name='roboport',position={{{x0}+14,{y0}+25}},force='player'}} r.insert{{name='construction-robot',count=50}} r.insert{{name='repair-pack',count=100}}
      for i,p in ipairs{{{{13.5,18.5}},{{13.5,13.5}}}} do S.create_entity{{name='medium-electric-pole',position={{{x0}+p[1],{y0}+p[2]}},force='player'}} end
      for i,n in ipairs{{'stone-wall','gun-turret','firearm-magazine','medium-electric-pole','blueprint-deployer','constant-combinator','decider-combinator','area-scanner'}} do S.create_entity{{name='storage-chest',position={{{x0}+20.5+i,{y0}+24.5}},force='player'}}.insert{{name=n,count=1000}} end
      for _,t in pairs(S.find_entities_filtered{{name='gun-turret'}}) do t.insert{{name='firearm-magazine',count=10}} end rcon.print(#S.find_entities_filtered{{name='gun-turret'}})"""))
    s = encode(book_)
    print("genome", g.genome(x0 + 5, y0 + 4, s), len(s))
    count = """(function() local S=game.surfaces.nauvis local function n(x) return S.count_entities_filtered{force='player',area={{x,%d},{x+12,%d}}} - S.count_entities_filtered{type={'entity-ghost','construction-robot','item-request-proxy'},area={{x,%d},{x+12,%d}}} end
      local m=0 for _,t in pairs(S.find_entities_filtered{name='gun-turret'}) do m=m+t.get_item_count('firearm-magazine') end
      local e=0 for _,d in pairs(S.find_entities_filtered{name='blueprint-deployer'}) do if d.get_inventory(1).is_empty() then e=e+1 end end
      return {west=n(%d),east=n(%d),cartridges=m,empty=e,biters=S.count_entities_filtered{force='enemy',type='unit'}} end)()""" % (y0, y0 + 12, y0, y0 + 12, x0, x0 + D)
    def show(t):
        print(f"{t:38}", g.j(count), flush=True)
    g.run(.3), show("whole")
    kill = "for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{%d,%d},{%d,%d}}}) do if e.type~='construction-robot' then e.die() end end rcon.print(1)"
    g.lua(kill % (x0 + D, y0, x0 + D + 12, y0 + 12)), show("the east post destroyed whole")
    for i in range(3):
        g.run(.5), show(f"  {30*(i+1)} s later")
    g.lua(kill % (x0, y0, x0 + 12, y0 + 12)), show("now the west post, by the new brain")
    for i in range(3):
        g.run(.5), show(f"  {30*(i+1)} s later")
    if "stop" in __import__("sys").argv:
        raise SystemExit
    for wave, (n, kind) in enumerate(((40, "small-biter"), (80, "small-biter"), (60, "medium-biter"), (120, "medium-biter"))):
        g.lua(f"""local S=game.surfaces.nauvis local u=S.create_unit_group{{position={{{x0}+14,{y0}-45}},force='enemy'}} for i=1,{n} do local p=S.find_non_colliding_position('{kind}',{{{x0}+14,{y0}-45}},20,1) if p then local b=S.create_entity{{name='{kind}',position=p,force='enemy'}} u.add_member(b) end end
          u.set_command{{type=defines.command.attack_area,destination={{{x0}+14,{y0}+6}},radius=20}} rcon.print(1)""")
        show(f"wave {wave+1}: {n} {kind}")
        for i in range(3):
            g.run(1), show(f"  {i+1} min later")
