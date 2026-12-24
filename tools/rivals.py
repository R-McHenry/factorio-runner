"""Two kinds of raft on one platform, one stock, one ground. Free bench: python rivals.py [RAFTS THE STOCK PAYS FOR]

Both are the raft of platform_raft.py. The greedy one lays as soon as the hub could pay for a raft; the careful one counts two
seconds and keeps still while anybody has laid something in the last seven. The greedy carries a solar panel, the careful
an accumulator, so that one can tell them apart. Which kind holds the ground in the end, and in what state?
"""
import json, os, sys
from cells import *
from platform_raft import F, SIDES, raft as plain
KINDS = [("greedy", "solar-panel", 30, 0, 1), ("careful", "accumulator", 120, 400, 5)]      # name, mark, patience, shyness, first page


def raft(kind, born=None):
    name, mark, D, S, page = kind
    c, bill = plain()
    if mark != "solar-panel":
        c.ents["sun"]["name"] = mark
    for i, (k, (dx, dy)) in enumerate(SIDES.items()):
        c.ents[k + "say"]["kw"] = constant(dict(X=dx - 1, Y=dy - i, P=page + i, C=1, D=D, **({"S": S} if S else {})))
        f = c.ents[k + "if"]["kw"]["control_behavior"]["decider_conditions"]["conditions"]
        for q in f:
            if q["first_signal"]["name"] == "solar-panel":
                q["first_signal"] = sig(mark)
    if born:
        dx, dy = SIDES[born]
        c.add("before", "blueprint-deployer", 1 - dx, -dy)
        c.red("before", "edep")
    return c


if __name__ == "__main__":
    from g import G
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 44
    g = G("riv", fresh=True)
    pages = [raft(kind, k).page(f"{kind[0]} {k}") for kind in KINDS for k in SIDES]
    kit = {F: 64 * n, "solar-panel": n, "accumulator": n, "blueprint-deployer": 4 * n, "constant-combinator": 4 * n, "decider-combinator": 4 * n, "area-scanner": 4 * n}
    print(g.lua(f"""local F=game.forces.player F.research_all_technologies() local p=F.create_space_platform{{name='rivals',planet='nauvis',starter_pack='space-platform-starter-pack'}} p.apply_starter_pack()
      local S=p.surface _G.PS=S.name local h=p.hub local I=h.get_inventory(defines.inventory.hub_main) h.get_or_create_control_behavior().read_contents=true S.request_to_generate_chunks({{0,0}},5) S.force_generate_chunk_requests()
      local t={{}} for x=-9,-6 do for y=-9,-6 do t[#t+1]={{name='{F}',position={{x,y}}}} end end S.set_tiles(t) S.create_entity{{name='electric-energy-interface',position={{-7,-7}},force='player'}}
      local o={{}} for k,v in pairs(helpers.json_to_table('{json.dumps(kit)}')) do o[#o+1]=k..' '..I.insert{{name=k,count=v}}..'/'..v end rcon.print(table.concat(o,', '))"""))
    starts = ((5.5, -3.5, 6.5), (-12.5, -3.5, -11.5))       # east and west of the hub: the same start for both
    for kind, (x, y, _) in zip(KINDS, starts):
        g.text(encode(raft(kind).page(kind[0])))
        g.lua(f"local S=game.surfaces[_G.PS] local i=game.create_inventory(1) i[1].import_stack(table.concat(_G.T)) local m=i[1].build_blueprint{{surface=S,force='player',position={{{x},{y}}},build_mode=defines.build_mode.forced,raise_built=true}} i.destroy() rcon.print(#m)")
    g.run(1)
    s = encode(book(pages, "two kinds"))
    g.text(s)
    for _, y, dx in starts:
        print(g.lua(f"""local S=game.surfaces[_G.PS] local d=S.find_entity('blueprint-deployer',{{{dx},{y}}}) local W=defines.wire_connector_id.circuit_red if not d then rcon.print('no raft') return end
          local ok=d.get_wire_connector(W,true).connect_to(S.platform.hub.get_wire_connector(W,true),false) rcon.print(tostring(ok)..' '..tostring(remote.call('seed','import',{int(dx-.5)},{int(y-.5)},table.concat(_G.T),_G.PS)))"""))
    count = "(function() local S=game.surfaces[_G.PS] local function n(q) return S.count_entities_filtered{name=q},S.count_entities_filtered{ghost_name=q} end local a,b=n('solar-panel') local c,d=n('accumulator') return {t=game.tick/3600,greedy=a,greedy_open=b,careful=c,careful_open=d,left=S.platform.hub.get_item_count('space-platform-foundation')} end)()"
    rows = []
    for m in range(20):
        g.run(.5)
        rows.append(g.j(count))
        if m % 2: print({k: round(v, 1) for k, v in rows[-1].items()}, flush=True)
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "rivals.json"), "w"))
