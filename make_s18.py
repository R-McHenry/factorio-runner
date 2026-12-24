"""s18: Ember gets engines: water from ice, fuel from carbon, oxidizer from iron ore, one thruster behind; its three makers and two of its collectors give their places, one maker comes back on the west side."""
import json, lib
from lib import *
GONE = ["-5,1,-5,3", "-9,1,-6,3", "4,1,4,3", "5,1,8,3", "-4,4,4,4", "-4,5,4,7", "-4,9,-2,11", "2,9,4,11"]      # what the plan takes away on the platform first
if __name__ == "__main__":
    keep = dict(lib.POLES); lib.POLES.clear(); lib.POLES.update({k: v for k, v in json.load(open(os.path.join(OUT, "ember_poles.json"))).items() if k not in ("P_-2_4", "P_1_4", "P_4_4")})
    L = Lay("ember_ship"); P = "space-science-pack"
    L.add(CHEM, 6, 2, recipe="ice-melting"); L.ins(4, 2, "W", only="ice")
    L.add(A2, -7, 2, recipe=P); L.ins(-5, 1, "E"); L.ins(-5, 3, "W")
    L.pipe((5, 4), (-3, 4)); L.pipe((-3, 5), (-3, 5)); L.pipe((3, 5), (3, 5))
    L.add(CHEM, -2, 7, recipe="thruster-fuel"); L.add(LONG, -2, 5, "N", use_filters="true", filters=flt("carbon"))
    L.add(CHEM, 2, 7, recipe="thruster-oxidizer"); L.add(LONG, 2, 5, "N", use_filters="true", filters=flt("iron-ore"))
    L.add("thruster", 0, 14); L.pipe((-3, 9), (-3, 9)); L.pipe((-3, 12), (-3, 12)); L.tl("pump", -3, 10, "S", key="valve", **when("signal-S", 15));      # the valve on the fuel: the hub sends her speed as signal S
    L.pipe((3, 9), (3, 12)); L.pipe((2, 12), (2, 12))
    for x in (-6, 6): L.add("solar-panel", x, 13)
    L.pole((0, 5)); L.write()
    lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
    old = {tuple(map(int, c)) for c in __import__("re").findall(r"\{(-?\d+),(-?\d+)\}", open(os.path.join(HERE, "lua", "ember_floor.lua")).read())}
    need = sorted(set(L.used) | {(x, y) for x in range(-4, 5) for y in range(5, 13)} | {(x, 12) for x in range(-7, 8)}); need = [c for c in need if c not in old and not (-5 <= c[0] <= 4 and -5 <= c[1] <= 4)]
    print("ember_ship: floor", len(need))
    open(os.path.join(HERE, "lua", "ship_floor.lua"), "w").write("-- the floor Ember's engines want beyond what lies (written by make_s18.py): ARGS surface=platform-N\nlocal s, n = game.surfaces[ARGS.kv.surface], 0\nfor _, c in ipairs{" + ",".join("{%d,%d}" % c for c in need) + "} do if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name='tile-ghost', inner_name='space-platform-foundation', position={c[1]+0.5, c[2]+0.5}, force='player'} n = n + 1 end end\nrcon.print(n .. ' floor ghosts')\n")
