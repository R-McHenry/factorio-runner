"""Stage 21: fire. At 49:55 a wave of ninety from the northwest walked through guns and lasers, cut the water and put the lights out for good.
Fifty packs teach the flamethrower turret, and since stage 18 crude runs through the house: a pipe of its own goes round the west and the south,
and the turrets stand in it like beads, each passing the crude to the next. Runs from s19f (43:40), when the iron mine still stood: the platform came first once (46:51), and the house fell round it."""
from s19_power import *
from fk.game import write as W
LEARN21 = ["logistic-system", "laser-weapons-damage-1", "refined-flammables-3", "laser-shooting-speed-3", "laser-weapons-damage-2", "military-3", "stronger-explosives-3", "laser-weapons-damage-3", "braking-force-1"]
from parts import mine
def begin21(name):
    r, sp, w, g = begin17(name); COAL.append(over); g.sheets["town 1"] = town1_now; g.sheets["depots"] = depot_yard; fleet(r, g, 7); w.only = False; w.farx = 330                    # what lies in ghosts beyond the iron mine waits for a walk of its own
    if name != "s19f": quads(w)
    r.agenda = list(LEARN21); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); rest(r); g.look = post(r, sp, w, g); return r, sp, w, g
def tidy(r, n=8):
    """Storage beside the benches. What a bench no longer needs went to one chest ninety tiles off, and for hours the carriers did nothing else (48:40)."""
    r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='storage-chest',position={9.5,11.5},radius=.6}[1] if c then c.storage_filter='logistic-robot' end rcon.print(1)")
    no = power.taken(r, 60, -20, 110, 20); S = Sheet2()
    for x, y in [(86, y) for y in range(8, 15)] + [(76, y) for y in range(-6, 6)] + [(65, y) for y in range(-5, 5)]:
        if (x, y) not in no and len(S.e) < n: S.tile("storage-chest", x, y)
    r.lay(S, "storage by the benches")
def beads(S, no, start, run, groups, n=2, north=False, east=False):
    """A pipe under everything from start along run (corner points), and in it, at the given places, n flame turrets that face outwards.
    groups: {leg number: [coordinate along the leg]}; the turrets of a leg face away from the house: west for a leg going up or down, south for one going across."""
    pts = [start] + run
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        up = a[0] == b[0]; q = 1 if up else 0; s = 1 if b[q] > a[q] else -1; at = a
        for c in sorted(groups.get(i, []), key=lambda c: s * c):
            for off in range(0, 14):                                    # the nearest free ground
                lo = c + off * (1 if off % 2 else -1) // 1; line = a[1 - q]; cells = {((line + k if east else line - k, lo + j) if up else (lo + j, line - k if north else line + k)) for j in range(2 * n) for k in range(3)}; ends = [(line, lo - 1), (line, lo + 2 * n)] if up else [(lo - 1, line), (lo + 2 * n, line)]
                if not (cells | set(ends)) & no and not {(x + dx, y + dy) for x, y in ends for dx, dy in ((0, 0),)} & no: break
            else: print("no ground for fire at", i, c); continue
            for j in range(n):
                if up: S.put("flamethrower-turret", line + 1.5 if east else line - .5, lo + 2 * j + 1, 4 if east else 12)
                else: S.put("flamethrower-turret", lo + 2 * j + 1, line - .5 if north else line + 1.5, 0 if north else 8)
            near, far = (ends if s > 0 else ends[::-1]); power.deep(S, no | cells, at, near); at = far; S.tile("pipe", *far); no |= cells
        if i < len(pts) - 2 or not groups.get(i): power.deep(S, no, at, b)
    return S
def ring21(r):
    no = power.taken(r, -75, -60, 215, 100); S = Sheet2()
    beads(S, no, (62, 60), [(62, 75), (-46, 75), (-46, -34)], {1: [36, 4, -30], 2: [44, 18, -4, -30]}); beads(S, no, (63, 75), [(192, 75)], {0: [80, 108, 136, 164, 186]}); return S
def ring_n(r):
    """The north, over the landing pad and the labs: a pump on the line's eastern corner, for one pipeline may span 320 tiles and this one is long enough."""
    no = power.taken(r, 100, -110, 240, 90); S = Sheet2(); S.tile("pipe", 187, 59); S.put("pump", 189, 59.5, 4); f = S.put(MP, 190.5, 65.5); q = S.tile(MP, 189, 61); S.wire(f, q)
    beads(S, no | {c for k in S.e for c in tiles(*k)}, (190, 59), [(215, 59), (215, -72), (150, -72)], {2: [200, 180, 163]}, n=3, north=True); return S
def ring_m(r):
    """The iron mine: the northern line goes on over it and down its eastern side."""
    own = {(x, y) for x, y in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{216,-80},{326,-30}},force='player'}) do local n=e.type=='entity-ghost' and e.ghost_name or e.name if n=='pipe' or n=='pipe-to-ground' or n=='flamethrower-turret' then for x=math.floor(e.bounding_box.left_top.x+.2),math.floor(e.bounding_box.right_bottom.x-.2) do for y=math.floor(e.bounding_box.left_top.y+.2),math.floor(e.bounding_box.right_bottom.y-.2) do o[#o+1]={x,y} end end end end return o")}
    no = (power.taken(r, 205, -110, 345, -10) - own) | {(x, -77) for x in range(222, 227)}; S = Sheet2(); beads(S, no, (216, -72), [(216, -77), (322, -77), (322, -42)], {1: [246, 266, 300], 2: [-62, -46]}, n=3, north=True, east=True); return S
def fuel_fix(r):
    """The bay as it is drawn now: s19f still has the one whose hands empty the locomotives."""
    S = coal_drop(); r.decon(121, 34, 122, 36, ["fast-inserter", "inserter", "steel-chest"]); r.decon(120, 36, 120, 36, ["inserter"]); r.decon(123, 35, 123, 35, ["fast-inserter"])
    r.wait(lambda: r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{119,33},{127,38}},to_be_deconstructed=true}) do n=n+1 end rcon.print(n)") == "0", "cleared", every=2 * SEC, limit=5 * MIN)
    r.lay(S, "the fuel's own chest"); r.wait(lambda: not lost(r, S) and not bill_of_ghosts(r, 105, 33, 130, 42), "the chest stands", every=3 * SEC, limit=5 * MIN); r.carry(120, 35, "coal", 200, name="steel-chest")
def bay_fix(r):
    """What the coal bay in an older save lacks: the higher target, the gate on Fuel, coal for the locomotives' chest, the Depot after Fuel."""
    r.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='constant-combinator',position={127.5,36.5},radius=.6}[1] e.get_control_behavior().get_section(1).set_slot(1,{value={type='item',name='coal',quality='normal',comparator='='},min=-10400}) local s=game.surfaces.nauvis.find_entities_filtered{name='train-stop',position={127,35},radius=.6}[1] local c=s.get_or_create_control_behavior() c.set_trains_limit=true c.trains_limit_signal={type='virtual',name='signal-L'} rcon.print(1)")
    S = coal_drop(); r.lay(patch(S, lost(r, S)), "Fuel opens when there is coal"); r.carry(120, 35, "coal", 300, name="steel-chest"); rest(r)
MINE = [(290, -66), (308, -50), (270, -64)]
def hold(r, sp, w, g):
    """Fifty biters stand by the iron mine and six guns between them and it. Eighteen lasers and forty guns go there in one walk, and the spider stays."""
    if not r.stock("spidertron") and bill_of_ghosts(r, 240, -90, 330, -20).get("laser-turret", 0) < 6: [laser_post(r, *q) for q in MINE]
    S = Sheet2(); [S.merge(turrets(cluster(x, y, n, 6))) for x, y, n in ((284, -74, 18), (316, -60, 12), (262, -70, 10))]; r.lay(S, "guns at the iron mine")
    left = bill_of_ghosts(r, 240, -90, 330, -20); left.pop("_", None); left["gun-turret"] = min(60, left.get("gun-turret", 0)); left["firearm-magazine"] = 400; r.say("the mine wants", left); w.want = dict(left)
    w.until(lambda: all(r.stock(k) + sp.trunk().get(k, 0) >= v for k, v in left.items()), "lasers, guns and rounds for the mine", limit=60 * MIN, hook=HOOK(g))
    crew(r, sp); t = sp.trunk(); sp.load({**left, "rocket": min(700, r.stock("rocket") + t.get("rocket", 0))}, limit=8 * MIN); g.tubes(); sp.bold = 90; sp.back = [(237, -20), (224, 40), (120, 24)]; r.say("off to the mine, rockets", g.rockets(), "health", int(sp.hp()))
    sp.build([(208, 30), (224, 40), (237, -20), (237, -44), (252, -52), (268, -54), (284, -54), (300, -54), (306, -56), (284, -62), (268, -60)]); r.say("rounds", plain(r), rounds(r, low=7, n=10, area=(240, -90, 330, -20), kind="firearm-magazine")); sp.build([(284, -56), (304, -54), (268, -58), (284, -56)]); r.say("left", bill_of_ghosts(r, 240, -90, 330, -20), "health", int(sp.hp())); r.save("s21m")
def plain(r):
    """The new guns ask for piercing rounds and there are none: the plain ones will do."""
    return r.lua("local n=0 for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='item-request-proxy',area={{240,-90},{330,-20}}}) do p.destroy() n=n+1 end rcon.print(n)")
def post(r, sp, w, g, at=(284, -55)):
    """The guard's round without its hunts; the spider stands at the mine and goes home only to be mended."""
    def hook():
        g.small(); defence.staff(r); stoke(r)
        if r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{type='spider-vehicle',force='player'})") == "0": return                    # it fell at the mine at 55:20, while a rocket was being loaded and nobody looked after it
        g.tubes()
        if int(r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='steel-chest',position={120.5,35.5},radius=.4}[1] rcon.print(c and c.get_inventory(1).get_item_count('coal') or 999)")) < 400 and r.stock("coal") > 600: r.carry(120, 35, "coal", 300, name="steel-chest")
        if sp.hp() < 1500: sp.bold = 90; sp.crew_in(); sp.walk((237, -20), (224, 40), (120, 24)); g.heal(2800); sp.walk((120, 24), (224, 40), (237, -20), at)
    return hook
PORTS = [(190, 56), (238, 58), (286, 62), (236, 12), (228, -32), (268, -44)]
def ports(r, sp, w, g):
    """Roboports in steps of 48 tiles to the copper smelter and the iron mine. What stands under a port is mended by the house; everything beyond waited for the spider, and he waited for parts."""
    w.later = {"laser-turret", "gun-turret", "electric-mining-drill"}
    have = lambda x, y: r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='roboport',force='player',position={{{x},{y}}},radius=14}})") != "0"
    for i, (x, y) in enumerate(PORTS):
        if have(x, y): continue
        w.first = {"roboport": len(PORTS) - i, "medium-electric-pole": 12}; w.want = {"repair-pack": 40}
        w.until(lambda: r.stock("roboport") > 0 and r.stock("medium-electric-pole") >= 8, f"a roboport for {x},{y}", limit=60 * MIN, hook=post(r, sp, w, g)); laser_post(r, x, y, port=True)
        w.until(lambda: have(x, y), "it stands", limit=10 * MIN, hook=post(r, sp, w, g))
    w.first = {}; w.later = (); r.save("s21c")
def whole(r, sp, w, g, limit=90):
    """The town and the mine as drawn: every ghost west of x 330 but the turrets', the drills and belts before all else."""
    left = lambda: {k: v for k, v in bill_of_ghosts(r, -75, -125, 330, 125).items() if "turret" not in k and k != "_" and k != "pumpjack"}; w.want = {"repair-pack": 40}; w.later = {"laser-turret", "gun-turret", "flamethrower-turret"}
    [r.lay(patch(f(), lost(r, f())), n) for n, f in g.sheets.items() if n in ("town 1", "town 2")]
    def ok(): w.first = left(); return not w.first
    w.until(ok, "town and mine are whole", limit=limit * MIN, hook=post(r, sp, w, g)); w.first = {}; w.later = (); r.say("left", left()); r.save("s21d")
PORTS_N = [(300, -78), (330, -108), (352, -128), (384, -160)]
def mine21(r, sp, w, g):
    """Belts and poles before all else, then fire round the mine."""
    M = ring_m(r); r.lay(M, "fire at the iron mine"); w.later = {"laser-turret", "gun-turret", "stone-furnace"}; w.want = {"repair-pack": 40}
    left = lambda: {k: v for k, v in bill_of_ghosts(r, -75, -125, 330, 125).items() if k in ("transport-belt", "medium-electric-pole", "pipe", "pipe-to-ground", "flamethrower-turret", "electric-mining-drill", "inserter", "underground-belt", "splitter", "big-electric-pole")}
    def ok(): w.first = left(); return not w.first
    w.until(ok, "the mine is whole and burns", limit=90 * MIN, hook=post(r, sp, w, g)); w.first = {}; w.later = (); r.say("left", left()); r.save("s21e")
def crew21(r, sp, w, g, n=40):
    """Forty-six builders fell between the mine's drills and the biters. New ones first, and nothing drawn east of x 312 until the northern flames have oil."""
    from fk.game import write as W
    gone = r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',area={{225,-130},{420,-10}}}) do if e.position.x>312 or e.ghost_name=='electric-mining-drill' or e.ghost_name=='gun-turret' or e.ghost_name=='laser-turret' then e.destroy() n=n+1 end end rcon.print(n)"); r.say("drawings taken back", gone)
    S = Sheet2(); S.tile("pipe-to-ground", 223, -77, 12); r.lay(S, "the pipe that was missing")
    crew = lambda: int(r.lua("rcon.print(game.surfaces.nauvis.find_entities_filtered{name='roboport',position={8,8},radius=3}[1].logistic_network.all_construction_robots)"))
    w.want = {"construction-robot": n, "repair-pack": 60}; w.later = {"laser-turret", "gun-turret"}; w.first = {"construction-robot": n}
    w.until(lambda: crew() >= n, "builders again", limit=80 * MIN, hook=post(r, sp, w, g)); r.say("crew", crew()); w.first = {}
    r.lay(patch(ring_m(r), lost(r, ring_m(r))), "the eastern flames") if False else None
    r.save("s21f")
def mine22(r, sp, w, g):
    """Flames first; the mine's own drills, belts and hands only once the northern line is full. The guns stay away: there was never enough for them to shoot."""
    full = lambda x0, y0, x1, y1: int(r.lua(f"local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{name='flamethrower-turret',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do if e.get_fluid_count()>30 then n=n+1 end end rcon.print(n)"))
    w.want = {"repair-pack": 60, "construction-robot": 20}; w.later = {"laser-turret", "gun-turret"}; look = post(r, sp, w, g)
    def pipes(): w.first = {k: v for k, v in bill_of_ghosts(r, 195, -125, 345, 95).items() if k in ("pipe", "pipe-to-ground", "flamethrower-turret", "medium-electric-pole", "big-electric-pole", "roboport")}
    def hook(): pipes(); look()
    w.until(lambda: full(240, -90, 312, -70) >= 6, "the northern flames have oil", limit=30 * MIN, hook=hook); r.save("s21g")
    M = ring_m(r); L = [k for k in lost(r, M) if k[1] > 240]; r.lay(patch(M, L), "the eastern flames"); w.until(lambda: full(315, -70, 335, -30) >= 5, "the eastern flames have oil", limit=40 * MIN, hook=hook); r.save("s21h")
    for n, f in g.sheets.items():
        if n in ("town 1", "town 2"): S = f(); L = [k for k in lost(r, S) if k[0] not in ("gun-turret", "laser-turret")]; r.lay(patch(S, L), n)
    def ok(): w.first = {k: v for k, v in bill_of_ghosts(r, 195, -125, 345, 95).items() if "turret" not in k}; return not w.first
    w.until(ok, "the iron mine is whole", limit=60 * MIN, hook=look); w.first = {}; w.later = (); r.save("s21i")
def mine_h(r):
    """The rest of the home patch: a second row of drills on the old mine's own belt, behind the ring of fire. 149,000 ore at 58:15."""
    no = power.taken(r, -45, 60, 5, 92); S = Sheet2(); ps = mine(S, -34, 71, 4); S.belt((-34, 71), (-2, 71))
    for k in [k for k in S.e if k[0] == "electric-mining-drill" and set(tiles(*k)) & no]: del S.e[k]
    S.wire(ps[-1], S.put(MP, -5.5, 73.5)); return S, ps, [k for k in S.e if set(tiles(*k)) & no]
def side_door(r):
    """The Drop's coal also for the robots: a long hand over the pole into a provider chest. Until 59:37 a coal train at home meant no coal in any furnace that is not on the main."""
    S = Sheet2(); S.tile("long-handed-inserter", 108, 35, 4); S.tile("passive-provider-chest", 106, 35, bar=16); return S
STEEL = [x for x in range(100, 119, 2)] + [x for x in range(127, 154, 2)]
def stoke(r, n=10, low=3):
    """The steel furnaces of the opening lost their coal with the home field: robots bring it."""
    fuel = max(("solid-fuel", "coal"), key=r.stock)
    if r.stock(fuel) < 60: return
    dry = r.js(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type='furnace',force='player',area={{{{98,-1}},{{156,3}}}}}}) do if e.get_item_count('coal')+e.get_item_count('solid-fuel')<{low} and game.surfaces.nauvis.count_entities_filtered{{type='item-request-proxy',position=e.position,radius=1}}==0 then o[#o+1]={{e.position.x,e.position.y}} end end return o")
    for x, y in (dry or [])[:max(0, r.stock(fuel) // n)]: r.carry(int(x), int(y), fuel, n)
def reach(r, sp, w, g, x=330, y=52, hook=None):
    """One pole fell at (357,36), outside every roboport, and the copper mine, the steel station and the depots' east were dark for hours, with 7437 steel behind it.
    A port for that stretch: whatever carries the railway's current has to stand within reach of robots."""
    w.want = {}; w.only = True; look = hook or post(r, sp, w, g)
    have = lambda: r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='roboport',force='player',position={{{x},{y}}},radius=16}})") != "0"
    w.first = {"roboport": 1, "big-electric-pole": 3, "medium-electric-pole": 14}
    if not have():
        w.until(lambda: r.stock("roboport") > 0 and r.stock("medium-electric-pole") >= 6, "a roboport for the railway's pole", limit=90 * MIN, hook=look); laser_post(r, x, y, port=True)
        w.until(have, "it stands", limit=20 * MIN, hook=look)
    w.first = {"big-electric-pole": 3, "medium-electric-pole": 20}
    lit = lambda: r.lua("local s=game.surfaces.nauvis local a=s.find_entities_filtered{type='electric-pole',position={424,47},radius=4}[1] local b=s.find_entities_filtered{type='electric-pole',position={109.5,35.5},radius=1}[1] rcon.print(tostring(a and b and a.electric_network_id==b.electric_network_id))") == "true"
    w.until(lit, "the east has current", limit=60 * MIN, hook=look); w.first = {}; w.only = False; r.save("s21k")
def steel_out(r, on):
    """The engines' chest hoards two hundred steel. While poles are missing it keeps ten."""
    return r.lua(f"local e=game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position={{78.5,-8.5}},radius=.4}}[1] local p=e.get_requester_point() p.trash_not_requested=true for i,S in pairs(p.sections) do for k,f in pairs(S.filters) do if f.value and f.value.name=='steel-plate' then S.set_slot(k,{{value=f.value,min={10 if on else 200}}}) end end end rcon.print(1)")
def iron_in(r, n=40):
    """Plates from the stores by air into the same furnaces: 24 of them make eight steel each of one load."""
    if r.stock("steel-plate") > 300 or r.stock("iron-plate") < 4000: return
    for x, y in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='furnace',force='player',area={{98,-1},{156,3}}}) do if e.get_item_count('iron-plate')<5 and game.surfaces.nauvis.count_entities_filtered{type='item-request-proxy',position=e.position,radius=1}==0 then o[#o+1]={e.position.x,e.position.y} end end return o") or []: r.carry(int(x), int(y), "iron-plate", n)
def south_pipe(r):
    """The southern line broke at (85,75): one roboport's reach ends at x 85, the next begins at 87. Two pieces on the near sides of the strip instead of one in it."""
    r.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',position={85.5,75.5},radius=.4}) do e.destroy() end rcon.print(1)")
    r.decon(84, 75, 84, 75, ["pipe"]); r.decon(95, 75, 95, 75, ["pipe-to-ground"]); r.go(40 * SEC)
    S = Sheet2(); S.tile("pipe-to-ground", 84, 75, 12); S.tile("pipe-to-ground", 94, 75, 4); S.tile("pipe", 95, 75); r.lay(S, "the southern line over the strip nobody reaches")
def again(r, sp, w, g):
    """From s21j (59:44) a second time: the first run of these hours ended at 61:30, when a hundred and twenty came through the south, where eight flame turrets were missing and eight had no crude."""
    r.lay(side_door(r), "side door"); steel_out(r, True); south_pipe(r); g.small(); look = post(r, sp, w, g); w.want = {}; w.only = True
    def hook(): look(); iron_in(r)
    area = (-75, -90, 215, 95)
    def ok():
        b = {k: v for k, v in bill_of_ghosts(r, *area).items() if k in ("flamethrower-turret", "pipe", "pipe-to-ground")}; w.first = {**b, "medium-electric-pole": 6}; return not b
    w.until(ok, "the ring of fire is whole", limit=90 * MIN, hook=hook); r.save("s21k0"); reach(r, sp, w, g, hook=hook); steel_out(r, False)
def ring_se(r):
    """Fire as a means of attack: the southern line goes on east until the nest at (290,100) lies inside thirty tiles of six turrets. Turrets burn spawners as well as biters."""
    no = power.taken(r, 185, 40, 320, 90); own = {(x, 75) for x in range(186, 194)}; S = Sheet2()
    beads(S, no - own, (191, 75), [(306, 75)], {0: [279, 291]}, n=3); return S
def southeast(r, sp, w, g):
    look = post(r, sp, w, g); w.want = {}; w.only = True; w.later = ()
    def hook(): look(); iron_in(r)
    have = lambda x, y: r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='roboport',force='player',position={{{x},{y}}},radius=14}})") != "0"
    for i in range(3):
        if have(238, 58): break
        w.first = {"roboport": 1, "medium-electric-pole": 12}; w.until(lambda: r.stock("roboport") > 0 and r.stock("medium-electric-pole") >= 4, "a roboport for 240,56", limit=60 * MIN, hook=hook)
        laser_post(r, 238, 58, port=True); w.until(lambda: have(238, 58), "it stands", limit=10 * MIN, hook=hook)
    S = Sheet2(); a = S.put(MP, 333.5, 27.5); b = S.tile(MP, 332, 35); c = S.put(MP, 331.5, 43.5); S.wire(a, b); S.wire(b, c); r.lay(S, "the pole between")
    F = ring_se(r); r.say("fire southeast", F.bill()); r.lay(F, "fire southeast")
    left = lambda: {k: v for k, v in bill_of_ghosts(r, 185, 20, 375, 90).items() if k in ("flamethrower-turret", "pipe", "pipe-to-ground", "big-electric-pole", "medium-electric-pole")}
    def ok(): w.first = left(); return not w.first
    w.until(ok, "fire southeast stands", limit=60 * MIN, hook=hook); w.first = {}; w.only = False; r.save("s21l")
def keep21(r, sp, w, g, hours=1, name="s21j"):
    """Hours of plain running: what is broken is laid again, robots and poles are kept on the shelf."""
    w.want = {"repair-pack": 80, "construction-robot": 12, "medium-electric-pole": 30, "transport-belt": 150, "pipe": 60, "electric-mining-drill": 12}; w.first = {"construction-robot": 4}; w.later = ("gun-turret", "flamethrower-turret"); look = post(r, sp, w, g); t0 = r.tick
    w.until(lambda: r.tick - t0 > hours * 60 * MIN, "an hour" if hours == 1 else f"{hours} h", limit=hours * 60 * MIN + MIN, hook=look); r.save(name)
def tower(r):
    """Green circuits off the two plate belts beside the benches: a cable machine over a circuit machine, sixty a minute and not one plate carried by air."""
    S = Sheet2(); A = "assembling-machine-2"; S.tile(A, 104, 6, 0, recipe="copper-cable"); S.tile(A, 104, 10, 0, recipe="electronic-circuit")
    S.tile("fast-inserter", 104, 5, 0); S.tile("fast-inserter", 106, 5, 0)
    for x in (104, 105, 106): S.tile("fast-inserter", x, 9, 0)
    S.tile("long-handed-inserter", 108, 5, 0); S.belt((108, 7), (108, 11)); S.tile("fast-inserter", 107, 11, 4); S.tile("fast-inserter", 103, 11, 4); S.tile("passive-provider-chest", 102, 11, bar=10)
    f = S.put(MP, 113.5, 9.5); a = S.tile(MP, 107, 9); b = S.tile(MP, 105, 5); c = S.tile(MP, 103, 9); S.wire(f, a); S.wire(a, b); S.wire(a, c); return S
def east21(r, sp, w, g):
    """The south-east lay outside every roboport: a port for it, then the last pipes; and the branch over the north."""
    S = tower(r); r.lay(S, "a tower of circuits"); w.later = {"laser-turret", "gun-turret"}; w.first = dict(bill_of_ghosts(r, 101, 4, 110, 13)); w.until(lambda: not bill_of_ghosts(r, 101, 4, 110, 13), "the tower stands", limit=30 * MIN, hook=post(r, sp, w, g))
    if not r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='flamethrower-turret'})") >= "24": laser_post(r, 140, 58, port=True); r.lay(ring_n(r), "fire over the north")
    left = lambda: {k: v for k, v in bill_of_ghosts(r, -75, -110, 240, 100).items() if k in ("pipe", "pipe-to-ground", "flamethrower-turret", "pump", "roboport")}
    w.first = {"roboport": 1, **{k: v for k, v in left().items()}}; w.want = {"military-science-pack": 100, "laser-turret": 6}
    def ok(): w.first = {k: v + (2 if "pipe" in k else 0) for k, v in left().items()}; return not left()
    w.until(ok, "north and east burn", limit=120 * MIN, hook=post(r, sp, w, g)); w.first = {}; w.later = (); r.save("s21b")
def fire(r, sp, w, g):
    """Fifty packs and nothing else. Four hundred guns took every piercing round the moment it was made (45:48), so for these minutes they do not ask."""
    r.say("requests of guns put off", r.lua("local n=0 for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='item-request-proxy'}) do if p.proxy_target and p.proxy_target.name=='gun-turret' then p.destroy() n=n+1 end end for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',ghost_name='gun-turret'}) do e.destroy() end rcon.print(n)"))
    w.first = {"military-science-pack": 60}; w.want = {}; w.farx = -999; w.B.job = {}
    w.until(lambda: r.known("flamethrower"), "flamethrower turrets known", limit=60 * MIN, hook=lambda: (g.tubes(), r.say({k: r.stock(k) for k in ("piercing-rounds-magazine", "grenade", "stone-wall", "military-science-pack")})), every=60 * SEC); w.farx = 330; w.first = {}; r.save("s21a")
def lay21(r, sp, w, g):
    """The pipe first, whole: a turret that has no crude is a wall that bites nobody."""
    S = ring21(r) if r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name=\"flamethrower-turret\"})") == "0" else None
    if S: r.say("the ring of fire wants", dict(bill(S))); r.lay(S, "the ring of fire")
    left = lambda: {k: v for k, v in bill_of_ghosts(r, -75, -60, 215, 100).items() if k in ("pipe", "pipe-to-ground", "flamethrower-turret")}
    w.want = {}; w.first = {k: v for k, v in left().items() if k != "flamethrower-turret"}; w.until(lambda: not any(k[:4] == "pipe" for k in left()), "the pipe is whole", limit=60 * MIN, hook=post(r, sp, w, g))
    w.first = {"flamethrower-turret": left().get("flamethrower-turret", 0)}; w.want = {"military-science-pack": 60, "laser-turret": 6}; w.until(lambda: not left(), "the ring burns", limit=100 * MIN, hook=post(r, sp, w, g)); w.first = {}; r.save("s21b")
if __name__ == "__main__":
    r, sp, w, g = begin21(sys.argv[1]); a = sys.argv[2]
    if a == "east": east21(r, sp, w, g); a = "ship"
    if a == "ports": ports(r, sp, w, g); a = "whole"
    if a == "mine": mine21(r, sp, w, g); a = "space"
    if a == "crew": crew21(r, sp, w, g); a = "space"
    if a == "mine2": mine22(r, sp, w, g); a = "space"
    if a == "se": southeast(r, sp, w, g); steel_out(r, False); a = "whole"
    if a == "again": again(r, sp, w, g); a = "whole"
    if a == "reach": reach(r, sp, w, g); a = "whole"
    if a[:4] == "keep": keep21(r, sp, w, g, float(a[4:] or 1)); a = "done"
    if a == "whole": whole(r, sp, w, g); a = "done"
    if a == "all": fuel_fix(r); tidy(r); shop(r, w); hold(r, sp, w, g); a = "fire"
    if a == "s21a": bay_fix(r); a = "ring"
    if a == "hold": hold(r, sp, w, g); a = "fire"
    if a == "fire": fire(r, sp, w, g); a = "ring"
    if a == "ring": lay21(r, sp, w, g); a = "ship"
    if a == "ship":
        w.first = {"cargo-landing-pad": 1, "space-platform-starter-pack": 1}; starter(r, sp, w, g); w.first = {}; a = "ship0"
    if a[:4] == "ship": ship(r, sp, w, g, int(a[4:]))
