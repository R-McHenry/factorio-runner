"""guard: every few minutes a look over the line, as a player would at the map. A nest that has settled near it is struck with
turret stands the spider sets up; then what was lost is laid again."""
from mend import *
import power, defence
SITES = [(x, 23) for x in range(100, 310, 30)] + [(231, -10), (237, -40), (290, -48), (180, 50), (275, 50), (335, 40), (380, 47), (420, 47), (470, 40), (475, 0), (482, -45), (475, -90), (495, -130), (540, -143), (312, -57), (252, -66)]
HOMES = [(-30, 60), (12, 60), (50, 60), (95, 45), (-60, 10), (40, -50), (120, -100), (180, -60)]
HOME_ROAD = [(-30, 56), (14, 60), (45, 70), (80, 60), (110, 50), (20, -52), (62, -74), (110, -100), (170, -62), (-54, 10)]
KIT = {"gun-turret": 48, "piercing-rounds-magazine": 700}
ARMS = ["physical-projectile-damage-3", "weapon-shooting-speed-3", "physical-projectile-damage-4", "weapon-shooting-speed-4"]
def arms(r):
    """Once the store holds enough grey packs, the next stronger round goes to the head of the queue."""
    left = [t for t in ARMS if not r.known(t)]
    if left and r.agenda and r.agenda[0] not in ARMS and r.stock("military-science-pack") >= 120:
        r.agenda.insert(0, left[0]); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); r.say("learning", left[0])
def pits(r):
    """The two brick furnaces of the stone pit have no belt of coal: robots bring them fifty now and then."""
    for x, y in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='stone-furnace',force='player',status=defines.entity_status.no_fuel,area={{55,-15},{70,0}}}) do if game.surfaces.nauvis.count_entities_filtered{type='item-request-proxy',position=e.position,radius=0.8}==0 then o[#o+1]={math.floor(e.position.x),math.floor(e.position.y)} end end return {o=o}")["o"] or []: r.carry(x, y, "coal", 50, name="stone-furnace")
def mine_posts():
    """Guns on the northern side of the iron mine: raids from the coal country took its eastern half three times."""
    S = Sheet2(); [S.merge(turrets(cluster(x, y, 6, 3))) for x, y in ((272, -72), (292, -72), (304, -44))]; return S
class Guard:
    def __init__(s, r, w, sp, sites=SITES + HOMES, reach=62, every=6 * MIN): s.r, s.w, s.sp, s.sites, s.reach, s.every = r, w, sp, sites, reach, every; s.last = 0; s.busy = False; s.sheets = dict(SHEETS); s.road = ROAD + HOME_ROAD; s.pause = {}
    coal = False
    def foes(s):
        at = ",".join(f"{{{x},{y}}}" for x, y in s.sites)
        return [tuple(p) for p in s.r.js(f"""local seen,o={{}},{{}} for _,p in pairs{{{at}}} do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type='unit-spawner',force='enemy',position=p,radius={s.reach}}}) do if not seen[e.unit_number] then seen[e.unit_number]=true o[#o+1]={{math.floor(e.position.x),math.floor(e.position.y)}} end end end return {{o=o}}""")["o"] or []]
    def around(s, x, y, rad=40): return [tuple(p) for p in s.r.js(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type={{'unit-spawner','turret'}},force='enemy',position={{{x},{y}}},radius={rad}}}) do o[#o+1]={{math.floor(e.position.x),math.floor(e.position.y)}} end return {{o=o}}")["o"] or []]
    def kit(s, nest):
        """What it takes: a dozen guns a stand for a small nest, two dozen for a big one."""
        big = len(s.around(*nest)) > 7; return {"gun-turret": 72 if big else 36, "piercing-rounds-magazine": 900 if big else 450}
    def strike(s, nest):
        KIT = s.kit(nest); guns = 24 if KIT["gun-turret"] > 40 else 12
        r, sp = s.r, s.sp; d2 = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
        px, py = min(s.road, key=lambda p: d2(p, nest)); al = s.around(*nest); r.say("strike at", nest, len(al), "foes from", (px, py))
        t = sp.trunk()
        if any(t.get(k, 0) < n * .7 for k, n in KIT.items()): crew(r, sp); sp.load({k: min(n, r.stock(k) + t.get(k, 0)) for k, n in KIT.items()}, limit=10 * MIN)
        t = sp.trunk()
        if any(t.get(k, 0) < n * .7 for k, n in KIT.items()): r.say("not armed for", nest, {k: t.get(k, 0) for k in KIT}); s.pause[nest] = r.tick + 10 * MIN; return False
        i = min(range(len(s.road)), key=lambda i: d2(s.road[i], nest)); used = []; at = (px, py); sp.walk(*([(120, 24)] if at[0] > 190 else []), at); gap = 27; calm = 0
        for step in range(9):
            al = s.around(*nest)
            if not al: break
            c = min(al, key=lambda q: d2(q, at)); D = d2(c, at) ** .5; ux, uy = (at[0] - c[0]) / max(D, 1), (at[1] - c[1]) / max(D, 1)
            tx, ty = round(c[0] + ux * gap), round(c[1] + uy * gap); hx, hy = c[0] + ux * (gap + 9), c[1] + uy * (gap + 9)
            sp.crew_in(); sp.walk((round(hx), round(hy)))
            if sp.fled: sp.fled = False; break
            r.lay(turrets(cluster(tx, ty, guns, 8 if guns > 12 else 6)), f"stand {step} at {tx},{ty}", check=False); used.append((tx, ty))
            r.wait(lambda: orders(r, tx, ty) == 0, "", every=2 * SEC, limit=50 * SEC); n = len(s.around(*nest)); t0 = r.tick
            while n and r.tick - t0 < 25 * SEC:
                r.go(5 * SEC); m = len(s.around(*nest))
                if m < n: n, t0 = m, r.tick
            gap = 15; at = (hx, hy); hp = float(r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(v and v.health or 0)"))
            if hp < 1000: r.say("  the spider is hurt and turns back", hp); break
            if n: r.say("  left", n, "health", r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(v and math.floor(v.health) or 'GONE')"))
        for x, y in used: r.lua(f"for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type={{'entity-ghost','item-request-proxy'}},position={{{x},{y}}},radius=12}}) do e.destroy() end rcon.print(1)")
        for x, y in used[1:]: r.decon(x - 8, y - 3, x + 8, y + 6, ["gun-turret"])
        for x, y in reversed(used[1:]): sp.walk((x, y + 6)); r.go(15 * SEC)
        sp.crew_in(); sp.walk((px, py)); ok = not s.around(*nest); r.say("struck" if ok else "the nest STANDS", nest); s.pause[nest] = r.tick + (0 if ok else 60 * MIN); return ok
    posts = None
    def home(s):
        """The posts round home: what fell is laid again, and the robots build it."""
        if s.posts is None: s.posts = Sheet2(); s.posts.merge(turrets([tuple(p) for p in s.r.js("local o={} for _,t in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{-80,-120},{185,125}}}) do if t.name=='gun-turret' or t.name=='entity-ghost' and t.ghost_name=='gun-turret' then o[#o+1]={t.position.x,t.position.y} end end return {o=o}")["o"] or []])); return
        k = lost(s.r, s.posts)
        if k: s.r.say("home posts lost", len(k), k[:3]); s.r.lay(patch(s.posts, k), "home posts")
    def look(s, force=False):
        if s.busy or not force and s.r.tick - s.last < s.every: return
        s.busy = True; s.last = s.r.tick; p = power.state(s.r); defence.fill(s.r); s.home(); pits(s.r); arms(s.r)
        if p["low"] or p["heat"] < 510 and not s.coal: s.r.say("LIGHTS LOW", p)
        try:
            for _ in range(4):
                f = [n for n in s.foes() if s.pause.get(n, 0) < s.r.tick]
                t = s.sp.trunk(); f = [n for n in f if all(s.r.stock(k) + t.get(k, 0) >= v for k, v in s.kit(n).items()) and s.sp.hp() > 1300]
                if not f: break
                s.strike(min(f, key=lambda n: len(s.around(*n))))
            n = sum(len(lost(s.r, S)) for S in s.drawn()) + len(asked(s.r)[1]) // 4; low = rounds(s.r)
            if n > 3 or low >= 6: mend(s.r, s.w, s.sp, s.sheets, s.road, limit=30 * MIN)
        finally: s.busy = False; s.last = s.r.tick
    def drawn(s):
        if not hasattr(s, "_d") or len(s._d) != len(s.sheets): s._d = [f() for f in s.sheets.values()]
        return s._d
