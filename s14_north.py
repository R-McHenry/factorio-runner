"""Stage 14: the northern district (town4.py): two Loads on one branch, coal and steel, three more trains, and a Drop for the steel at home."""
from s13_power import *
import town4
# quad 0 fell with its requester chest at 28:20; no more of those can be made before space science: one quad and one bench are left
LEARN14 = ["advanced-material-processing-2", "rocket-silo", "stronger-explosives-1", "mining-productivity-1", "logistic-robotics", "worker-robots-speed-2", "stronger-explosives-2", "physical-projectile-damage-3", "uranium-mining", "research-speed-3", "laser", "research-speed-4"]
ROAD14 = [(462, 40), (446, 40), (446, 20), (457, 4), (457, -14), (432, 6), (432, -14), (446, -34), (446, -58), (462, -36), (462, -58), (440, -76), (430, -80), (430, -100), (425, -112), (425, -132), (412, -146), (396, -148), (382, -148), (480, -66), (494, -72), (494, -88), (508, -84), (508, -66), (524, -76), (540, -76)]
def begin14(name):
    r, sp, w, g = begin(name, {}); armsblock.on_belts(); w.benches = [0, 101]; g_coal(); r.agenda = list(LEARN14); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study()
    g.sites += [(380, -147), (425, -120), (430, -60), (450, -40), (530, -75)]; return r, sp, w, g
def parts14(r, sp, w, g):
    need = Counter(bill(town4.district()[0])); need.update({"locomotive": 3, "cargo-wagon": 6, "gun-turret": 24, "piercing-rounds-magazine": 240}); w.want = {**need, "rocket": 600, "repair-pack": 60}; r.say("the northern district wants", dict(need))
    w.until(lambda: r.known("advanced-material-processing-2") and not {k for k, n in need.items() if r.stock(k) < n}, "parts for the north", limit=200 * MIN, hook=g.look); r.save("s14a")
def lay14(r, sp, w, g):
    """The spider walks the way first, so that the ground is seen; then it carries everything in two loads."""
    S, N = town4.district(); g.hunt(40); sp.walk((120, 24), (440, 40), (447, 0), (447, -60), (430, -100), (400, -147), (447, -70), (500, -75), (540, -75), (475, -40), (450, 40)); sp.walk((14, 4))
    r.decon(449, 46, 450, 47, ["big-electric-pole"]) if 0 else None
    r.lay(S, "the northern district"); need = Counter({k: v for k, v in bill_of_ghosts(r, 360, -200, 570, 60).items()}); r.say("ghosts", dict(need)); need["construction-robot"] = 25
    w.want = {}; crew(r, sp); sp.load({k: min(v, r.stock(k)) if k != "construction-robot" else 20 for k, v in need.items()}, limit=15 * MIN); sp.build(ROAD14)
    r.say("left", bill_of_ghosts(r, 360, -200, 570, 60)); r.save("s14b")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s13z3"; r, sp, w, g = begin14(a)
    if a == "s13z3": parts14(r, sp, w, g); a = "s14a"
    if a == "s14a": lay14(r, sp, w, g)
