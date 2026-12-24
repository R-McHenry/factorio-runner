"""One page, one rule, and a figure nobody drew. Free bench: python sierpinski.py [ROWS]

A raft of 8 by 4 on a space platform has two children, half a raft to the left and to the right in the next row. It lays a
child only when the child's other parent is NOT there: rule 90 of the cellular automata, played by blueprints, and what
grows is Sierpinski's triangle. All rafts wait until no ghost is left anywhere, so the rows come one by one; the eye's
probe looks at the raft itself, for an eye that has not looked yet says "nothing there", and a newborn would run ahead.
The hub is filled again by script (rockets left out).
"""
import json, os, sys
from cells import *
F, W8, H4 = "space-platform-foundation", 8, 4
KIDS = dict(l=(-4, H4, -W8), r=(4, H4, W8))      # the child's place, and how far off its other parent


def raft(born=None):
    c = Cell()
    for x in range(W8):
        for y in range(H4):
            c.floor[x, y] = F
    for i, (k, (dx, dy, other)) in enumerate(KIDS.items()):
        y = 1 + i
        d, s = c.add(k + "dep", "blueprint-deployer", 2, y), c.add(k + "say", "constant-combinator", 3, y, **constant(dict(X=dx - 2, Y=dy - y, P=1 + i, C=1, D=180)))
        f = c.add(k + "if", "decider-combinator", 4, y, E, **decider([("A", "=", 1, "green"), ("N", "=", 0, "green"), ("G", "=", 0, "green"), (F, ">=", 32, "red")], count=True))
        c.ents[f]["kw"]["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": False, "green": True}
        e = c.add(k + "eye", "area-scanner", 6, y, **scanner(other - 6, -y, W8, H4, 300, (-4, 0)))
        c.wire(f, GREEN, e, GREEN), c.wire(f, OGREEN, f, GREEN), c.wire(f, OGREEN, d, GREEN), c.green(d, s), c.red(d, f)
    c.red("ldep", "rdep")
    if born:
        dx, dy, _ = KIDS[born]
        c.add("before", "blueprint-deployer", 2 - dx, 2 - dy)      # the parent's lower deployer
        c.red("before", "ldep")
    return c


def svg(cells, rows):
    q = 10
    w, h = (2 * rows + 2) * q, rows * q + 70
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>',
         '<text x="14" y="26" font-size="16" font-weight="600" fill="#191919">What stood on the platform: every raft laid by its parent</text>',
         '<text x="14" y="45" font-size="12" fill="#666666">The rule: lay a child only if its other parent is not there.</text>']
    o += [f'<rect x="{(x + rows) * q + .5}" y="{60 + r * q + .5}" width="{2 * q - 1}" height="{q - 1}" fill="#257de0"/>' for x, r in cells]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "sierpinski.svg"), "w").write("".join(o) + "</svg>")


if __name__ == "__main__":
    from g import G
    rows = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    g = G("plt", fresh=True)
    book_ = encode(book([raft(k).page("child " + k) for k in KIDS], "rule 90"))
    kit = json.dumps({F: 3000, "blueprint-deployer": 400, "constant-combinator": 400, "decider-combinator": 400, "area-scanner": 400})
    fill = f"local I=S.platform.hub.get_inventory(defines.inventory.hub_main) for k,v in pairs(helpers.json_to_table('{kit}')) do local n=v-I.get_item_count(k) if n>0 then I.insert{{name=k,count=n}} end end"
    print(g.lua(f"""local F=game.forces.player F.research_all_technologies() local p=F.create_space_platform{{name='rule 90',planet='nauvis',starter_pack='space-platform-starter-pack'}} p.apply_starter_pack()
      local S=p.surface _G.PS=S.name S.platform.hub.get_or_create_control_behavior().read_contents=true {fill}
      local t={{}} for x=-9,-6 do for y=-5,-2 do t[#t+1]={{name='{F}',position={{x,y}}}} end end S.set_tiles(t) S.create_entity{{name='electric-energy-interface',position={{-7,-3}},force='player'}} rcon.print(S.name)"""))
    g.lua("local S=game.surfaces[_G.PS] S.request_to_generate_chunks({0,64},6) S.force_generate_chunk_requests() rcon.print(1)")
    g.text(encode(raft().page("first")))
    print("first", g.lua("""local S=game.surfaces[_G.PS] local i=game.create_inventory(1) i[1].import_stack(table.concat(_G.T)) local m=i[1].build_blueprint{surface=S,force='player',position={-3.5,5.5},build_mode=defines.build_mode.forced,raise_built=true} i.destroy() rcon.print(#m)"""))
    g.run(.7)
    g.text(book_)
    print(g.lua("""local S=game.surfaces[_G.PS] local d=S.find_entity('blueprint-deployer',{-1.5,6.5}) local W=defines.wire_connector_id.circuit_red
      rcon.print(tostring(d.get_wire_connector(W,true).connect_to(S.platform.hub.get_wire_connector(W,true),false))..' '..tostring(remote.call('seed','import',-2,6,table.concat(_G.T),_G.PS)))"""), len(book_), "characters")
    seen = 0
    while g.g.tick() < 3600 * 6 * rows:
        g.lua(f"local S=game.surfaces[_G.PS] {fill} rcon.print(1)")
        g.run(.25)
        n, low, gh = map(int, g.lua("local S=game.surfaces[_G.PS] local m,n=0,0 for _,d in pairs(S.find_entities_filtered{name='blueprint-deployer'}) do n=n+1 m=math.max(m,d.position.y) end rcon.print(n..' '..math.floor(m)..' '..S.count_entities_filtered{type='entity-ghost'})").split())
        r = (low - 5) // H4 + 1
        if r != seen:
            print(f"minute {g.g.tick()/3600:5.1f} row {r} rafts {n//2} ghosts {gh}", flush=True)
            seen = r
        if r > rows or (r == rows and gh == 0):
            break
    pts = g.j("(function() local S=game.surfaces[_G.PS] local o={} for _,d in pairs(S.find_entities_filtered{name='blueprint-deployer'}) do o[#o+1]={math.floor(d.position.x),math.floor(d.position.y)} end return o end)()")
    cells = sorted(c for c in {((x + 2) // 4, (y - 6) // H4) for x, y in pts if (y - 6) % H4 == 0} if c[1] < rows)
    for r in range(rows):
        print("".join("#" if (x, r) in cells else " " for x in range(-rows, rows + 1)))
    right = {(2 * i - r, r) for r in range(rows) for i in range(r + 1) if (i & (r - i)) == 0}      # Pascal's triangle, the odd numbers
    print("as the mathematics has it:", set(cells) == right, len(cells), len(right))
    svg(cells, rows)
    json.dump(cells, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "sierpinski.json"), "w"))
    g.g.save("end")
