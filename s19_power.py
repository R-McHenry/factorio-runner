"""Stage 19: power that lasts. The home seam is shared out, and coal comes from the north by train."""
from s17_order import *
def coal_now(r):
    power.seam_split(r); r.go(90 * SEC); r.say(power.state(r)); r.save("s19a")
def solid_now(r):
    """The pole that stands in the pipe's column moves one tile: the pipe goes under it instead."""
    r.lay(power.solid(r), "solid fuel for the boilers"); r.wait(lambda: not r.ghosts().get("chemical-plant"), "the fuel plants stand", every=10 * SEC, limit=15 * MIN); r.go(3 * MIN); r.say(power.state(r)); r.save("s19b")
def staff_now(r, sp, w, g):
    """Builders first: with one robot in the air nothing that is drawn gets built."""
    defence.staff(r); w.want = {"construction-robot": 40, "pipe-to-ground": 30, "pipe": 40, "medium-electric-pole": 20, "laser-turret": 6}; t0 = r.tick
    def ok():
        l = {k: v for k, v in bill_of_ghosts(r, -50, -60, 215, 75).items() if "turret" not in k}; r.say("ghosts", l, power.state(r)); return not l or r.tick - t0 > 40 * MIN
    def hook(): g.small(); defence.staff(r)
    w.until(ok, "house ghosts built", limit=45 * MIN, hook=hook); r.save("s19c")
if __name__ == "__main__":
    r, sp, w, g = begin17(sys.argv[1])
    if sys.argv[2] == "split": coal_now(r)
    if sys.argv[2] == "solid": solid_now(r)
    if sys.argv[2] == "staff": staff_now(r, sp, w, g)
    if sys.argv[2] == "parts":
        sp.unload(keep=("rocket", "piercing-rounds-magazine", "construction-robot")); r.go(60 * SEC); r.say(sp.trunk()); staff_now(r, sp, w, g)
    if sys.argv[2] == "east": power.seam_back(r); r.go(2 * MIN); r.say(power.state(r)); r.save("s19d")
