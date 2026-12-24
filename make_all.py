"""Every ring that stands, as one file: out/base.fkp. Pasted over itself it adds only what is new. `--opening`: see make_core.py."""
from make_white import *
L.take_in(OUT + "/oil_raw.fkp", "oil")
L.pole(-30, -17, tag="line"); L.pole(-30, -23, tag="line"); L.line((-42, 0), (-30, -17), tag="line", step=8); L.line((-30, -17), (-16, -7), tag="line", step=8)
L.line((4, 3), (9, -7), tag="line", step=8); L.line((9, -7), (14, -7), tag="line")
LATE = ("chemical-plant", "assembling-machine-2")
def early(k, e):
    """What stands before the white ring: not its machines, nor the crackers and the lubricant plant."""
    return not k.startswith(("white", "pad", "core.far", "core.more")) and not (e["tag"] == "oil" and e["name"] in LATE and (e["x"] < -50 or e["y"] < -13))
def recipes(new):
    for e in L.e.values():
        if e["name"] == "oil-refinery": e["raw"] = e["raw"].replace("recipe=advanced-oil-processing", "recipe=" + new).replace("recipe=basic-oil-processing", "recipe=" + new)
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K, B, W)]; L.powered(); L.check(g.blocking())
    recipes("basic-oil-processing")
    L.write("base_noask", lambda k, e: early(k, e) and not k.startswith("blue.ask"))
    print("blue:", dict(L.write("base", early)))
    print("white frame:", dict(L.write("white1", lambda k, e: not (e["tag"] == "oil" and e["name"] in LATE and not early(k, e)))))
    recipes("advanced-oil-processing")
    print("all:", dict(L.write("full")))
