"""The second generation: a page laid over what stands, with better machines. Free bench: python upgrade.py [CELLS]

A cell of the second generation is the same drawing with steel furnaces, red belts and fast arms, and another rule in its
brain: *if a cell stands behind me, lay my own page on it*. So a wave runs along the organ, one cell after the other, and
stops at the last. The machines go on working until a robot swaps them; what lies in them stays.
"""
import json, os, sys
from cells import *
from organs import smelter, second
from g import G
BETTER = {"stone-furnace": "steel-furnace", "transport-belt": "fast-transport-belt", "inserter": "fast-inserter"}
OLD, NEW = 1, 2          # pages


def gen2(page=NEW, ore="iron-ore", plate="iron-plate"):
    c = smelter(page, ore, plate)
    return second(c, page, BETTER, (c[2][0], -5))      # the probe: the pole of the cell behind


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    g = G("upg", fresh=True)
    x0, y0 = 90, -40
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{{x0-20},{y0}}},4) S.force_generate_chunk_requests()
     for _,e in pairs(S.find_entities_filtered{{area={{{{{x0}-70,{y0}-30}},{{{x0}+30,{y0}+30}}}},type={{'tree','simple-entity'}}}}) do e.destroy() end rcon.print(1)""")
    (a, o, step), (b, _, _) = smelter(OLD, "iron-ore", "iron-plate"), gen2()
    for i in range(n):
        g.lay(encode(a.page("old", o)), x0 + step[0] * i, y0, ghosts=False)
    bill = {k: v for k, v in b.bill().items() if k in BETTER.values()}
    print("a cell takes", bill)
    print(g.lua(f"""local S=game.surfaces.nauvis S.create_entity{{name='electric-energy-interface',position={{{x0}+10,{y0}+4}},force='player'}}
      local r=S.create_entity{{name='roboport',position={{{x0}+10,{y0}}},force='player'}} r.insert{{name='construction-robot',count=20}}
      S.create_entity{{name='medium-electric-pole',position={{{x0}+7.5,{y0}+2.5}},force='player'}}
      for i=1,3 do S.create_entity{{name='storage-chest',position={{{x0}+13.5,{y0}-3+i}},force='player'}} end
      for i,k in ipairs{{{','.join(f"'{k}'" for k in bill)}}} do S.create_entity{{name='passive-provider-chest',position={{{x0}+12.5,{y0}-3+i}},force='player'}}.insert{{name=k,count=200}} end
      rcon.print(1)"""))
    print("genome", g.genome(x0, y0, encode(book([a.page("first", o), b.page("second", o)], "two generations"))))
    print("the first page by hand on the first cell only:")
    g.text(encode(b.page("second", o)))
    g.lua(f"local i=game.create_inventory(1) i[1].import_stack(table.concat(_G.T)) i[1].build_blueprint{{surface='nauvis',force='player',position={{{x0}+.5,{y0}+.5}},build_mode=defines.build_mode.superforced,raise_built=true}} i.destroy() rcon.print(1)")
    rows = []
    for t in range(30):
        g.run(.25)
        r = g.j("(function() local S=game.surfaces.nauvis local o={t=game.tick/3600,orders=S.count_entities_filtered{to_be_upgraded=true},taken=S.count_entities_filtered{to_be_deconstructed=true}} for _,n in pairs{'stone-furnace','steel-furnace','transport-belt','fast-transport-belt','inserter','fast-inserter'} do o[n]=S.count_entities_filtered{name=n} end return o end)()")
        rows.append(r)
        print(f"{(t+1)*15:4} s", {k: v for k, v in r.items() if k != "t"}, flush=True)
        if r["stone-furnace"] == 0 and r["orders"] == 0:
            break
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "upgrade.json"), "w"))
