"""A belt that goes out to look for ore, plants drills on it and brings it home. Free bench: python outpost.py [X Y]

The seeker (seeker.py) with its belts turned round: each piece runs back to its parent. When the ground ahead holds RICH ore the
tip does not lay another piece but the mine: six drills along ten tiles of belt, the end of the road.
Eight pages: 1-4 a piece for each heading, 5-8 the mine for each heading.
"""
import json, os, sys
from cells import *
from flood import ORES
from seeker import HEAD, PAGE, WISH, PAT, L, M
RICH = 12000            # so much in the seven by seven tiles ahead
BACK = {E: W, W: E, N: S, S: N}


def mine(h):
    """0,0 is the middle of the parent"""
    c = Cell()
    dx, dy, d = HEAD[h]
    at = lambda along, side: (dx * along - dy * side, dy * along + dx * side)
    for i in range(1, 15):
        c.add(f"b{i}", "transport-belt", *at(i, 0), BACK[d])
    for i, a in enumerate((6, 9, 13)):
        for s in (-1, 1):           # the middle of a drill two tiles off the belt, its mouth to the belt
            x, y = at(a, 2 * s)
            face = {(0, -1): N, (0, 1): S, (1, 0): E, (-1, 0): W}[tuple(int(v) for v in (at(0, -s)[0], at(0, -s)[1]))]
            c.add(f"d{i}{s}", "electric-mining-drill", x - 1, y - 1, face)
    c.add("near", M, *at(4, 1)), c.add("pole", M, *at(11, 1))      # the parent's own things reach three tiles out
    c.add("before", M, 1, 1)
    c.copper("pole", "near", "before")
    return c


def piece(h, first=False):
    c = Cell()
    dx, dy, d = HEAD[h]
    if not first:
        for i in range(1, L):
            c.add(f"b{i}", "transport-belt", dx * (i - L), dy * (i - L), BACK[d])
    c.add("b", "transport-belt", 0, 0, BACK[d])
    c.add("pole", M, 1, 1)
    if not first:
        c.add("before", M, 1 - L * dx, 1 - L * dy), c.copper("pole", "before"), c.red("pole", "before")
    a, b, last = WISH[h]
    c.add("dep", "blueprint-deployer", 2, 1)
    c.add("say", "constant-combinator", 3, 1, **constant(dict(C=1, D=PAT)))
    box = lambda k: (HEAD[k][0] * L - 3, HEAD[k][1] * L - 3)
    c.add("eyeA", "area-scanner", 2, 3, **scanner(box(a)[0] - 2, box(a)[1] - 3, L, L))
    c.add("eyeB", "area-scanner", -1, 1, **scanner(box(b)[0] + 1, box(b)[1] - 1, L, L))
    awake = [("T", "=", 0, "green"), ("blueprint-book", ">=", 1, "green")]
    openA = [("N", "=", 0, "green"), ("B", "=", 0, "green")]
    openB = [("N", "=", 0, "red"), ("B", "=", 0, "red")]
    shutA, shutB = [("N", ">", 0, "green"), ("B", ">", 0, "green")], [("N", ">", 0, "red"), ("B", ">", 0, "red")]
    centre = lambda k: (HEAD[k][0] * L, HEAD[k][1] * L)
    ways = [(PAGE[a], centre(a), [awake + openA + [(o, "<", RICH, "green") for o in ORES]]), (PAGE[b], centre(b), [awake + [q] + openB for q in shutA]),
            (PAGE[last], centre(last), [awake + [q, r] for q in shutA for r in shutB]), (4 + PAGE[a], (0, 0), [awake + openA + [(o, ">=", RICH, "green")] for o in ORES])]
    for i, (page, (x, y), groups) in enumerate(ways):
        conds = [("or",) * (j > 0 and n == 0) + q for j, g in enumerate(groups) for n, q in enumerate(g)]
        kw = decider(conds, count=True)
        outs = kw["control_behavior"]["decider_conditions"]["outputs"]
        outs[0]["networks"] = {"red": False, "green": True}
        for s, v in (("P", page), ("X", x - 2), ("Y", y - 1)):
            outs.append({"signal": sig(s), "copy_count_from_input": False, "constant": v})
        f = c.add(f"way{i}", "decider-combinator", *((-2, 2), (-1, 2), (-2, -2), (1, -2))[i], S, **kw)
        c.wire(f, GREEN, "say", GREEN)
        c.wire(f, RED, "eyeB", RED), c.wire(f, OGREEN, f, GREEN)
    c.add("sleep", "decider-combinator", 3, 2, S, **decider([("construction-robot", ">=", PAT + 40, "green"), ("or", "T", ">=", 1, "green")], out="T"))
    c.wire("sleep", GREEN, "say", GREEN), c.wire("sleep", OGREEN, "sleep", GREEN)
    c.green("dep", "say"), c.wire("eyeA", GREEN, "say", GREEN)
    c.red("dep", "pole")
    return c


def genome():
    return book([piece(h).page("road " + h, (0, 0)) for h in "enws"] + [mine(h).page("mine " + h, (0, 0)) for h in "enws"], "outpost")


if __name__ == "__main__":
    from g import G
    x0, y0 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (-110, -48)
    g = G("outp", fresh=True)
    print("genome", len(encode(genome())), "characters")
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{-20,-40}},8) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end game.map_settings.enemy_expansion.enabled=false
      S.create_entity{{name='electric-energy-interface',position={{{x0}+1,{y0}+5}},force='player'}}
      S.create_entity{{name='transport-belt',position={{{x0}-.5,{y0}+.5}},direction=defines.direction.west,force='player'}}
      S.create_entity{{name='loader-1x1',position={{{x0}-1.5,{y0}+.5}},direction=defines.direction.west,type='input',force='player'}}
      S.create_entity{{name='steel-chest',position={{{x0}-2.5,{y0}+.5}},force='player'}} rcon.print(1)""")
    print(g.lay(encode(piece("e", True).page("start", (0, 0))), x0, y0, ghosts=False), "things")
    print(g.lua(f"""local S=game.surfaces.nauvis local n=0
      for x={x0}+20,170,46 do for y=-160,60,46 do local p=S.find_non_colliding_position('roboport',{{x,y}},14,1) if p then local r=S.create_entity{{name='roboport',position=p,force='player'}} r.insert{{name='construction-robot',count=20}}
        S.create_entity{{name='electric-energy-interface',position={{p.x+4,p.y}},force='player'}} S.create_entity{{name='medium-electric-pole',position={{p.x+2.5,p.y-2.5}},force='player'}} n=n+1
        for i,k in ipairs{{'transport-belt','medium-electric-pole','blueprint-deployer','constant-combinator','decider-combinator','area-scanner','electric-mining-drill'}} do S.create_entity{{name='passive-provider-chest',position={{p.x-3+i,p.y+3}},force='player'}}.insert{{name=k,count=200}} end end end end rcon.print(n)"""))
    print("book", g.genome(x0 + 2, y0 + 1, encode(genome())))
    for m in range(25):
        g.run(1)
        r = g.j(f"""(function() local S=game.surfaces.nauvis local l=remote.call('seed','log') local n,x,y,p=0,0,0,'' for _,q in pairs(l) do if q.k=='deploy' and q.n>0 then n=n+1 x=q.x+q.dx y=q.y+q.dy p=q.l end end
          local c=S.find_entities_filtered{{name='steel-chest',position={{{x0}-2.5,{y0}+.5}}}}[1]
          return {{t=game.tick/3600,pieces=n,x=x,y=y,last=p,drills=S.count_entities_filtered{{name='electric-mining-drill'}},ghosts=S.count_entities_filtered{{type='entity-ghost'}},home=c and c.get_inventory(1).get_contents() or {{}}}} end)()""")
        print({k: round(v, 1) if isinstance(v, float) else v for k, v in r.items()}, flush=True)
    g.g.save("end")
