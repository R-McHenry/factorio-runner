"""s17: yellow and purple science inside the ring, east of the middle roboport; iron sticks where the pipe maker was."""
from lib import *
from make_s1 import slot
if __name__ == "__main__":
    a = Lay("s17a_yellow"); Y = "utility-science-pack"
    a.add(A2, -36, -86, recipe="flying-robot-frame"); a.ins(-34, -86, "W"); a.add(A2, -32, -86, recipe=Y)
    a.ins(-36, -88, "N"); a.add(REQ, -36, -89, **reqs(battery=20, steel_plate=10, electronic_circuit=20, electric_engine_unit=10))
    a.ins(-32, -88, "N"); a.add(REQ, -32, -89, **reqs(processing_unit=20, low_density_structure=30)); a.ins(-30, -86, "W", **limit(Y, 1500)); a.add(PASS, -29, -86, bar=8)
    a.pole((-30, -84)); a.write()
    b = Lay("s17b_purple"); P = "production-science-pack"
    b.add(A2, -36, -82, recipe="rail"); b.ins(-34, -82, "W"); b.add(A2, -32, -82, recipe=P)
    b.ins(-36, -84, "N"); b.add(REQ, -36, -85, **reqs(stone=50, steel_plate=50, iron_stick=50)); b.ins(-32, -84, "N"); b.add(REQ, -32, -85, **reqs(electric_furnace=3, productivity_module=3))
    b.ins(-30, -82, "W", **limit(P, 1500)); b.add(PASS, -29, -82, bar=8); b.write()
    c = Lay("s17c_stick"); c.add(A1, -32, -93, recipe="iron-stick"); c.ins(-33, -91, "N", **limit("iron-stick", 300)); c.add(STORE, -33, -90, bar=4, **only("iron-stick")); c.write()
    s = Lay("_shop_efurnace"); slot(s, -40, recipe="electric-furnace", stock=20, bar=2, out=PASS, am=A2, stone_brick=40); s.write()
    s = Lay("_shop_prod36"); slot(s, -36, recipe="productivity-module", stock=20, bar=2, out=PASS, am=A2, req=False); s.write()
