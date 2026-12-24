"""Stage 19: power that lasts. The home seam is shared out, and coal comes from the north by train."""
from s17_order import *
def coal_now(r):
    power.seam_split(r); r.go(90 * SEC); r.say(power.state(r)); r.save("s19a")
def solid_now(r):
    """The pole that stands in the pipe's column moves one tile: the pipe goes under it instead."""
    r.lay(power.solid(r), "solid fuel for the boilers"); r.wait(lambda: not r.ghosts().get("chemical-plant"), "the fuel plants stand", every=10 * SEC, limit=15 * MIN); r.go(3 * MIN); r.say(power.state(r)); r.save("s19b")
if __name__ == "__main__":
    r, sp, w, g = begin17(sys.argv[1])
    if sys.argv[2] == "split": coal_now(r)
    if sys.argv[2] == "solid": solid_now(r)
