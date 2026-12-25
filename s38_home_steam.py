"""Stage 38: a second steam plant by the lake north-west of home, fed by rail. The far plant had been the base's only one, and a raid on its mine, belt or
water pipe had put everything out six times. The depot at (-79,9) becomes the stop `Home steam`; its coal train is the fourth."""
from s37_oil_boost import *
from line import unload, Plat
ST = dict(c=-81, end=8, side="n")
BX, Y0, ROWS = -86, -20, 4
def home_steam(rows=range(ROWS)):
    p = Plan("home steam"); q = unload(p, ST, True, item="coal", hand="fast-inserter", chest="iron-chest", belt_to=0)
    p.belt([(BX, 7), (BX, Y0)]); poles(p, [(BX+2, 13), (BX+2, 6)])
    boilers(p, rows)
    for x in range(BX-2, BX+3): p.add("pipe", x, Y0-1)
    p.raw("offshore-pump", -51.5, -34.5, 4); p.add("pipe", -53, -35)
    for a in (-54, -64, -74): dive(p, a, -35, a-9, -35)
    p.add("pipe", -84, -35); dive(p, -84, -34, -84, -25); [p.add("pipe", -84, y) for y in (-24, -23, -22)]
    big(p, [(-71, -6), (-62, 18)]); poles(p, [(BX+14, -2)]); return p
def boilers(p, rows):
    for r in rows:
        y = Y0+3*r
        p.ins(BX+1, y+1, E, "fast-inserter"); p.add("boiler", BX+2, y, E); p.add("steam-engine", BX+4, y, E); p.add("steam-engine", BX+9, y, E)
        p.ins(BX-1, y+1, W, "fast-inserter"); p.add("boiler", BX-3, y, W); p.add("steam-engine", BX-8, y, W); p.add("steam-engine", BX-13, y, W)
        if r % 2 == 0: poles(p, [(BX+1, y+2), (BX-1, y+2), (BX+14, y+2), (BX-14, y+2)])
def name_stop():
    return lua("for _,e in pairs(S.find_entities_filtered{name='train-stop',position={-79,9},radius=1.5}) do e.backer_name='Home steam' P(e.backer_name,e.trains_limit) end")
def coal4(): return new_train("Coal 4", "coal", "Coal mine", "Home steam", c=-177)
def coal4_go():
    print(go_group("Coal 4", "coal")); return calls("Coal 4", [("Coal mine", "full", 120), ("Home steam", "empty", 120)], "Coal mine")
def more_poles():
    """the poles between the groups; they are built without wires by a blueprint, so tie() joins every pair within reach"""
    p = Plan("top poles"); poles(p, [(BX+7, Y0-1), (BX+14, Y0-1), (BX-7, Y0-1), (BX-14, Y0-1), (-84, 1), (-84, -5)]); return p
def tie(box=(-103, -40, -45, 32), reach=9):
    E_ = jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type='electric-pole',area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do R[#R+1]={{e.position.x,e.position.y}} end")
    n = 0
    for i, a in enumerate(E_):
        for b in E_[:i]:
            if math.hypot(a[0]-b[0], a[1]-b[1]) <= reach: n += wire(*a, *b) is True or 0
    return n, jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type='electric-pole',area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do local k='n'..e.electric_network_id R[k]=(R[k] or 0)+1 end")
def station_lasers():
    """the coal mine's station and the line's pole beside it were razed twice: lasers all round, on the north and west most"""
    Q = [(312, -176), (312, -168), (312, -160), (316, -152), (320, -186), (328, -186), (336, -180), (344, -172), (344, -160), (326, -148), (336, -186), (306, -172)]
    ok = [q for q in Q if not standing(laser_posts([q], "t"))]; p = laser_posts(ok, "station lasers"); p.place(); return ok
