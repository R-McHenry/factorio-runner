"""guard: every few minutes a look over the line, as a player would at the map. A nest that has settled near it is struck with
turret stands the spider sets up; then what was lost is laid again."""
from mend import *
import power, defence, armsblock
SITES = [(x, 23) for x in range(100, 310, 30)] + [(231, -10), (237, -40), (290, -48), (180, 50), (275, 50), (335, 40), (380, 47), (420, 47), (470, 40), (475, 0), (482, -45), (475, -90), (495, -130), (540, -143), (312, -57), (252, -66)]
HOMES = [(-30, 60), (12, 60), (50, 60), (95, 45), (-60, 10), (40, -50), (120, -100), (180, -60)]
HOME_ROAD = [(-30, 56), (14, 60), (45, 70), (80, 60), (110, 50), (20, -52), (62, -74), (110, -100), (170, -62), (-54, 10)]
KIT = {"gun-turret": 48, "piercing-rounds-magazine": 700}
ARMS = {"rocketry": 60, "laser-weapons-damage-1": 100, "laser-shooting-speed-1": 50, "physical-projectile-damage-3": 220, "weapon-shooting-speed-3": 220, "physical-projectile-damage-4": 300, "weapon-shooting-speed-4": 300}
def arms(r):
    """Once the store holds enough grey packs, the next stronger round goes to the head of the queue."""
    left = [t for t in ARMS if not r.known(t)]
    if left and r.agenda and r.agenda[0] not in ARMS and r.stock("military-science-pack") + r.in_labs("military-science-pack") >= ARMS[left[0]]:
        r.agenda.insert(0, left[0]); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); r.say("learning", left[0])
FLEET = 4
def drivers(r):
    """A train that lost a car stands in manual control and everything queues behind it: it is taken away, and a whole new one set down in the home
    depot once that is free. A rebuilt whole one only wants its switch turned."""
    n = r.lua("""local a,b,c=0,0,0 for _,t in pairs(game.train_manager.get_trains{}) do if #t.carriages<3 then for _,k in pairs(t.carriages) do if k.order_deconstruction('player') then b=b+1 end end else c=c+1 if t.manual_mode then t.manual_mode=false a=a+1 end end end
c=c+game.surfaces.nauvis.count_entities_filtered{name='entity-ghost',ghost_name='locomotive'} rcon.print(a..' '..b..' '..c)""").split()
    if n[0] != "0" or n[1] != "0": r.say("trains: set to automatic", n[0], "cars of broken ones taken away", n[1])
    x, y, h = town1.N["depot"][0]
    if int(n[2]) < FLEET and r.stock("locomotive") and r.stock("cargo-wagon") >= 2 and r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{type={{'locomotive','cargo-wagon'}},area={{{{{x - 32},{y - 2}}},{{{x + 6},{y + 3}}}}}}})") == "0":
        put_train(r, town1.N["depot"][0]); r.say("a new train for the fleet")
def pits(r):
    """The brick furnaces of the stone pit and the steel row on the plate belt have no belt of coal: robots bring them fifty now and then."""
    for x, y in r.js("local o={} local S=game.surfaces.nauvis for _,e in pairs(S.find_entities_filtered{name='stone-furnace',force='player',position={105,-5},radius=60}) do if e.get_fuel_inventory().get_item_count()<8 and S.count_entities_filtered{type='item-request-proxy',position=e.position,radius=0.8}==0 then o[#o+1]={math.floor(e.position.x),math.floor(e.position.y)} end end return {o=o}")["o"] or []: r.carry(x, y, "coal", 40, name="stone-furnace")
def mine_posts():
    """Guns on the northern side of the iron mine: raids from the coal country took its eastern half three times."""
    S = Sheet2(); [S.merge(turrets(cluster(x, y, 6, 3))) for x, y in ((272, -72), (292, -72), (304, -44))]; return S
class Guard:
    def __init__(s, r, w, sp, sites=SITES + HOMES, reach=100, every=6 * MIN): s.r, s.w, s.sp, s.sites, s.reach, s.every = r, w, sp, sites, reach, every; s.last = 0; s.busy = False; s.sheets = dict(SHEETS); s.road = ROAD + HOME_ROAD; s.pause = {}
    coal = False
    most = 14                                                      # more spawners and worms than this and the biters soak up every rocket: 25 cost two spiders (37:36, 38:25)
    def foes(s):
        at = ",".join(f"{{{x},{y}}}" for x, y in s.sites)
        return [tuple(p) for p in s.r.js(f"""local seen,o={{}},{{}} for _,p in pairs{{{at}}} do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type='unit-spawner',force='enemy',position=p,radius={s.reach}}}) do if not seen[e.unit_number] then seen[e.unit_number]=true o[#o+1]={{math.floor(e.position.x),math.floor(e.position.y)}} end end end return {{o=o}}""")["o"] or []]
    def around(s, x, y, rad=40): return [tuple(p) for p in s.r.js(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type={{'unit-spawner','turret'}},force='enemy',position={{{x},{y}}},radius={rad}}}) do o[#o+1]={{math.floor(e.position.x),math.floor(e.position.y)}} end return {{o=o}}")["o"] or []]
    def rockets(s): return int(s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(not v and 0 or v.get_inventory(defines.inventory.spider_ammo).get_item_count('rocket')+v.get_inventory(defines.inventory.spider_trunk).get_item_count('rocket'))"))
    def shots(s): return s.rockets() + s.r.stock("rocket")
    def tubes(s):
        """Rockets from the trunk into the four tubes, as a player drags them over in the spider's window."""
        s.r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] local a,t=v.get_inventory(defines.inventory.spider_ammo),v.get_inventory(defines.inventory.spider_trunk) for i=1,#a do local have=a[i].valid_for_read and a[i].count or 0 local n=math.min(100-have,t.get_item_count('rocket')) if n>0 and (have==0 or a[i].name=='rocket') then t.remove{name='rocket',count=n} if have==0 then a[i].set_stack{name='rocket',count=n} else a[i].count=have+n end end end rcon.print(1)")
    def strike(s, nest):
        """The spider walks to 33 tiles from the nearest spawner or worm, out of their reach, and lets its rockets fly: a free bench cleared 22 with 250.
        Against a big nest it first sets up sixteen guns seven tiles behind itself: they take the biters, the rockets the nest."""
        r, sp = s.r, s.sp; al = s.around(*nest)
        if len(al) > s.most: r.say("too big for the spider:", nest, len(al)); s.pause[nest] = r.tick + 10 * 60 * MIN; return False
        want = min(1000, 14 * len(al) + 100); s.tubes(); big = len(al) > 6; KIT = {"gun-turret": 16, "piercing-rounds-magazine": 160} if big else {}
        t = sp.trunk()
        if s.rockets() < want or any(t.get(k, 0) < n for k, n in KIT.items()):
            crew(r, sp); sp.load({**{k: 2 * n for k, n in KIT.items() if r.stock(k) >= 2 * n}, "rocket": max(0, min(want + 200, 1000, r.stock("rocket") + s.rockets()) - s.rockets() + t.get("rocket", 0))}, limit=4 * MIN); s.tubes()
        if s.rockets() < min(1000, 12 * len(al) + 100) or sp.hp() < 2400: r.say("not enough for", nest, len(al), "rockets", s.rockets(), "health", int(sp.hp())); s.pause[nest] = r.tick + 15 * MIN; return False
        r.say("strike at", nest, len(al), "spawners and worms, rockets", s.rockets(), "health", int(sp.hp())); sp.crew_in(); t0 = r.tick; stand = None; n0 = len(al)
        def near():
            p = sp.at(); c = min(al, key=lambda q: (q[0] - p["x"]) ** 2 + (q[1] - p["y"]) ** 2); D = max(1, ((c[0] - p["x"]) ** 2 + (c[1] - p["y"]) ** 2) ** .5); return p, c, D
        to = lambda p, c, D, k: r.lua(f"local v=game.surfaces.nauvis.find_entities_filtered{{type='spider-vehicle',force='player'}}[1] v.autopilot_destination=nil v.add_autopilot_destination{{{c[0] + (p['x'] - c[0]) / D * k},{c[1] + (p['y'] - c[1]) / D * k}}} rcon.print(1)")
        while r.tick - t0 < 15 * MIN:
            al = s.around(*nest); hp = sp.hp()
            if not al or hp < 1700 or s.rockets() < 20: break
            p, c, D = near(); s.tubes()
            if big and not stand and D <= 48:
                x, y = round(p["x"]), round(p["y"]); r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] v.autopilot_destination=nil rcon.print(1)")
                stand = (x, y); r.lay(turrets(cluster(x, y - 3, 16, 4)), f"a stand at {x},{y}", check=False); r.wait(lambda: orders(r, x, y, 12) == 0, "", every=2 * SEC, limit=30 * SEC); continue
            if D > (46 if big and not stand else 34.5): to(p, c, D, 45 if big and not stand else 32.5)
            r.go(2 * SEC)
        n1 = len(s.around(*nest)); ok = n1 == 0; r.say("struck" if ok else f"the nest stands, {n0} -> {n1}", nest, "rockets", s.rockets(), "health", int(sp.hp()), "in", (r.tick - t0) // SEC, "s"); s.pause[nest] = r.tick + (0 if ok else 20 * MIN)
        if stand:
            x, y = stand; r.lua(f"for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type={{'entity-ghost','item-request-proxy'}},position={{{x},{y}}},radius=12}}) do e.destroy() end rcon.print(1)")
            if sp.hp() >= 1500: r.decon(x - 6, y - 6, x + 6, y + 8, ["gun-turret"]); sp.walk((x, y)); r.go(20 * SEC); sp.crew_in()
        if sp.hp() < 1200: sp.flee(); sp.fled = False
        return ok
    def heal(s, full=2800, limit=8 * MIN):
        """At home the house's robots mend the spider with repair packs."""
        if s.sp.hp() >= full: return True
        if s.r.stock("repair-pack") < 5: s.w.want["repair-pack"] = 60
        s.sp.crew_in(); s.sp.walk((14, 4)); s.r.wait(lambda: s.sp.hp() >= full, "", every=5 * SEC, limit=limit if s.r.stock("repair-pack") else SEC); return s.sp.hp() >= 2000
    def hunt(s, minutes=60):
        """Sortie after sortie, the nest nearest to our things first, home between them to heal and to load, until none is left in reach."""
        t0 = s.r.tick; s.busy = True; n = 0
        while s.r.tick - t0 < minutes * MIN and s.shots() > 120:
            s.small(); f = [q for q in s.foes() if s.pause.get(q, 0) < s.r.tick]
            if not f or not s.heal(): break
            q = min(f, key=lambda q: min((q[0] - x) ** 2 + (q[1] - y) ** 2 for x, y in s.sites)); n += s.strike(q)
            if s.pause.get(q, 0) > s.r.tick: s.pause.update({b: s.r.tick + 3 * MIN for b in f if abs(b[0] - q[0]) < 40 and abs(b[1] - q[1]) < 40})
        s.sp.crew_in(); s.sp.walk((14, 4)); s.busy = False; s.r.say("hunt over:", n, "nests struck,", len(s.foes()), "spawners left in reach, rockets", s.shots()); return n
    posts = None
    def home(s):
        """The posts round home: what fell is laid again, and the robots build it."""
        if s.posts is None: s.posts = Sheet2(); s.posts.merge(turrets([tuple(p) for p in s.r.js("local o={} for _,t in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{-80,-120},{185,125}}}) do if t.name=='gun-turret' or t.name=='entity-ghost' and t.ghost_name=='gun-turret' then o[#o+1]={t.position.x,t.position.y} end end return {o=o}")["o"] or []])); return
        k = lost(s.r, s.posts)
        if k: s.r.say("home posts lost", len(k), k[:3]); s.r.lay(patch(s.posts, k), "home posts")
    def small(s):
        """The household round, without the spider: rounds for home posts, coal for the pits, steel and explosives for the arms block, the research."""
        if s.r.tick - s.last < 3 * MIN: return
        s.last = s.r.tick; p = power.state(s.r); defence.fill(s.r); s.home(); pits(s.r); arms(s.r); armsblock.feed(s.r); drivers(s.r)
        if p["low"]: s.r.say("LIGHTS LOW", p)
    def look(s, force=False):
        if s.busy or not force and s.r.tick - s.last < s.every: return
        s.busy = True; s.last = s.r.tick; p = power.state(s.r); defence.fill(s.r); s.home(); pits(s.r); arms(s.r); armsblock.feed(s.r); drivers(s.r)
        if p["low"] or p["heat"] < 510 and not s.coal: s.r.say("LIGHTS LOW", p)
        try:
            if s.foes() and s.shots() > 450: s.hunt(40); s.busy = True
            n = sum(len(lost(s.r, S)) for S in s.drawn()) + len(asked(s.r)[1]) // 4; low = rounds(s.r)
            if (n > 3 or low >= 6) and s.heal(2000): mend(s.r, s.w, s.sp, s.sheets, s.road, limit=30 * MIN)
        finally: s.busy = False; s.last = s.r.tick
    def drawn(s):
        if not hasattr(s, "_d") or len(s._d) != len(s.sheets): s._d = [f() for f in s.sheets.values()]
        return s._d
