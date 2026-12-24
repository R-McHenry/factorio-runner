"""Stage 17: the same goals as 15 and 16 in the order that holds. Builders and carriers first, the railway's flaws out, guns that need no rounds,
and only then the silo, the platform and space science. Runs from s15a (33:01), when every gun was full and no nest stood near."""
from s16_space import *
LEARN17 = ["laser-turret", "inserter-capacity-bonus-2", "worker-robots-storage-1", "production-science-pack", "utility-science-pack", "physical-projectile-damage-4", "laser-weapons-damage-1", "laser-shooting-speed-1", "electric-energy-distribution-2", "braking-force-1", "logistic-system", "mining-productivity-2", "inserter-capacity-bonus-3", "research-speed-5", "worker-robots-speed-3", "low-density-structure", "effect-transmission", "automation-3"]
def begin17(name):
    r, sp, w, g = begin15(name); r.agenda = list(LEARN17); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); g.every = 10 * MIN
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
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s15a"; r, sp, w, g = begin17(a)
    if a == "live": a = sys.argv[2]
    if a == "s15a": house(r, sp, w, g); a = "s17a"
    if a == "s17a": yard(r, sp, w, g); a = "s17b"
    if a == "s17b": grey(r, sp, w, g); a = "s17c"
    if a == "loop": loop_end(r, sp, w, g); a = "s17d"
    if a in ("s17c", "s17d"): lights(r, sp, w, g, 10)
