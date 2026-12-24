"""Stage 13: the lights. The reactor had stopped on its own spent cells; they leave by a hand now, and coal steam carries the load."""
from s12_district import *
import power, defence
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
    """The boilers' smoke brought the south-western nest down on a home without a gun: at 25:50 it ate half of it and the spider. Played again from here."""
    r.lay(defence.posts(r), "posts round home"); w.want = {"gun-turret": 20, "piercing-rounds-magazine": 800}
    w.until(lambda: r.ghosts().get("gun-turret", 0) == 0, "posts round home", limit=40 * MIN, hook=g.look); r.save("s13g")
def war(r, w, g):
    """Settlers have come close on every side: rounds, repair packs and grey packs for harder rounds come before everything else."""
    w.want = {"repair-pack": 60, "gun-turret": 80, "piercing-rounds-magazine": 1500, "military-science-pack": 150}
    w.until(lambda: r.known("physical-projectile-damage-3") and r.stock("piercing-rounds-magazine") >= 1000 and r.stock("gun-turret") >= 72, "armed", limit=240 * MIN, hook=g.look); r.save("s13w")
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
    if a == "s13g": import labs; r.lay(labs.north_port(), "a port for the chemistry"); labs.move(r); r.go(2 * MIN); r.save("s13h"); a = "s13h"
    if a == "s13h": power.black_start(r, sp); r.go(4 * MIN); r.say(power.state(r)); r.save("s13i"); a = "s13i"
    if a == "s13i": ask_for(r, 181, -50, {p: 60 for p in ("automation-science-pack", "logistic-science-pack", "chemical-science-pack", "military-science-pack")}); g_coal(); w.benches = [0, 100, 101]; war(r, w, g); a = "s13w"
    if a == "s13w": g_coal(); w.benches = [0, 100, 101]; parts(r, sp, w, g)
