"""Every ring that stands, as one file: out/base.fkp. Pasted over itself it adds only what is new. `--opening`: see make_core.py."""
from make_field import *
L.take_in(OUT + "/oil_raw.fkp", "oil")
L.pole(-30, -17, tag="line"); L.pole(-30, -23, tag="line"); L.line((-42, 0), (-30, -17), tag="line", step=8); L.line((-30, -17), (-16, -7), tag="line", step=8)
L.line((4, 3), (9, -7), tag="line", step=8); L.line((9, -7), (14, -7), tag="line")
LATE = ("chemical-plant", "assembling-machine-2")
def early(k, e):
    """What stands before the white ring: not its machines, nor the crackers and the lubricant plant."""
    return not k.startswith(("white", "north", "east", "sun", "field", "rust", "blue.rust", "pad", "core.far", "core.more")) and not (e["tag"] == "oil" and e["name"] in LATE and (e["x"] < -50 or e["y"] < -13))
def recipes(new):
    for e in L.e.values():
        if e["name"] == "oil-refinery": e["raw"] = e["raw"].replace("recipe=advanced-oil-processing", "recipe=" + new).replace("recipe=basic-oil-processing", "recipe=" + new)
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K, B, W, U)]; gates_all(); L.powered(); L.check(g.blocking())
    recipes("basic-oil-processing")
    L.write("base_noask", lambda k, e: early(k, e) and not k.startswith("blue.ask"))
    print("blue:", dict(L.write("base", early)))
    L.write("white0", lambda k, e: not k.startswith(("core.far", "pad")) and (early(k, e) or k.startswith("white") and (any(t in k for t in ("belt@", "electric-pole", "combinator", "roboport@")))) )
    print("white frame:", dict(L.write("white1", lambda k, e: not k.startswith(("rust", "blue.rust", "north", "east", "sun", "field")) and not (e["tag"] == "oil" and e["name"] in LATE and not early(k, e)))))
    recipes("advanced-oil-processing")
    print("all:", dict(L.write("full", lambda k, e: not k.startswith(("rust", "blue.rust", "north", "east", "sun", "field")))))
    L.write("full0", lambda k, e: not k.startswith(("rust", "blue.rust", "north", "east", "sun", "field")) or any(t in k for t in ("belt@", "electric-pole", "combinator", "roboport@")))
    print("everything:", dict(L.write("full1")))
    keep = {tuple(l.split()[3].split(",")) for l in open(OUT + "/plant.fkp") if l.startswith("e ") and l.split()[2].startswith("pipe")}
    open(OUT + "/oil_sweep.lua", "w").write("""-- robots take up every pipe that is not the reactor's, so that the oil works can be piped afresh (written by make_all.py)
local keep, n = {}, 0 for _, c in pairs{""" + ",".join('"%s,%s"' % c for c in sorted(keep)) + """} do keep[c] = true end
local s = game.surfaces.nauvis
for _, e in pairs(s.find_entities_filtered{force = "player", type = {"pipe", "pipe-to-ground"}}) do if not keep[math.floor(e.position.x) .. "," .. math.floor(e.position.y)] then e.order_deconstruction("player") n = n + 1 end end
for _, e in pairs(s.find_entities_filtered{type = "entity-ghost", ghost_type = {"pipe", "pipe-to-ground"}}) do e.destroy() end
rcon.print(n .. " pipes to take up")
""")
