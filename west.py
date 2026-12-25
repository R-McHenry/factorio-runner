"""The western shuttle: the station kit a third time, on a railway of its own. 364,000 iron ore at (-157..-142, 72..86), a hundred tiles west of the wall.
One straight track, one train with an engine at each end (needs no loop, no junction, no signal), the kit's Load and Drop without their cabinet of combinators
(one source, one customer: nothing to decide). The ore leaves on the home mine's second belt. Three roboports carry the building, four gun crosses fed by robots guard it.
  python west.py bench   draws it on a free bench     python west.py lay   ghosts in the real game     python west.py train   the rolling stock, after the track stands"""
from s22_walls import *
import math
from railkit import *
from parts import mine
B = "big-electric-pole"
Y, WEST, EAST = 77, -138, -34
def want(**kw): return {"request_filters": {"sections": [{"index": 1, "filters": [{"index": 1, "name": k.replace("_", "-"), "quality": "normal", "comparator": "=", "count": n} for k, n in kw.items()]}]}}
def plain(S):
    """The kit without its cabinet: stops keep a limit of one train."""
    gone = [k for k in S.e if k[0] in ("arithmetic-combinator", "decider-combinator", "constant-combinator", "radar")]
    for k in gone: del S.e[k]
    for k in S.e:
        if k[0] == "train-stop": S.e[k].pop("control_behavior", None)
    S.wires = [w for w in S.wires if w[0] in S.e and w[2] in S.e and w[1] == COPPER]
def cross(S, x, y, py):
    """Four guns round one requester chest; robots bring the magazines."""
    S.tile("requester-chest", x, y, **want(piercing_rounds_magazine=20))
    for dx, dy, d, tx, ty in ((0, -1, 8, 0, -3), (0, 1, 0, 0, 2), (-1, 0, 4, -3, 0), (1, 0, 12, 2, 0)): S.tile("inserter", x + dx, y + dy, d); S.tile("gun-turret", x + tx, y + ty)
    return S.tile(MP, x + 1, y + py)
def shuttle():
    S = Sheet2(); t = Turtle(S, WEST, Y, 4); lane(t, EAST - WEST, signals=False)
    station(S, (EAST, Y, 4), "iron-ore", "drop", radar=False, chest="iron-chest"); a, z = station(S, (WEST, Y, 12), "iron-ore", "load", radar=False, chest="iron-chest", belt_dir=8); plain(S)
    F = Frame(S, (EAST, Y, 4))
    for at in (4.5, 24.5): F.put("fast-inserter", at, 1.5, 4); x, y = F.at(at, 2.5); S.put("requester-chest", x, y, 0, **want(coal=50))      # both engines take coal at the Drop, from the robots
    S.belt((-57, 82), (-57, 84), (-36, 84), (-36, 82), (-33, 82))
    p1 = mine(S, -157, 76, 2); p2 = mine(S, -157, 83, 2); S.belt((-157, 76), (-140, 76), (-140, 72), (-131, 72)); S.belt((-157, 83), (-141, 83), (-141, 77)); S.wire(p1[-1], p2[-1])
    home = S.put(MP, -40.5, 83.5); m = S.tile(MP, -47, 88); b0 = S.put(B, -45, 87); S.wire(home, m); S.wire(m, b0); S.tile("roboport", -52, 86); last = b0
    for x, y in ((-72, 87), (-97, 87), (-125, 86)): b = S.put(B, x, y); S.wire(last, b); last = b
    S.put("roboport", -94, 87); S.put("roboport", -128, 86)
    P = lambda x, y: next(k for k in S.e if k[0] == MP and abs(k[1] - x) < .1 and abs(k[2] - y) < .1)
    a = S.tile(MP, -128, 81); S.wire(last, a); S.wire(a, P(-124.5, 74.5)); c = S.tile(MP, -139, 74); S.wire(P(-131.5, 74.5), c); S.wire(c, p1[-1])
    S.wire(cross(S, -150, 68, 1), p1[1]); S.wire(cross(S, -128, 66, 1), P(-124.5, 74.5)); S.wire(cross(S, -150, 90, -1), p2[1]); S.wire(cross(S, -128, 92, -1), last)
    d = [k for k in S.e if k[0] == MP and k[2] == 79.5 and k[1] > -60]; S.wire(d[0], S.tile(MP, -39, 82) if False else home) if False else None
    q = min(d, key=lambda k: -k[1]); n = S.tile(MP, -38, 81); S.wire(q, n); S.wire(n, home); return S
def rolling():
    S = Sheet2(); ids = []
    for i, n in enumerate(("locomotive", "cargo-wagon", "cargo-wagon", "locomotive")):
        ids.append(S.put(n, EAST - 3 - 7 * i, Y, 0, orientation=.25 if i < 3 else .75, **({"items": [{"id": {"name": "coal"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": 20}]}}]} if n == "locomotive" else {})))
    S.trains.append(([ids[0], ids[3]], {"group": "West", "records": [
        {"station": LOAD, "wait_conditions": [{"compare_type": "or", "type": "full"}, {"compare_type": "or", "type": "inactivity", "ticks": 1800}]},
        {"station": drop_name("iron-ore"), "wait_conditions": [{"compare_type": "or", "type": "empty"}]}]})); return S
POSTS = [((-140, 93), (-149, 89)), ((-157, 90), (-149, 89)), ((-156, 70), (-149, 69)), ((-140, 69), (-149, 69)), ((-118, 92), (-127, 91))]
def arm(r, n=38):
    """The first mine out here fell within half an hour: guns without rounds, big biters at evolution .74, thirty-six builders lost mending it. Laser turrets need no rounds;
    there was no steel for new ones, so the ones of the home ring that have killed least move out here."""
    import time
    r.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',ghost_name='laser-turret'}) do if e.position.x>-64 then e.destroy() end end rcon.print(1)")      # 51 old drawings at home took the first thirty
    L = r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='laser-turret',force='player',area={{20,-120},{150,105}}}) do o[#o+1]={e.kills,e.position.x,e.position.y} end return o"); L.sort(key=lambda k: (k[0] > 25, k[1])); r.say("lasers", len(L), "kills of the least", [k[0] for k in L[:n:6]])
    r.lua("for _,p in pairs{" + ",".join(f"{{{x},{y}}}" for _, x, y in L[:n]) + "} do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='laser-turret',position=p,radius=.3}) do e.order_deconstruction('player') end end rcon.print(1)")
    S = Sheet2()
    for (x, y), (px, py) in POSTS:
        for i in range(3): S.tile("laser-turret", x - 3 + 2 * i, y - 3); S.tile("laser-turret", x - 3 + 2 * i, y)
        S.wire(S.tile(MP, x - 1, y - 1), S.tile(MP, px, py))
    for i in range(4): S.tile("laser-turret", -42 + 2 * i, 86); S.tile("laser-turret", -42 + 2 * i, 88)      # and eight at the Drop: the second try took them from this corner and the raid came in here
    S.wire(S.tile(MP, -39, 85), S.put(MP, -40.5, 83.5))
    from bay_air import ask
    r.say("crosses that take plain rounds", ask(r, [(-149.5, 68.5), (-127.5, 66.5), (-149.5, 90.5), (-127.5, 92.5)], "firearm-magazine", 50))
    print("clashes", clashes(S)); r.lay(S, "thirty lasers round the western mine")
L_AIR, D_AIR = [(-129.5, 74.5), (-126.5, 74.5), (-122.5, 74.5), (-119.5, 74.5)], [(-42.5, 79.5), (-45.5, 79.5), (-49.5, 79.5), (-52.5, 79.5)]
L_AIR2, D_AIR2 = [(-130.5, 74.5), (-127.5, 74.5), (-123.5, 74.5), (-120.5, 74.5)], [(-43.5, 79.5), (-46.5, 79.5), (-50.5, 79.5), (-53.5, 79.5)]
def air(r, L_AIR=L_AIR, D_AIR=D_AIR):
    """Before there are wagons: four chests of the Load become provider chests, four of the Drop requester chests, and the carriers do the train's work between the same two stations."""
    import time
    for (x, y) in L_AIR + D_AIR: r.decon(math.floor(x), int(y), math.floor(x), int(y), ["iron-chest"])
    for _ in range(40):
        time.sleep(.5)
        if r.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{name='iron-chest',to_be_deconstructed=true})") == "0": break
    S = Sheet2(); [S.put("passive-provider-chest", *p, bar=20) for p in L_AIR]; [S.put("requester-chest", *p, **want(iron_ore=600)) for p in D_AIR]; r.lay(S, "ore by air between the two stations")
if __name__ == "__main__":
    a = sys.argv[1]; S = shuttle(); print(S.bill()); from run import clashes; print("clashes", clashes(S))
    if a == "lay":
        r = Run(log=False)
        r.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',area={{-60,76},{-34,88}}}) do e.destroy() end rcon.print(1)")
        print(r.decon(-63, 76, -62, 77, ["stone-wall"])); r.lay(S, "the western shuttle")
    if a == "train":
        r = Run(log=False); r.lay(rolling(), "a train with two heads")
    if a == "air": air(Run(log=False))
    if a == "arm": arm(Run(log=False))
    if a == "all": r = Run(log=False); arm(r); air(r)
    if a == "air2": air(Run(log=False), L_AIR2, D_AIR2)
