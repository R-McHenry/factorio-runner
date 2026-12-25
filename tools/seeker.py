"""A belt that finds its own way. Free bench: python seeker.py [Y]

A piece is seven tiles of belt with two eyes and one deployer. It wants to go east. The piece that heads east looks east, then
north, and goes south if both are shut; the others look back to the east (or, heading west, to the north) first: the hand on the
wall. Shut is water, a cliff or anything of ours. Having laid one piece it falls asleep for ever: only the tip thinks.
"""
import json, os, sys
from cells import *
M, L, PAT = "medium-electric-pole", 7, 200
HEAD = dict(e=(1, 0, E), n=(0, -1, N), w=(-1, 0, W), s=(0, 1, S))
PAGE = dict(e=1, n=2, w=3, s=4)
WISH = dict(e="ens", n="enw", w="nws", s="esw")       # what each heading tries, in turn


def piece(h, first=False):
    c = Cell()
    dx, dy, d = HEAD[h]
    if not first:           # from the middle of the parent (whose last belt it turns) to its own middle
        for i in range(L):
            c.add(f"b{i}", "transport-belt", dx * (i - L), dy * (i - L), d)
    c.add("b", "transport-belt", 0, 0, d)
    c.add("pole", M, 1, 1)
    if not first:
        c.add("before", M, 1 - L * dx, 1 - L * dy), c.copper("pole", "before"), c.red("pole", "before")
    a, b, last = WISH[h]
    c.add("dep", "blueprint-deployer", 2, 1)
    c.add("say", "constant-combinator", 3, 1, **constant(dict(C=1, D=PAT, U=1)))
    box = lambda k: (HEAD[k][0] * L - 3, HEAD[k][1] * L - 3)
    c.add("eyeA", "area-scanner", 2, 3, **scanner(box(a)[0] - 2, box(a)[1] - 3, L, L))
    c.add("eyeB", "area-scanner", -1, 1, **scanner(box(b)[0] + 1, box(b)[1] - 1, L, L))
    awake = ("T", "=", 0, "green")
    openA = [("N", "=", 0, "green"), ("B", "=", 0, "green")]
    openB = [("N", "=", 0, "red"), ("B", "=", 0, "red")]
    shutA, shutB = [("N", ">", 0, "green"), ("B", ">", 0, "green")], [("N", ">", 0, "red"), ("B", ">", 0, "red")]
    read = ("blueprint-book", ">=", 1, "green")         # the deployer shows what it holds: without the book there is nothing to count for
    ways = [(a, [[awake, read] + openA]), (b, [[awake, read, q] + openB for q in shutA]), (last, [[awake, read, q, r] for q in shutA for r in shutB])]
    for i, (k, groups) in enumerate(ways):
        conds = [("or",) * (j > 0 and n == 0) + q for j, g in enumerate(groups) for n, q in enumerate(g)]
        kw = decider(conds, count=True)
        outs = kw["control_behavior"]["decider_conditions"]["outputs"]
        outs[0]["networks"] = {"red": False, "green": True}
        for s, v in (("P", PAGE[k]), ("X", HEAD[k][0] * L - 2), ("Y", HEAD[k][1] * L - 1)):
            outs.append({"signal": sig(s), "copy_count_from_input": False, "constant": v})
        f = c.add(f"way{i}", "decider-combinator", *((-2, 2), (-1, 2), (-2, -2))[i], S, **kw)
        c.wire(f, GREEN, "eyeA", GREEN) if i == 2 else c.wire(f, GREEN, f"say", GREEN)
        c.wire(f, RED, "eyeB", RED), c.wire(f, OGREEN, f, GREEN)
    c.add("sleep", "decider-combinator", 3, 2, S, **decider([("construction-robot", ">=", PAT + 40, "green"), ("or", "T", ">=", 1, "green")], out="T"))
    c.wire("sleep", GREEN, "say", GREEN), c.wire("sleep", OGREEN, "sleep", GREEN)
    c.green("dep", "say"), c.wire("eyeA", GREEN, "say", GREEN)
    c.red("dep", "pole")
    return c


if __name__ == "__main__":
    from g import G
    print(piece("e").bill())
    y0 = int(sys.argv[1]) if len(sys.argv) > 1 else -48
    g = G("seek" if y0 == -48 else "seek2", fresh=True)
    x0, far = -110, 40
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{-40,-60}},8) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end game.map_settings.enemy_expansion.enabled=false
      S.create_entity{{name='electric-energy-interface',position={{{x0}+1,{y0}+5}},force='player'}} rcon.print(1)""")
    print(g.lay(encode(piece("e", True).page("start")), x0, y0, ghosts=False), "things")
    # roboports in a wide lattice, a chest of parts by the first: a road crew, not part of the idea; the belt must go round them as well
    print(g.lua(f"""local S=game.surfaces.nauvis local n=0 local W=defines.wire_connector_id
      for x={x0}+20,{far}+40,46 do for y=-160,40,46 do local p=S.find_non_colliding_position('roboport',{{x,y}},14,1) if p then local r=S.create_entity{{name='roboport',position=p,force='player'}} r.insert{{name='construction-robot',count=20}}
        S.create_entity{{name='electric-energy-interface',position={{p.x+4,p.y}},force='player'}} S.create_entity{{name='medium-electric-pole',position={{p.x+2.5,p.y-2.5}},force='player'}} n=n+1
        for i,k in ipairs{{'transport-belt','medium-electric-pole','blueprint-deployer','constant-combinator','decider-combinator','area-scanner'}} do S.create_entity{{name='passive-provider-chest',position={{p.x-3+i,p.y+3}},force='player'}}.insert{{name=k,count=200}} end end end end rcon.print(n)"""))
    g.run(0.2)
    print("genome", g.genome(x0 + 2, y0 + 1, encode(book([piece(h).page(h) for h in "enws"], "seeker"))))
    for m in range(40):
        g.run(1)
        r = g.j(f"""(function() local S=game.surfaces.nauvis local l=remote.call('seed','log') local n,x,y=0,0,0 for _,q in pairs(l) do if q.k=='deploy' and q.n>0 then n=n+1 x=q.x+q.dx y=q.y+q.dy end end
          return {{t=game.tick/3600,pieces=n,x=x,y=y,belts=S.count_entities_filtered{{name='transport-belt',area={{{{{x0}-5,-260}},{{200,100}}}}}},ghosts=S.count_entities_filtered{{type='entity-ghost'}}}} end)()""")
        print({k: round(v, 1) for k, v in r.items()}, flush=True)
        if r["x"] > far:
            break
    g.g.save("end")
