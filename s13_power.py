"""Stage 13: the lights. The reactor had stopped on its own spent cells; they leave by a hand now, and coal steam carries the load."""
from s12_district import *
import power, defence, labs, rocket, armsblock
def relight(r, sp):
    """With the grid dead only the spider has power: it lifts a spare hand and a chest and sets them at the reactor."""
    sp.walk((-12, 2)); r.decon(-19, 11, -17, 13, ["fast-inserter"]); r.decon(-17, 18, -16, 19, ["passive-provider-chest"])
    r.wait(lambda: sp.trunk().get("passive-provider-chest", 0) and sp.trunk().get("fast-inserter", 0), "a hand and a chest", every=3 * SEC, limit=2 * MIN); sp.walk((-20, -10)); r.lay(power.spent(), "a hand for the spent cells"); sp.build([(-18, -6)]); r.go(3 * MIN); r.say(power.state(r))
def coal(r, sp, w, g):
    r.lay(power.south_row(r), "six boilers"); r.decon(5, 36, 31, 41, ["stone-furnace", "inserter", "fast-inserter", "transport-belt", "medium-electric-pole", "long-handed-inserter", "splitter", "burner-inserter"])
    w.want = {"steam-engine": 15, "boiler": 8}; w.until(lambda: r.ghosts().get("steam-turbine", 0) + r.ghosts().get("boiler", 0) == 0, "six boilers", limit=40 * MIN, hook=g.look); r.say(power.state(r))
    w.until(lambda: r.stock("steam-engine") >= 12 and r.stock("boiler") >= 8, "engines", limit=90 * MIN, hook=g.look); w.want = {}; r.lay(power.north_row(), "eight boilers more")
    w.until(lambda: r.ghosts().get("steam-engine", 0) + r.ghosts().get("boiler", 0) == 0, "eight boilers", limit=60 * MIN, hook=g.look); r.go(2 * MIN); r.say(power.state(r), wires_ok(r)); r.save("s13p")
def anew(r, w, g):
    """The hours from 21:01 played again. The first time the reactor choked on its spent cells before 22:00, two dark hours followed, settlers came close on
    every side and from 24:30 on ate home, mine and smelter faster than robots could mend. Now the lights, the labs and the arms come first."""
    r.lay(power.spent(), "a hand for the spent cells"); r.lay(defence.posts(r, defence.FIRST), "the first posts"); second_quad(r, w); flush(r); r.lay(labs.north_port(), "a port for the chemistry"); r.lay(rocket.explosives(), "explosives"); r.lay(armsblock.block(), "arms on the belts"); armsblock.on_belts()
    for f in (packs_hook, feeds, ports): S = f(); k = lost(r, S); r.lay(patch(S, k), "still to stand") if k else None
    r.say(ask_for(r, 78, -12, {"plastic-bar": 200}), ask_for(r, 29, -14, {"coal": 60, "iron-plate": 20, "sulfur": 40})); power.seam_by_day(r); r.lay(power.south_row(r), "six boilers"); labs.move(r)
    r.agenda = [t for t in LEARN if t != "rocket-silo"]; w.want = {"boiler": 6, "assembling-machine-2": 5}; w.only = True; w.until(lambda: not {"boiler", "assembling-machine-2"} & set(r.ghosts()), "boilers and arms block", limit=40 * MIN, hook=g.small); r.go(MIN); r.say(power.state(r)); no_cells(r)
    r.save("s13q"); grey(r, w, g)
def grey(r, w, g, n=135):
    """Every bench keeps one trade until the grey packs are made: changing recipes every four minutes had given 46 in an hour."""
    B = w.B; B.set(100, "grenade", 70, secs=90); B.set(101, "military-science-pack", 200, secs=90); B.set(0, "stone-wall", 140, secs=90); t0 = r.tick; r.agenda = ["rocketry"] + [t for t in LEARN if t != "rocket-silo"]
    r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study()
    while not r.known("rocketry") and r.tick - t0 < 90 * MIN:
        r.go(60 * SEC); g.small()
        if (r.tick - t0) // MIN % 5 == 0: r.say("grey packs", r.made("military-science-pack"), "grenades", r.made("grenade"), "walls", r.made("stone-wall"))
    r.say("rocketry", r.known("rocketry")); w.only = False; r.save("s13r")
def war(r, w, g):
    """Rockets; the spider then clears what lives within a hundred tiles of anything of ours, and guns go round home."""
    for q in (100, 101): w.B.set(q, "rocket", 700, secs=90)
    w.B.set(0, "electric-mining-drill", 24, secs=90); t0 = r.tick
    while g.shots() < 300 and r.tick - t0 < 60 * MIN: r.go(60 * SEC); g.small()
    r.say("rockets", g.shots()); r.save("s13s"); w.only = False; w.want = {"rocket": 700}
    g.last = -10 ** 9; g.look(True); r.lay(defence.posts(r), "posts round home"); g.posts = None
    r.decon(5, 36, 31, 41, ["stone-furnace", "inserter", "fast-inserter", "transport-belt", "medium-electric-pole", "long-handed-inserter", "splitter", "burner-inserter"])
    w.want = {"rocket": 700, "steam-engine": 15, "boiler": 8, "repair-pack": 40}; w.until(lambda: r.stock("steam-engine") >= 12 and r.stock("boiler") >= 8, "engines", limit=60 * MIN, hook=g.look); r.lay(power.north_row(), "eight boilers more")
    w.until(lambda: g.shots() >= 500 and r.ghosts()["_"] < 5, "whole again", limit=60 * MIN, hook=g.look)
    r.say(r.lua(open("lab/nests.lua").read()), power.state(r), wires_ok(r)); r.save("s13w")
def light(r, w, g):
    """More coal, and the reactor behind it: cells are asked for again, they last fifteen hours at half load."""
    r.say(ask_for(r, -16, -14, {"uranium-fuel-cell": 3})); S = power.more_coal(); r.lay(S, "thirteen drills on the coal"); w.want = {}
    w.until(lambda: r.ghosts().get("electric-mining-drill", 0) == 0, "more coal", limit=30 * MIN, hook=g.small); r.go(3 * MIN); r.say(power.state(r)); r.save("s13x")
def sorties(r, w, g):
    """Repair packs, then the nests within a hundred tiles, one after another."""
    r.agenda = ["repair-pack", "stronger-explosives-1"] + r.agenda; r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); r.wait(lambda: r.known("repair-pack"), "repair packs known", every=20 * SEC, limit=20 * MIN); w.B.job.pop(0, None)
    power.seam_back(r); w.B.set(0, "repair-pack", 60, secs=90); [w.B.set(q, "rocket", 900, secs=90) for q in (100, 101)]; r.wait(lambda: r.stock("repair-pack") >= 20, "repair packs", every=20 * SEC, limit=15 * MIN)
    g.hunt(120); r.say(r.lua(open("lab/nests.lua").read())); r.save("s13y")
def second_quad(r, w):
    """The kit's last requester chest brings the second quad back."""
    if r.stock("requester-chest") > 0: S = Sheet2(); k = quad(S, *NEWQUAD[1], machine="assembling-machine-2"); S.wire(k[0], S.tile(MP, 97, 9)); r.lay(S, "the second quad"); w.benches = [0, 100, 101]
def no_cells(r):
    r.lua("local q=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={-15.5,-13.5},radius=0.4}[1] local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end rcon.print(1)"); r.say("the last cells are kept for a dark day"); g_coal()
def flush(r):
    """Water of the old plumbing sat in the heavy oil pipes and stopped both refineries: the flush button of the pipe's window."""
    r.say("flushed", r.lua("local n=0 for _,p in pairs{{4,-25},{13,-25},{13,-24},{4,-26},{5,-26},{5,-25},{12,-25},{5,-27},{5,-33},{4,-34},{5,-34},{6,-34},{7,-34},{8,-34},{9,-34},{10,-34}} do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{position={p[1]+.5,p[2]+.5},type={'pipe','pipe-to-ground'},force='player'}) do local f=e.get_fluid(1) if f and f.name=='water' then e.clear_fluid_inside() n=n+1 end end end rcon.print(n)"))
def g_coal(): Guard.coal = True
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s11d"; r, sp, w, g = begin(a, {}); r.agenda = list(LEARN)
    if a == "s11d": anew(r, w, g); a = "s13r"
    if a == "s13q": armsblock.on_belts(); w.benches = [0, 100, 101]; grey(r, w, g); a = "s13r"
    armsblock.on_belts(); w.benches = [0, 100, 101]; g_coal()
    if a == "s13r": war(r, w, g); a = "s13w"
    if a == "s13w": light(r, w, g); a = "s13x"
    if a == "s13x": sorties(r, w, g); a = "s13y"
    if a in ("s13y", "s13z"): parts(r, sp, w, g)
