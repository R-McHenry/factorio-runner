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
def guard_home(r, w, g):
    """The boilers' smoke brought the south-western nest down on a home without a gun: at 25:50 it ate half of it and the spider. Played again
    from here, with guns round home, the coal seam on the boilers, the labs by the packs, and rockets for the spider."""
    power.seam_by_day(r); r.lay(defence.posts(r), "posts round home"); r.lay(labs.north_port(), "a port for the chemistry"); r.lay(rocket.explosives(), "explosives"); r.lay(armsblock.block(), "arms on the belts"); armsblock.on_belts()
    r.say(ask_for(r, 29, -14, {"coal": 60, "iron-plate": 20, "sulfur": 40})); labs.move(r)
    r.agenda = ["rocketry"] + [t for t in LEARN]; w.want = {"gun-turret": 24, "piercing-rounds-magazine": 500, "military-science-pack": 120}
    r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.agenda = list(LEARN); r.study()
    w.until(lambda: r.ghosts().get("gun-turret", 0) == 0, "posts round home", limit=40 * MIN, hook=g.look); r.save("s13g")
def war(r, w, g):
    """Grey packs, rocketry, rockets; the guard then clears what lives within a hundred tiles of anything of ours."""
    w.want = {"military-science-pack": 120, "repair-pack": 40}; w.until(lambda: r.known("rocketry"), "rocketry", limit=180 * MIN, hook=g.look); r.save("s13r")
    w.want = {"rocket": 600, "gun-turret": 20, "piercing-rounds-magazine": 400, "repair-pack": 40}; w.until(lambda: g.shots() >= 500, "rockets", limit=90 * MIN); r.save("s13s"); g.last = -10 ** 9; g.look(True); r.say(r.lua(open("lab/nests.lua").read())); r.save("s13w")
def second_quad(r, w):
    """The kit's last requester chest brings the second quad back."""
    if r.stock("requester-chest") > 0: S = Sheet2(); k = quad(S, *NEWQUAD[1], machine="assembling-machine-2"); S.wire(k[0], S.tile(MP, 97, 9)); r.lay(S, "the second quad"); w.benches = [0, 100, 101]
    r.lua("local q=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={-15.5,-13.5},radius=0.4}[1] local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end rcon.print(1)"); r.say("the last cells are kept for a dark day"); g_coal()
def flush(r):
    """Water of the old plumbing sat in the heavy oil pipes and stopped both refineries: the flush button of the pipe's window."""
    r.say("flushed", r.lua("local n=0 for _,p in pairs{{4,-25},{13,-25},{13,-24},{4,-26},{5,-26},{5,-25},{12,-25},{5,-27},{5,-33},{4,-34},{5,-34},{6,-34},{7,-34},{8,-34},{9,-34},{10,-34}} do for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{position={p[1]+.5,p[2]+.5},type={'pipe','pipe-to-ground'},force='player'}) do local f=e.get_fluid(1) if f and f.name=='water' then e.clear_fluid_inside() n=n+1 end end end rcon.print(n)"))
def g_coal(): Guard.coal = True
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s12p"; r, sp, w, g = begin(a, {})
    r.agenda = list(LEARN)
    if a == "s12p": coal(r, sp, w, g); a = "s13p"
    if a == "s13p": second_quad(r, w); flush(r); guard_home(r, w, g); a = "s13g"
    if a != "s13p": armsblock.on_belts(); g_coal(); w.benches = [0, 100, 101]
    if a in ("s13g", "s13r"): war(r, w, g); a = "s13w"
    if a == "s13w": parts(r, sp, w, g)
