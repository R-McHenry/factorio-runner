"""The freighter: one sushi ring west of the hub. North of it (the front) turrets and collectors, inside it crushers, furnace and the
magazine maker, south of it the drive: ice, carbon and iron ore go from the ring into plants that stand mouth to mouth with the
thruster, so there is not one pipe. Writes out/ship.fkp, out/ship1.fkp (no collectors), out/ship_floor.lua."""
from sushi import *
SIZE.update({"crusher": (2, 3), "asteroid-collector": (3, 3), "electric-furnace": (3, 3), "thruster": (4, 5)})
L = Lay(); O = Ring(L, "ship"); X0, X1, YT, YL = -27, -6, -6, 0
O.run([(X0, YT), (X1, YT), (X1, YL), (X0, YL)], reader=(X1, -3))
CH = ["metallic-asteroid-chunk", "carbonic-asteroid-chunk", "oxide-asteroid-chunk"]; AM = "firearm-magazine"
# the front
for x in (-23, -16, -9):
    L.put("asteroid-collector", x, YT - 3, tag="ship.catch")
    for d, c in zip((-1, 0, 1), CH): O.hand(x + d, YT - 1, "N", items=[c], limit=(c, 26), tag="catch")
def gun(x, y, hx, hy, d): L.put("gun-turret", x, y, tag="ship.gun"); O.hand(hx, hy, d, items=[AM], tag="gun")
for x in (-26, -19, -12, -5): gun(x, YT - 2, x - 1, YT - 1, "S")
for x in (-25, -21, -18, -14, -11, -7): O.pole(x, YT - 1)
for y in (-5, -1): gun(X0 - 2, y + 1, X0 - 1, y, "E")
O.pole(X0 - 1, -3)
# inside
for x0, c, prod, n in ((-26, 0, "iron-ore", 60), (-23, 1, "carbon", 40), (-20, 2, "ice", 50)):
    L.put("crusher", x0 + 1, YT + 3, tag="ship.crush", recipe=CH[c].replace("-chunk", "-crushing"))
    O.hand(x0, YT + 1, "N", items=[CH[c]], tag="crush"); O.hand(x0 + 1, YT + 1, "S", limit=(prod, n), tag="crush")
L.put("electric-furnace", -16, YT + 3, tag="ship.melt"); O.hand(-17, YT + 1, "N", items=["iron-ore"], tag="melt"); O.hand(-16, YT + 1, "S", limit=("iron-plate", 20), tag="melt")
L.put("assembling-machine-2", -12, YT + 3, tag="ship.ammo", recipe=AM); O.hand(-13, YT + 1, "N", items=["iron-plate"], tag="ammo"); O.hand(-12, YT + 1, "S", limit=(AM, 30), tag="ammo")
for x in (-24, -21, -18, -14, -10): O.pole(x, YT + 3)
O.guard(-8, YT + 3)
# the drive
T = -18; CY = YL + 3
L.put("thruster", T + 2, CY + 3, tag="ship.drive")
for x, d, rec, it in ((T - 5, "W", "ice-melting", "ice"), (T - 2, "W", "thruster-fuel", "carbon"), (T + 5, "E", "thruster-oxidizer", "iron-ore"), (T + 8, "E", "ice-melting", "ice")):
    L.put("chemical-plant", x, CY, d, tag="ship.drive", recipe=rec); O.hand(x, YL + 1, "N", items=[it], tag="drive")
for x in (T - 7, T + 1, T + 10): O.pole(x, YL + 1)
O.pole(T - 3 - 1, YL + 1); O.pole(T + 6, YL + 1)
for x in (X0, X1): gun(x + (x == X0), YL + 3, x, YL + 1, "N")
# overboard, on the west side
# sun
for y0 in (-7, 6):
    for r in (0, 1):
        y = y0 + (-3 if y0 < 0 else 3) * r
        for x in (-2, 1, 5): L.put("solar-panel", x, y + (1 if y0 < 0 else 0), tag="ship.sun")
O.pole(3, -6); O.pole(3, 6); O.pole(-5, 4); O.pole(-4, 4) if False else None
O.pole(-5, -3); O.pole(5, 0); O.pole(3, -9); O.pole(3, 9)
O.hand(-5, -1, "W", "fast-inserter", items=[AM, "ice", "iron-ore", "carbon"], tag="hub") if False else None
if __name__ == "__main__":
    L.wire_up(); L.even(O); L.powered(); L.check()
    n = L.write("ship"); L.write("ship1", lambda k, e: e["name"] != "asteroid-collector")
    hull = {(x, y) for x in range(X0, X1 + 1) for y in range(YT, YL + 1)} | {(x, y) for x in range(X0, X1 + 1) for y in (YT - 1, YL + 1)} | set(L.at) | {(x, y) for x in range(-4, 7) for y in (-5, 4)}
    floor = {(x, y) for x in range(-5, 5) for y in range(-5, 5)}; todo = set(hull); more = True
    while more:
        more = {c for c in todo if any((c[0] + a, c[1] + b) in floor for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}; floor |= more; todo -= more
    print("cut off:", sorted(todo)); print(dict(n), "floor", len(hull))
    open(OUT + "/ship_floor.lua", "w").write("-- foundation ghosts of the ship, laid by its hub (written by make_ship.py). ARGS name=PLATFORM\nlocal n, C = 0, {" + ",".join("{%d,%d}" % c for c in sorted(hull)) + """}
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name and p.surface then local s = p.surface
  for _, c in pairs(C) do if s.get_tile(c[1], c[2]).name == "empty-space" and s.create_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {c[1] + .5, c[2] + .5}, force = "player"} then n = n + 1 end end end end
rcon.print(n .. " cells of floor asked")
""")
