"""Stage 17: the same goals as 15 and 16 in the order that holds. Builders and carriers first, the railway's flaws out, guns that need no rounds,
and only then the silo, the platform and space science. Runs from s15a (33:01), when every gun was full and no nest stood near."""
from s16_space import *
LEARN17 = ["laser-turret", "inserter-capacity-bonus-2", "worker-robots-storage-1", "electric-energy-distribution-2", "inserter-capacity-bonus-3", "logistic-system", "mining-productivity-2", "braking-force-1", "effect-transmission", "automation-3", "low-density-structure", "braking-force-2", "space-platform-thruster"]
def begin17(name):
    r, sp, w, g = begin15(name); r.agenda = list(LEARN17); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); g.every = 10 * MIN; Workshop.RAW = Workshop.RAW - {"piercing-rounds-magazine"}
    if name != "s15a": g.sheets["depots"] = depot_yard; g.road = g.road + ROAD_D; g.sites += [(375, 100), (375, 160)]
    return r, sp, w, g
def house(r, sp, w, g):
    """Home first: the builders out of the trunk and into the air, hangars, the battery plant; the steel and plastic bays, the chain signal, the depots' limit."""
    sp.crew_in(); sp.walk((455, 40), (120, 24), (14, 4)); defence.hangar(r, sp); hangar2(r); battery(r); sulfur(r); short_exit(r); steel_home(r)
    w.want = {"passive-provider-chest": 14, "train-stop": 10}; w.until(lambda: r.stock("passive-provider-chest") >= 12, "chests for the bay", limit=30 * MIN, hook=g.small); plastic_bay(r); limits(r); smelter_posts(r); r.save("s17a")
def yard(r, sp, w, g): parking(r, sp, w, g); limits(r); fleet(r, g, 6); r.save("s17b")
def loop_end(r, sp, w, g):
    """A nest has settled on the end of the depot loop: struck, then the last rails are laid."""
    g.pause.clear(); g.heal(); t = r.tick
    for q in sorted(g.around(375, 185, 45), key=lambda p: p[1])[:1]: g.strike(q)
    S = depot_yard(); r.lay(patch(S, lost(r, S)), "the loop") if lost(r, S) else None; asked_ = bill_of_ghosts(r, 340, 60, 400, 240); r.say("to lay", asked_)
    if asked_: crew(r, sp); sp.load(dict(asked_), limit=6 * MIN); sp.walk((404, 60)); sp.build([(375, y) for y in (150, 165, 180, 192, 203)] + [(388, y) for y in (200, 185, 170)]); sp.crew_in(); sp.walk((14, 4))
    r.say("ghosts left", bill_of_ghosts(r, 340, 60, 400, 240)); r.save("s17e")
def grey(r, sp, w, g, tech="laser-turret", n=160):
    w.want = {"military-science-pack": n, "repair-pack": 60, "construction-robot": 8, "logistic-robot": 8}; w.until(lambda: r.known(tech), "learnt " + tech, limit=120 * MIN, hook=g.look); r.save("s17c")
def lights(r, sp, w, g, stop=0):
    """Six lasers a post as the batteries come; carriers and builders from the same batteries. The guard makes its rounds meanwhile."""
    todo = [p for p in LASERS if not r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name={{'laser-turret'}},position={{{p[0]},{p[1]}}},radius=16}})") != "0"]; r.say("posts to light", todo)
    w.want = {"laser-turret": 12, "medium-electric-pole": 20, "construction-robot": 6, "logistic-robot": 6, "repair-pack": 40, "rocket": 600}; t0 = r.tick
    while len(todo) > stop and r.tick - t0 < 400 * MIN:
        g.look(); w.step(); r.study()
        if r.stock("laser-turret") >= 6:
            laser_post(r, *todo.pop(0)); r.save("s17d")
        r.go(30 * SEC)
    r.say("ok: posts lit, left", todo)
SOUTH = (92, 34)
def south(r, sp, w, g):
    """The spider guards the south until lasers stand there; the batteries come from two plants."""
    battery2(r); red_tap(r); r.lay(stands(r), "four big stands"); w.B.set(101, "piercing-rounds-magazine", 1200, secs=60); r.say("guns ask", rounds(r, low=7, n=15, area=defence.HOME)); sentry(r, sp, g, at=SOUTH); hook = minder(r, sp, w, g, look=lambda: watch(r, sp, g, SOUTH)); w.want = {"laser-turret": 12, "medium-electric-pole": 16, "construction-robot": 6, "logistic-robot": 4}; t0 = r.tick
    w.until(lambda: lit(r) >= 10, "ten posts lit", limit=120 * MIN, hook=hook); r.save("s17s")
STANDS = [(92, 40), (118, 46), (72, 52), (8, 62), (100, -108)]          # 60..140 in the south was open: that way every raid reached the quad at 91,10
def stands(r, at=STANDS, n=24):
    """Two dozen guns side by side. Posts of six fell one after another to a wave of fifty: only what stands together shoots together."""
    no = power.taken(r, -80, -125, 185, 125); S = Sheet2()
    for x, y in at:
        q = defence.near(no, x, y, w=18, h=8)
        if not q: r.say("no ground for a stand at", x, y); continue
        T = turrets(cluster(q[0], q[1] - 3, n, 8)); S.merge(T); no |= {c for k in T.e for c in tiles(*k)}
    return S
def lit(r): return sum(r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='laser-turret',position={{{p[0]},{p[1]}}},radius=16}})") != "0" for p in LASERS)
def watch(r, sp, g, at):
    g.small(); g.tubes()
    if sp.hp() < 1400 or g.rockets() < 120 and r.stock("rocket") > 200: g.heal(2500, limit=4 * MIN); sentry(r, sp, g, at=at)
SHELF = {"pipe": 20, "pipe-to-ground": 6, "gun-turret": 20, "rocket": 200, "piercing-rounds-magazine": 200, "laser-turret": 6, "medium-electric-pole": 12, "construction-robot": 4, "logistic-robot": 8, "transport-belt": 60, "repair-pack": 40, "military-science-pack": 60}
def minder(r, sp, w, g, look=None):
    """What goes on beside every stage: the guard's rounds, and a new laser post whenever six are in store."""
    def hook():
        (look or g.look)(); defence.staff(r)
        if r.stock("laser-turret") >= 6:
            for p in LASERS:
                if r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='laser-turret',position={{{p[0]},{p[1]}}},radius=16}}+game.surfaces.nauvis.count_entities_filtered{{name='entity-ghost',ghost_name='laser-turret',position={{{p[0]},{p[1]}}},radius=16}})") == "0": laser_post(r, *p); break
    return hook
def rocket_site(r, sp, w, g):
    """The silo on the single bench, then the pad and the starter pack."""
    import rocket; hook = minder(r, sp, w, g)
    w.benches = [101]; w.want = {**SHELF, "pipe": 110}; w.until(lambda: r.stock("steel-plate") >= 1300 and r.stock("processing-unit") >= 200 and r.stock("pipe") >= 100, "what the silo needs", limit=200 * MIN, hook=hook)
    w.B.set(0, "rocket-silo", 1, secs=1); w.until(lambda: r.stock("rocket-silo") > 0, "a rocket silo", limit=180 * MIN, hook=hook); r.lay(rocket.silo(), "the rocket silo"); w.benches = w.benches if len(w.benches) > 2 else [0, 101]; frames(r); r.save("s17f")
def starter(r, sp, w, g):
    hook = minder(r, sp, w, g); w.want = {"space-platform-starter-pack": 1, "cargo-landing-pad": 1, **SHELF}
    w.until(lambda: r.stock("cargo-landing-pad") > 0 and r.stock("space-platform-starter-pack") > 0, "pad and starter pack", limit=300 * MIN, hook=hook); pad(r); w.until(lambda: crafted(r), "the first rocket", limit=300 * MIN, hook=hook); found(r); r.go(60 * SEC); r.save("s17g")
def ship(r, sp, w, g, start=0):
    hook = minder(r, sp, w, g)
    if start == 0 and hub(r)["_"] == 0: ring(r)
    for i, load in list(enumerate(LOADS))[start:]:
        need = Counter()
        for l in LOADS[i:]: need.update({k: n for k, n in l.items() if k != "iron-plate"})
        def ok():
            have = r.js("local o={_=1} for n,x in pairs(game.forces.player.recipes) do if x.enabled then o[n]=1 end end return o"); w.want = {**{k: n for k, n in need.items() if k in have}, **SHELF}; w.first = {k: n for l in LOADS[i:] for k, n in l.items() if k in have and k != "iron-plate"}; w.first["space-platform-foundation"] = need["space-platform-foundation"]; return crafted(r) and all(r.stock(k) >= n for k, n in load.items())
        if all(hub(r).get(k, 0) + 2 >= n for k, n in load.items()) and False: continue
        w.until(ok, f"load {i + 1} and its rocket", limit=400 * MIN, hook=hook); send(r, load); r.go(90 * SEC); rules(r); r.say("hub", hub(r)); r.save(f"s17h{i}")
    w.first = {}
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s15a"; r, sp, w, g = begin17(a)
    if a == "live": a = sys.argv[2]; g.sheets["depots"] = depot_yard
    if a == "s15a": house(r, sp, w, g); a = "s17a"
    if a == "s17a": yard(r, sp, w, g); a = "s17b"
    if a == "s17b": grey(r, sp, w, g); a = "s17c"
    if a == "loop": loop_end(r, sp, w, g); a = "s17d"
    if a == "s17d": south(r, sp, w, g); loop_end(r, sp, w, g); a = "s17e"
    if a in ("s17c",): lights(r, sp, w, g, 10); a = "s17e"
    if a == "s17e": fleet(r, g, 7); rocket_site(r, sp, w, g); a = "s17f"
    if a == "s17f": starter(r, sp, w, g); a = "s17g"
    if a.startswith("s17g") or a.startswith("s17h"): ship(r, sp, w, g, int(a[4:]) + 1 if a[3] == "h" else 0)
