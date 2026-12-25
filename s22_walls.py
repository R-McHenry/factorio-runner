"""Stage 22: the hours from 55:43 a second time. The first time ended at 61:30-62:20: steel, plates and forty-six builders had gone into an iron mine under attack, while
the southern fire had a hole at (85,75) and sixty biters came through the southwest. The order now: the timetable, the ring closed, walls before it, light in the east, and only then the rest.
Runs from s17h2: python s22_walls.py s17h2 all"""
from s21_fire import *
import s16_space
from run import Workshop
def ghosts_at(r, box, *k): return {i: n for i, n in bill_of_ghosts(r, *box).items() if any(q in i for q in k)}
HOUSE = (-75, -90, 345, 95)
def anew(r, sp, w, g):
    """What went best of four tries from 55:43: timetable, orbit, pipe, second ore row, walls and poles at once, and a port for the railway's pole at (357,36), behind which 7437 steel waited."""
    r.say(lab_lua(r, "_x")); r.say(lab_lua(r, "_n")); south_pipe(r); r.lay(side_door(r), "side door"); S, _, _ = mine_h(r); r.lay(S, "the second home row"); r.lay(walls(r), "walls"); let_go(r)
    look = post(r, sp, w, g); w.only = True; w.later = (); w.want = {"repair-pack": 100}; w.farx = 345; laser_post(r, 332, 52, port=True)
    def ok():
        w.first = {**ghosts_at(r, HOUSE, "pipe", "flame", "pole", "wall"), "electric-mining-drill": 14, "transport-belt": 40, "medium-electric-pole": 30}
        return not ghosts_at(r, HOUSE, "pipe", "flame", "pole")
    w.until(ok, "the ring closed and the poles up", limit=60 * MIN, hook=lambda: (look(), let_go(r))); r.save("s22a")
BORDER = 255
def cut(r):
    """The border: beyond x 255 nothing is mended. Fifty to seventy builders died each time over the copper smelter, one flight after another, and with them the house. The outer ports are lifted, what falls there is not drawn again;
    trains and mines there work on as long as they stand."""
    r.lua(f"local s=game.surfaces.nauvis for _,p in pairs(s.find_entities_filtered{{name='roboport',force='player'}}) do if p.position.x>{BORDER - 35} then p.order_deconstruction('player') end end rcon.print(1)")
def crew22(r): return int(r.lua("rcon.print(game.surfaces.nauvis.find_entities_filtered{name='roboport',position={8,8},radius=3}[1].logistic_network.all_construction_robots)"))
def wake(r, n=60):
    """No builder in the air and hundreds in store: an order to a port needs a builder to carry it. A requester asks for robots and is told to forget it: what it holds then goes to the store that takes only them, and the hangar's hand puts them into the port."""
    chest = "game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={78.5,-8.5},radius=.4}[1]"
    r.lua(f"local e={chest} local p=e.get_requester_point() p.trash_not_requested=true p.sections[1].set_slot(9,{{value={{type='item',name='construction-robot',quality='normal',comparator='='}},min={n}}}) rcon.print(1)")
    r.wait(lambda: int(r.lua(f"rcon.print({chest}.get_item_count('construction-robot'))")) >= n * .8, "robots at the requester", every=10 * SEC, limit=5 * MIN)
    r.lua(f"local e={chest} e.get_requester_point().sections[1].clear_slot(9) rcon.print(1)"); r.wait(lambda: crew22(r) >= n * .7, "builders in the air again", every=10 * SEC, limit=6 * MIN); r.say("crew", crew22(r))
def let_go2(r):
    if crew22(r) < 5 and r.stock("construction-robot") > 20: wake(r)
    return r.lua(f"local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{type='entity-ghost'}}) do if e.ghost_name=='stone-wall' or e.position.x>{BORDER} or (e.position.y>120 and (e.position.x<150 or e.position.x>215)) then e.destroy() n=n+1 end end rcon.print(n)")
EASTWALL = [(214, 30), (214, 52), (216, 8), (218, -14), (214, 70)]
def border(r, sp, w, g):
    """Iron, copper and steel come in for half an hour more by train; then the border is drawn and the benches grow behind it."""
    look = post(r, sp, w, g); w.only = True; w.want = {"repair-pack": 60}; w.farx = BORDER; w.first = {"requester-chest": 4, "assembling-machine-2": 16}
    w.until(lambda: r.tick > (56 * 60 + 14) * MIN or r.stock("steel-plate") > 9000, "the steel is home", limit=30 * MIN, hook=lambda: (look(), let_go(r)))
    cut(r); let_go2(r); r.save("s22b")
def lab_lua(r, name): return r.lua(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lab", name + ".lua")).read())
def walls(r):
    """Two rows of stone from the northwest round the southwest corner and along the south, twelve tiles before the turrets: who chews stone stands in the fire."""
    no = power.taken(r, -70, -60, 130, 100); S = Sheet2()
    for k in (0, 1):
        for y in range(-45, 91 + k): S.tile("stone-wall", -62 - k, y) if (-62 - k, y) not in no else None
        for x in range(-61, 121): S.tile("stone-wall", x, 90 + k) if (x, 90 + k) not in no else None
    return S
def let_go(r):
    """The iron mine is not worth another builder: drills and guns that fall there are not drawn again. Belts and poles are."""
    return r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',area={{243,-130},{420,-10}}}) do local g=e.ghost_name if g=='electric-mining-drill' or g:find('turret') or e.position.x>312 then e.destroy() n=n+1 end end rcon.print(n)")
def tie_home(r, S, no, a):
    """Medium poles from pole a (its key) to the nearest pole of the house's network."""
    cx, cy = int(a[1] - .5), int(a[2] - .5); H = "game.surfaces.nauvis.find_entities_filtered{type='roboport',position={8,8},radius=2}[1].electric_network_id"
    P = r.js(f"local o={{}} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{{name='medium-electric-pole',force='player',position={{{cx},{cy}}},radius=60}}) do if p.electric_network_id=={H} then o[#o+1]={{p.position.x,p.position.y}} end end return o")
    px, py = min(P, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2); last, tx, ty = a, cx, cy
    while (tx + .5 - px) ** 2 + (ty + .5 - py) ** 2 > 81:
        c = [(u, v) for u in range(tx - 8, tx + 9) for v in range(ty - 8, ty + 9) if (u - tx) ** 2 + (v - ty) ** 2 <= 72 and (u, v) not in no]; q = min(c, key=lambda p: (p[0] + .5 - px) ** 2 + (p[1] + .5 - py) ** 2)
        if q == (tx, ty): return False
        k = S.tile(MP, *q); S.wire(last, k); last = k; tx, ty = q; no.add(q)
    S.wire(last, S.put(MP, px, py)); return True
YARD = [(80, 9), (91, 10), (70, 0)]
def yard22(r, w, n=4, at=(95, 12)):
    """Requester chests can be made since logistic-system (56:30): more quads on whatever ground is free near the works."""
    from parts import quad
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "yard22.json")
    no = power.taken(r, at[0] - 70, at[1] - 60, at[0] + 70, at[1] + 60); S = Sheet2(); got = []
    for d, x, y in sorted((abs(x - at[0]) + abs(y - at[1]), x, y) for x in range(at[0] - 55, at[0] + 56) for y in range(at[1] - 50, at[1] + 50)):
        if len(got) == n: break
        area = {(x + i, y + j) for i in range(-5, 6) for j in range(-5, 6)}
        if area & no: continue
        quad(S, x, y, machine="assembling-machine-2"); no |= area; got.append((x, y))
    for x, y in got: r.say("quad", x, y, tie_home(r, S, no, ("medium-electric-pole", x + 2.5, y - 1.5, 0)))
    r.lay(S, "four more quads"); return got
FORT = [(-54, 74), (-40, 84), (8, 84), (60, 82), (-56, 34), (-56, 10), (100, 82)]
def ring_e(r):
    """The southern line goes on round the copper smelter: under it (y 75) and up its east side (x 322)."""
    no = power.taken(r, 185, -20, 345, 95); own = {(x, 75) for x in range(186, 194)}; S = Sheet2()
    beads(S, no - own, (191, 75), [(322, 75), (322, 2)], {0: [276, 291, 308], 1: [60, 40, 12]}, n=3, east=True); return S
def east22(r, sp, w, g):
    """57:00 of the first try: the nest at (290,100) took the copper smelter and fifty builders while the west got its lasers."""
    S = ring_e(r); r.say("fire east", S.bill()); r.lay(S, "fire round the copper smelter"); look = post(r, sp, w, g); w.only = True; w.later = (); w.farx = 345; w.want = {"repair-pack": 60}
    a = S2 = Sheet2(); p = S2.put(MP, 333.5, 27.5); q = S2.tile(MP, 329, 35); t = S2.put(MP, 331.5, 43.5); S2.wire(p, q); S2.wire(q, t); r.lay(S2, "the pole between")
    def ok():
        b = {k: v for k, v in bill_of_ghosts(r, 185, -20, 345, 95).items() if k in ("pipe", "pipe-to-ground", "flamethrower-turret", "transport-belt", "medium-electric-pole", "big-electric-pole", "electric-mining-drill")}; w.first = {**b, "medium-electric-pole": 20}
        return not b.get("flamethrower-turret") and not b.get("pipe") and not b.get("pipe-to-ground")
    w.until(ok, "the copper smelter has its fire", limit=60 * MIN, hook=lambda: (look(), let_go(r))); w.first = {}; r.save("s22e")
def grow(r, sp, w, g):
    look = post(r, sp, w, g); q = yard22(r, w); x0, x1, y0, y1 = min(x for x, y in q) - 6, max(x for x, y in q) + 6, min(y for x, y in q) - 6, max(y for x, y in q) + 6
    w.only = True; w.want = {}; w.farx = 245
    def ok(): b = {k: v for k, v in bill_of_ghosts(r, x0, y0, x1, y1).items() if k != "_"}; w.first = {**b, "medium-electric-pole": 12}; return not b
    w.until(ok, "four more quads", limit=60 * MIN, hook=lambda: (look(), let_go2(r))); w.first = {}
    w.B.Q.plots = YARD + q; w.benches = [0] + [100 + i for i in range(len(w.B.Q.plots))]; json.dump(q, open(QF, "w")); r.save("s22b0")
QF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "yard22.json")
def more_benches(w):
    if os.path.exists(QF): w.B.Q.plots = YARD + [tuple(q) for q in json.load(open(QF))]; w.benches = [0] + [100 + i for i in range(len(w.B.Q.plots))]
LEARN22 = ["effect-transmission", "laser-weapons-damage-1", "worker-robots-speed-3", "refined-flammables-3", "laser-shooting-speed-3", "productivity-module-2", "laser-weapons-damage-2", "braking-force-2", "worker-robots-storage-2", "military-3", "laser-weapons-damage-3",
    "space-platform-thruster", "inserter-capacity-bonus-4", "physical-projectile-damage-4", "weapon-shooting-speed-4", "mining-productivity-3", "speed-module-2", "refined-flammables-4", "laser-weapons-damage-4", "worker-robots-speed-4", "automation-3", "research-speed-5", "logistics-3", "elevated-rail"]
def cells_by_stock(r):
    """The circuit cells rest while there are more than 6,000 circuits: they took the copper from everything else."""
    n = r.stock("electronic-circuit"); on = "false" if n > 6000 else "true" if n < 3000 else None; C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cells.json")))
    if on: r.lua("for _,q in pairs{" + ",".join(f"{{{x},{y}}}" for x, y in C) + f"}} do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',area={{{{q[1],q[2]}},{{q[1]+15,q[2]+5}}}}}}) do local c=e.get_logistic_sections().sections[1] if c then c.active={on} end end end rcon.print(1)")
def choose(r, low=50):
    """The first subject of the list whose packs are all there. A queue in fixed order left eighteen labs idle for hours before one that wanted a pack nobody had."""
    out = r.lua("""local f=game.forces.player local s=game.surfaces.nauvis local lab=s.find_entities_filtered{name='requester-chest',position={181.5,-49.5},radius=.6}[1] local n=s.find_logistic_network_by_position({97,12},'player')
local function have(i) return lab.get_item_count(i)+(n and n.get_item_count(i) or 0) end local c=f.current_research
local function can(t) if not t or t.researched or not t.enabled then return false end for _,p in pairs(t.prerequisites) do if not p.researched then return false end end if #t.research_unit_ingredients==0 then return false end for _,x in pairs(t.research_unit_ingredients) do if have(x.name)<LOW then return false end end return true end
local function dry(t) for _,x in pairs(t.research_unit_ingredients) do if lab.get_item_count(x.name)==0 then return true end end return false end
if c and not dry(c) then rcon.print('') return end
for _,k in ipairs{LIST} do local t=f.technologies[k] if can(t) then if c and c.name==k then rcon.print('') return end while #f.research_queue>0 do f.cancel_current_research() end f.add_research(k) rcon.print('learning '..k..' ('..t.research_unit_count..')') return end end rcon.print('')""".replace("LOW", str(low)).replace("LIST", ",".join(repr(x) for x in LEARN22)))
    if out.strip(): r.say(out)
def all_seven(r):
    """The labs' chest asks for every pack Nauvis and its orbit can give."""
    return r.lua("""local lab=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={181.5,-49.5},radius=.6}[1] local S=lab.get_logistic_sections().sections[1]
for i,n in pairs{'automation-science-pack','logistic-science-pack','chemical-science-pack','military-science-pack','space-science-pack','production-science-pack','utility-science-pack'} do S.set_slot(i,{value={type='item',name=n,quality='normal'},min=60}) end rcon.print(#S.filters)""")
SHELF22 = {"requester-chest": 5, "chemical-science-pack": 150, "utility-science-pack": 60, "production-science-pack": 45, "piercing-rounds-magazine": 100, "military-science-pack": 60}
def energy(r):
    """The blackout of 61:40 had no enemy in it: the wells ran down, solid fuel ended, thirteen boilers went cold with every wall standing. Coal from the last corner of the home field for the smelters,
    so that all solid fuel goes to the boilers; sixty panels; small trainloads, so that what waits in the far stations still comes home."""
    import sun, cu_home
    r.say("boilers first", r.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='splitter',position={35,39.5},radius=.6}[1] e.splitter_output_priority='right' rcon.print(e.splitter_output_priority)"))
    S = Sheet2(); ps = mine(S, 43, 46, 2, sides="a"); S.wire(ps[0], S.put(MP, 40.5, 47.5)); no = power.taken(r, 30, 35, 70, 60); r.say("in the way", [k for k in S.e if set(tiles(*k)) & no]); r.lay(S, "the last corner of the home coal")
    r.decon(35, 46, 56, 46, ["transport-belt"]); r.wait(lambda: r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='transport-belt',force='player',area={{35,46.1},{57,46.9}}})") == "0", "the belt lifted", every=2 * SEC, limit=5 * MIN)
    K = Sheet2(); K.tile("fast-inserter", 39, 45, 8); K.tile("passive-provider-chest", 39, 44, bar=20); r.lay(K, "coal for the robots too: plastic, grenades")
    T = Sheet2(); T.belt((56, 46), (34, 46)); T._one("transport-belt", 34, 46, 12); r.lay(T, "home coal and all solid fuel to the boilers")
    r.say("small loads", r.lua("local n=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name='arithmetic-combinator',force='player'}) do local b=c.get_control_behavior() local p=b.parameters if p.second_constant==4000 or p.second_constant==-4000 then p.second_constant=p.second_constant/2 b.parameters=p n=n+1 end end rcon.print(n)"))
    F, n = sun.field(r, [(96, 65, 212, 74), (20, 78, 130, 89)], 10); r.lay(F, f"{6 * n} panels"); C, _ = cu_home.draw(r); r.lay(C, "new drills on the home copper"); return S
def forts(r, sp, w, g):
    Workshop.RAW.add("electronic-circuit")                # the circuit cells make them; benches that carried cable by air ate a third of the power
    import guard; guard.drivers = lambda r: None          # it took the western shuttle apart while it was being built (every train of fewer than three cars) and gave its wagons to the dead east
    look = post(r, sp, w, g); cut(r); let_go2(r); r.say("labs ask for", all_seven(r)); w.want = SHELF22; w.later = ("laser-turret", "gun-turret", "solar-panel");        # no more lasers: 160 draw ten megawatts and the wells run down
    w.farx = BORDER
    r.agenda = []
    def hook():
        look(); iron_in(r); let_go2(r); choose(r); cells_by_stock(r); n = r.tick // (30 * MIN)
        if n != getattr(w, "saved", n): r.save(f"s22k{n % 6}")
        w.saved = n
        if r.tick % (4 * MIN) < 50 * SEC: rounds(r, low=6, n=10, area=(165, 220, 205, 262))              # the guns at the wells, since roboports reach them
   
    home = lambda *k: {i: n for i, n in bill_of_ghosts(r, -75, -90, BORDER, 262).items() if any(q in i for q in k)}
    if False and not r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name={'laser-turret'},area={{52,75},{66,90}}}+game.surfaces.nauvis.count_entities_filtered{ghost_name='laser-turret',area={{52,75},{66,90}}})") != '0': [laser_post(r, x, y) for x, y in EASTWALL + FORT]
    def ok():
        w.first = {**home("pipe", "flame", "pole", "wall", "belt", "splitter", "drill", "requester", "provider", "assembling", "inserter", "chemical", "engine"), "medium-electric-pole": 20, "big-electric-pole": 4, "pumpjack": 1, "advanced-circuit": 60}
        if crew22(r) + r.stock("construction-robot") < 45: w.first = {"construction-robot": 20}                # nothing is built without builders: while they are few they come before everything
        elif r.tick % (4 * MIN) < 160 * SEC and int(r.lua("rcon.print(game.surfaces.nauvis.find_entities_filtered{name='roboport',position={8,8},radius=3}[1].logistic_network.all_logistic_robots)")) < 130: w.first = {"logistic-robot": 24}      # 53 carriers for 32 machines: every bench waited for parts
        if r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{ghost_name='cargo-wagon',area={{-160,60},{-30,95}}})") != "0": w.first = {"cargo-wagon": 2}       # the western shuttle's
        elif home("requester", "assembling"): w.first = {**home("requester", "assembling", "inserter", "provider", "pole")}                # the circuit cells before all else
        W_ = {k: v for k, v in bill_of_ghosts(r, 150, 55, 215, 262).items() if k in ("roboport", "medium-electric-pole", "big-electric-pole", "pipe", "pipe-to-ground", "flamethrower-turret", "pumpjack")}
        if W_: w.first = {**W_, "big-electric-pole": 3, "medium-electric-pole": 12}                # the line to the wells before all else: without it the house is dark in an hour
        return False and not {k: v for k, v in home("laser", "wall", "flame").items() if v > 4}
    w.until(ok, "walls and lasers", limit=90 * MIN, hook=hook); w.first = {}; w.only = False; r.save("s22b")
def west_train(r, sp, w, g):
    """Two wagons before anything else is made of iron, then the western train, then no more ore by air: two hundred carriers in the night drew more than the lasers and the house went dark (71:50)."""
    import west, bay_air
    r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='radar',force='player'}) do if e.position.x<255 then e.order_deconstruction('player') n=n+1 end end rcon.print(n)")      # they carried the wires of the eastern railway
    r.decon(39, 45, 39, 45, ["fast-inserter"]); r.go(40 * SEC); S = Sheet2(); S.tile("inserter", 39, 45, 8); r.lay(S, "a slower hand at the coal tap: the boilers come first")
    for n, b in enumerate(w.benches[1:]): w.B.set(b, "cargo-wagon" if n < 1 else "iron-gear-wheel" if n < 3 else "copper-cable", 2 if n < 1 else 80 if n < 3 else 1, cap=2 if n < 1 else 100)
    cars = lambda: r.stock("cargo-wagon"); up = lambda: int(r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'locomotive','cargo-wagon'},area={{-160,70},{-30,85}}}) do n=n+1 end rcon.print(n)"))
    r.wait(lambda: cars() >= 2 or up() == 4, "two wagons", limit=40 * MIN)
    if up() == 0: r.lay(west.rolling(), "the western train")
    r.wait(lambda: up() == 4, "four cars on the track", limit=15 * MIN); r.go(5 * SEC)
    r.say("train", r.lua("local t=game.surfaces.nauvis.find_entities_filtered{type='locomotive',area={{-160,70},{-30,85}}}[1].train t.manual_mode=false rcon.print(#t.carriages..' '..(t.schedule and #t.schedule.records or 0))"))
    bay_air.ask(r, west.D_AIR + west.D_AIR2, "iron-ore", 0); w.B.job.clear(); w.B.Q.job.clear(); r.save("s22t")
if __name__ == "__main__":
    r, sp, w, g = begin21(sys.argv[1]); a = sys.argv[2]; r.agenda = []
    if a == "home": home22(r, sp, w, g); a = "grow"
    if a == "all": anew(r, sp, w, g); a = "border"
    if a == "east": east22(r, sp, w, g); a = "grow"
    if a == "border": border(r, sp, w, g); a = "grow"
    if a == "energy":
        import cells; energy(r); C, got = cells.cells(r, 3); json.dump(got, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cells.json"), "w")); r.lay(C, "circuit cells"); a = "forts"
    if a == "grow": grow(r, sp, w, g); a = "forts"
    if sys.argv[2] not in ("all", "home", "border", "grow"): more_benches(w)
    if a == "west": west_train(r, sp, w, g); a = "forts"
    if a == "forts": forts(r, sp, w, g); a = "iron"
    if a == "se": southeast(r, sp, w, g); a = "iron"
    if a == "bridge":
        laser_post(r, 172, 57, port=True); r.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',name='entity-ghost'}) do if e.ghost_name=='solar-panel' then e.destroy() end end rcon.print(1)")
        B = "big-electric-pole"; S = Sheet2(); p = S.put(B, 189, 138); q = S.put(B, 186, 161); t = S.put(B, 189, 164); S.wire(p, q); S.wire(q, t); r.lay(S, "a second pole beside (189,164)"); a = "forts"
    if a == "wells":
        import wells, sun; W_, _ = wells.draw(r); r.lay(W_, "roboports to the wells"); F, n = sun.field(r, [(96, 65, 212, 74), (20, 78, 130, 89), (60, -75, 160, -52), (-40, -30, 0, -20)], 10); r.lay(F, f"{6 * n} more panels"); a = "iron"
    if a == "iron": choose(r); s16_space.send(r, {"iron-plate": 1000}); r.save("s22c"); forts(r, sp, w, g)
    if a[:4] == "keep": keep21(r, sp, w, g, float(a[4:] or 1), "s22d")
