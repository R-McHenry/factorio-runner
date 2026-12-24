"""A space platform that lays its own next piece. Free bench: python platform_raft.py [MINUTES]

On a platform there are no robots and no poles: the hub itself builds every ghost from what it holds, and power is everywhere.
A cell is a raft of 8 by 8 foundation with a solar panel and four brains, one a side; the red wire, brain to brain, carries
the genome and the hub's stock. A side is open while nothing of ours lies there and the hub can pay for a whole raft.
"""
import json, os, sys
from cells import *
F, STEP = "space-platform-foundation", 8
SIDES = dict(e=(STEP, 0), s=(0, STEP), w=(-STEP, 0), n=(0, -STEP))


def raft(keep=0):
    """keep: what the hub shall not go under, in rafts"""
    c = Cell()
    for x in range(8):
        for y in range(8):
            c.floor[x, y] = F
    c.add("sun", "solar-panel", 5, 5)
    bill = {F: 64, "solar-panel": 1, "blueprint-deployer": 4, "constant-combinator": 4, "decider-combinator": 4, "area-scanner": 4}
    for i, (k, (dx, dy)) in enumerate(SIDES.items()):
        d = c.add(k + "dep", "blueprint-deployer", 1, i)
        s = c.add(k + "say", "constant-combinator", 2, i, **constant(dict(X=dx - 1, Y=dy - i, P=1, C=1, D=120, S=400)))
        f = c.add(k + "if", "decider-combinator", 3, i, E, **decider([(n, ">=", v * (1 + keep), "red") for n, v in bill.items()] + [("N", "=", 0, "green"), ("G", "=", 0, "green")], count=True))
        c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
        e = c.add(k + "eye", "area-scanner", 5, i, **scanner(dx - 5, dy - i, 8, 8))
        c.wire(f, GREEN, e, GREEN), c.wire(f, OGREEN, f, GREEN), c.wire(f, OGREEN, d, GREEN), c.green(d, s)
        c.red(d, f)
        if i:
            c.red(last, d)
        last = d
    return c, bill


def linked(k):
    """the raft as its parent lays it: the parent's own deployer drawn again, for the wire"""
    c, _ = raft()
    dx, dy = SIDES[k]
    c.add("before", "blueprint-deployer", 1 - dx, -dy)
    c.red("before", "edep")
    return c


if __name__ == "__main__":
    from g import G
    minutes = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    c, bill = raft()
    for i, k in enumerate(SIDES):        # each side has its own page, for each draws another parent
        c.ents[k + "say"]["kw"] = constant(dict(X=SIDES[k][0] - 1, Y=SIDES[k][1] - i, P=i + 1, C=1, D=120, S=400))
    pages = []
    for k in SIDES:
        p = linked(k)
        for i, q in enumerate(SIDES):
            p.ents[q + "say"]["kw"] = c.ents[q + "say"]["kw"]
        pages.append(p.page("raft " + k))
    g = G("plt", fresh=True)
    n = 60
    print(g.lua(f"""local F=game.forces.player F.research_all_technologies() local p=F.create_space_platform{{name='raft',planet='nauvis',starter_pack='space-platform-starter-pack'}} p.apply_starter_pack()
      local S=p.surface _G.PS=S.name local h=p.hub local I=h.get_inventory(defines.inventory.hub_main)
      local t=S.find_tiles_filtered{{name='{F}'}} local x0,y0,x1,y1=99,99,-99,-99 for _,q in pairs(t) do x0=math.min(x0,q.position.x) y0=math.min(y0,q.position.y) x1=math.max(x1,q.position.x) y1=math.max(y1,q.position.y) end
      rcon.print(S.name..' '..serpent.line(h.position)..' '..serpent.line(h.bounding_box)..' slots '..#I..' tiles '..#t..' '..x0..' '..y0..' '..x1..' '..y1)"""))
    n = 45
    kit = {k: v * n for k, v in bill.items()}
    s = encode(book(pages, "raft"))
    g.text(encode(c.page("first")))
    print("first raft", g.lua(f"""local S=game.surfaces[_G.PS] local h=S.platform.hub local I=h.get_inventory(defines.inventory.hub_main)
      local out={{}} for k,v in pairs(helpers.json_to_table('{json.dumps(kit)}')) do out[#out+1]=k..' '..I.insert{{name=k,count=v}}..'/'..v end
      local i=game.create_inventory(1) i[1].import_stack(table.concat(_G.T))
      local m=i[1].build_blueprint{{surface=S,force='player',position={{5.5,-3.5}},build_mode=defines.build_mode.forced,raise_built=true}} i.destroy()
      h.get_or_create_control_behavior().read_contents=true rcon.print(table.concat(out,', ')..' ghosts '..#m)"""))
    g.run(1)
    print(g.lua("""local S=game.surfaces[_G.PS] local d=S.find_entity('blueprint-deployer',{6.5,-3.5}) local W=defines.wire_connector_id.circuit_red
      local ok=d and d.get_wire_connector(W,true).connect_to(S.platform.hub.get_wire_connector(W,true),false) rcon.print(tostring(ok)..' '..S.count_entities_filtered{type='entity-ghost'})"""))
    g.text(s)
    print("genome", len(s), g.lua("rcon.print(tostring(remote.call('seed','import',6,-4,table.concat(_G.T),_G.PS)))"))
    rows = []
    for m in range(minutes * 2):
        g.run(.5)
        r = g.j("(function() local S=game.surfaces[_G.PS] return {t=game.tick/3600,rafts=S.count_entities_filtered{name='solar-panel'},floor=S.count_tiles_filtered{name='space-platform-foundation'},ghosts=S.count_entities_filtered{type={'entity-ghost','tile-ghost'}},left=S.platform.hub.get_item_count('space-platform-foundation')} end)()")
        rows.append(r)
        print({k: round(v, 1) for k, v in r.items()}, flush=True)
    print(g.lua("""local S=game.surfaces[_G.PS] local o={} for y=-60,60,2 do local r='' for x=-60,60 do r=r..(S.get_tile(x,y).name=='space-platform-foundation' and (S.count_entities_filtered{area={{x,y},{x+1,y+1}},type='solar-panel'}>0 and 'o' or '#') or ' ') end if r:find('#') then o[#o+1]=r end end rcon.print(table.concat(o,'\\n'))"""))
    json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "platform.json"), "w"))
    g.g.save("end")
