"""defence: posts of six turrets round home, in reach of its robots, which build them and keep them in rounds."""
from mend import *
from power import taken
HOME = (-80, -120, 185, 125)
POSTS = [(-28, 62), (12, 62), (-6, 64), (-52, 44), (36, 68), (-54, 4), (18, -54), (64, -78), (100, -106), (48, -54), (-44, 60), (58, 68), (140, -104), (176, -58), (-30, -12)]
FIRST = [(-28, 62), (-44, 60), (12, 62), (36, 68), (18, -54), (-30, -12), (64, -86), (100, -108), (134, -106)]          # where the first raids came from: south-west and north
def near(no, x, y, w=8, h=6):
    """The free ground nearest to a wanted spot: a border of one tile stays open round the turrets."""
    c = sorted(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-14, 15) for dy in range(-14, 15)))
    for _, a, b in c:
        if all((i, j) not in no for i in range(a - w // 2, a + w // 2) for j in range(b - h // 2, b + h // 2)): return a, b
def posts(r, at=POSTS, n=6):
    no = taken(r, *HOME); S = Sheet2()
    for x, y in at:
        q = near(no, x, y)
        if not q: r.say("no ground for a post at", x, y); continue
        S.merge(turrets(cluster(q[0], q[1] - 1, n, 3)))
    return S
def fill(r):
    """Home turrets low on rounds ask the robots for more."""
    return rounds(r, low=7, n=15, area=HOME)
def hangar(r, sp):
    """Construction robots that come into store go back to work by themselves: a storage chest that takes nothing else, and a hand into the roboport.
    Laid by the spider: when this was found missing the house had not one builder left, all were in the spider's trunk."""
    from run import Sheet2, SEC
    S = Sheet2(); S.tile("storage-chest", 7, 11); S.tile("inserter", 7, 10, 8); sp.load({"inserter": 1, "storage-chest": 1}, limit=5 * 60 * SEC); r.lay(S, "a hangar for the builders"); r.go(25 * SEC)
    r.say("hangar", r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='storage-chest',position={7.5,11.5},radius=.4}[1] if c then c.storage_filter='construction-robot' end rcon.print(tostring(c))"))
    t = sp.trunk().get("construction-robot", 0); sp.unload(keep=()); r.go(60 * SEC); r.say("builders at home", r.lua("rcon.print(game.surfaces.nauvis.find_entities_filtered{type='roboport',position={8,8},radius=2}[1].logistic_network.all_construction_robots)"), "of", t)

CROWD = {"construction-robot": 60, "logistic-robot": 160}          # as many as fly at home; the rest stay in store and the bench stops
def staff(r, keep=0):
    """Robots fresh off the bench lie in its chest until somebody asks: they are carried into the ports of the house, the emptiest first, and the hangar's hand is set going again.
    (42:29: 17 builders in chests, one in the air, and thirteen pipes missing for an hour.)"""
    from fk.game import write as W
    r.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='inserter',position={7.5,10.5},radius=.4}[1] if e then local c=e.get_or_create_control_behavior() c.connect_to_logistic_network=true c.logistic_condition={first_signal={type='item',name='construction-robot'},comparator='>',constant=0} end rcon.print(1)")
    out = {}
    for item in ("construction-robot", "logistic-robot"):
        n = r.stock(item) - keep
        if n < 2 or int(r.lua(f"local n=0 for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{{name='roboport',force='player',position={{8,8}},radius=3}}) do n=p.logistic_network.all_{item.replace('-', '_')}s end rcon.print(n)")) >= CROWD[item]: continue
        ports = [p for p in r.js(f"local o={{}} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{{type='roboport',force='player'}}) do local c=p.logistic_network if c and c.all_construction_robots+c.all_logistic_robots>20 and game.surfaces.nauvis.count_entities_filtered{{type='item-request-proxy',position=p.position,radius=1}}==0 then o[#o+1]={{math.floor(p.position.x),math.floor(p.position.y),p.get_item_count('{item}')}} end end return o")]
        ports.sort(key=lambda p: (p[2], abs(p[0] - 30) + abs(p[1])))
        for x, y, _ in ports[:4]:
            k = min(n, max(2, (r.stock(item) - keep) // 4 + 1))
            if k <= 0: break
            for f in W.carry(r.g, (x, y), item, k, "in", name="roboport").findings: r.say("staff", f.msg)
            n -= k; out[item] = out.get(item, 0) + k
    if out: r.say("robots to the ports", out)
