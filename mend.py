"""mend: puts back what biters took. The drawings are the memory: what they say and the map lacks is laid again, turrets short of rounds
ask for more, and the spider walks only to the places that wait for something."""
from s8_east import *
import town1, town2
from fk.game import write as W
FAR = (194, -260, 620, 400)
SHEETS = {"town 1": lambda: town1.whole(), "town 2": lambda: town2.whole2()[0]}
def lost(r, S):
    have = {(a, b, c) for a, b, c in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player'}) do o[#o+1]={e.type=='entity-ghost' and e.ghost_name or e.name,e.position.x,e.position.y} end return o")}
    return sorted(k for k in S.e if k[:3] not in have and k[0] not in ("locomotive", "cargo-wagon"))
def patch(S, k):
    """Only the missing pieces of a drawing, with whatever they are wired to: what stands keeps its settings."""
    P = Sheet2(); miss = set(k); P.wires = [w for w in S.wires if w[0] in miss or w[2] in miss]
    for q in miss | {a for w in P.wires for a in (w[0], w[2])}: P.e[q] = S.e[q]
    return P
def rounds(r, low=6, n=10, area=FAR, kind="piercing-rounds-magazine"):
    """Turrets short of rounds ask for more, as a player's click on their ammunition slot does."""
    return int(r.lua(f"""local S=game.surfaces.nauvis local n=0 for _,t in pairs(S.find_entities_filtered{{name='gun-turret',force='player',area={{{{{area[0]},{area[1]}}},{{{area[2]},{area[3]}}}}}}}) do
local inv=t.get_inventory(defines.inventory.turret_ammo) local c=inv.get_item_count() local wait=S.count_entities_filtered{{type='item-request-proxy',position=t.position,radius=0.8}}
if c<{low} and wait==0 then local kind=c>0 and inv[1].name or '{kind}'
S.create_entity{{name='item-request-proxy',position=t.position,force='player',target=t,modules={{{{id={{name=kind}},items={{in_inventory={{{{inventory=defines.inventory.turret_ammo,stack=0,count={n}-c}}}}}}}}}}}} n=n+1 end end rcon.print(n)"""))
def asked(r, area=FAR):
    """What the ghosts and the requests of an area want, and where: ({item: n}, [(x, y)])."""
    d = r.js(f"""local g,at={{_=0}},{{}} local A={{{{{area[0]},{area[1]}}},{{{area[2]},{area[3]}}}}} local S=game.surfaces.nauvis
local function add(i,n) g[i]=(g[i] or 0)+n end
for _,e in pairs(S.find_entities_filtered{{name='entity-ghost',area=A}}) do local i=e.ghost_prototype.items_to_place_this[1] add(i.name,i.count) at[#at+1]={{e.position.x,e.position.y}} for _,q in pairs(e.item_requests) do add(q.name,q.count) end end
for _,p in pairs(S.find_entities_filtered{{type='item-request-proxy',area=A}}) do for _,q in pairs(p.item_requests) do add(q.name,q.count) end at[#at+1]={{p.position.x,p.position.y}} end return {{g=g,at=at}}""")
    d["g"].pop("_"); return d["g"], [tuple(p) for p in (d["at"] or [])]
def stops(at, route, reach=14):
    """The fewest points of a proven route that see every place, in the route's order."""
    left = set(at); pick = set()
    while left:
        i = max(range(len(route)), key=lambda i: sum(abs(x - route[i][0]) <= reach and abs(y - route[i][1]) <= reach for x, y in left))
        seen = {(x, y) for x, y in left if abs(x - route[i][0]) <= reach and abs(y - route[i][1]) <= reach}
        if not seen: break
        pick.add(i); left -= seen
    return [route[i] for i in sorted(pick)], left
ROAD = ROUTE + [(266, -56), (284, -58), (300, -58), (208, 30), (224, 40), (237, -20), (237, -44), (469, 12), (469, -4), (252, -66), (262, 70), (404, 66)]
def crew(r, sp, n=10):
    """The spider's crew: robots order some of their own kind out of the home port into store (the hangar's hand rests meanwhile), the rest stay
    and keep the house. Never all of them: once every builder was in the trunk and nobody was left to mend the smelter."""
    have = lambda: int(r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(v.logistic_cell.logistic_network.all_construction_robots)"))
    if have() >= n // 2: return
    hand = lambda on: r.lua(f"local e=game.surfaces.nauvis.find_entities_filtered{{name='inserter',position={{7.5,10.5}},radius=.4}}[1] if e then local c=e.get_or_create_control_behavior() c.connect_to_logistic_network={'false' if on else 'true'} c.logistic_condition={{first_signal={{type='item',name='construction-robot'}},comparator='<',constant=0}} end rcon.print(1)")
    ports = sorted(((q["n"], q["x"], q["y"]) for q in r.js("local o={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='roboport',force='player'}) do o[#o+1]={n=p.get_inventory(defines.inventory.roboport_robot).get_item_count('construction-robot'),x=math.floor(p.position.x),y=math.floor(p.position.y)} end return o")), reverse=True)
    home = sum(q[0] for q in ports); k = left = min(n, home * 2 // 3)
    hand(False)
    if r.stock("construction-robot") < n:
        for q, x, y in ports:
            if left > 0 and q > 0: t = min(q, left); left -= t; [r.say("crew", f.msg) for f in W.carry(r.g, (x, y), "construction-robot", t, "out", name="roboport").findings]
        if k: r.wait(lambda: r.stock("construction-robot") >= k, "", every=5 * SEC, limit=90 * SEC)
        elif not k: r.wait(lambda: r.stock("construction-robot") > 0, "", every=10 * SEC, limit=4 * MIN)          # none idle: the next ones off the bench
    m = min(n, r.stock("construction-robot"))
    if m: sp.load({"construction-robot": m}, limit=3 * MIN)
    hand(True); r.say("spider's crew:", have(), "of", home, "at home")
def mend(r, w, sp, sheets=SHEETS, road=ROAD, extra=(), limit=60 * MIN):
    for n, f in sheets.items():
        S = f(); k = lost(r, S)
        if k: r.say(n, "lacks", len(k), dict(__import__("collections").Counter(a[0] for a in k))); r.lay(patch(S, k), n)
    r.say("turrets ask for rounds:", rounds(r)); g, at = asked(r)
    for a, b in extra: g[a] = g.get(a, 0) + b
    if not g: return True
    crew(r, sp)
    r.say("to bring", g); keep, w.want = w.want, dict(g); w.until(lambda: not {k: 1 for k in g if r.stock(k) < g[k]}, "parts to mend", limit=limit); w.want = keep          # the bench does nothing else meanwhile
    sp.load(g); go, out = stops(at, road)
    if out: r.say("no road to", sorted(out)[:8])
    sp.build(go)
    sp.crew_in(); sp.walk((14, 4)); g, at = asked(r); r.say("after mending", g); return not g
if __name__ == "__main__":
    r = Run(); print(rounds(r, 0), asked(r)[0])
