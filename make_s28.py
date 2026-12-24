"""s28: the freighter: Wren with a cargo bay (twenty slots more) in the place of her right furnace and right stern gun; the bay is built on the bare hub before the load comes."""
import re, os, json, lib
from lib import *
src = open(os.path.join(HERE, "make_s20.py")).read()
def sub(a, b):
    global src
    assert a in src, a; src = src.replace(a, b)
sub('Lay("wren")', 'Lay("freighter")'); sub('"wren_guns"', '"freighter_guns"'); sub('("wren_floor", need), ("wren_floor1"', '("freighter_floor", need), ("freighter_floor1"')
sub('L.add("electric-furnace", 6, -3); hand(4, -3, "W", "iron-plate", 400, only="iron-ore"); hand(4, -2, "E")', 'L.tl("cargo-bay", 4, -4)')
sub('((5, -1, 4, -1, "W"), (-7, -1, -5, 0, "E"))', '((-7, -1, -5, 0, "E"),)')
if __name__ == "__main__":
    exec(compile(src, "make_s20.py", "exec"))
    keep = dict(lib.POLES); lib.POLES.clear(); B = Lay("freighter_bay"); B.tl("cargo-bay", 4, -4); B.write(); lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
    cells = ",".join("{%d,%d}" % (x, y) for x in range(5, 8) for y in range(-4, 0))
    t = open(os.path.join(HERE, "lua", "freighter_floor.lua")).read()
    open(os.path.join(HERE, "lua", "bay_floor.lua"), "w").write(re.sub(r"ipairs\{.*?\}\} do", lambda m: "ipairs{" + cells + "} do", t, count=1, flags=re.S))
