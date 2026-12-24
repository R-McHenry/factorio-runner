"""Stage 19: power that lasts. The home seam is shared out, and coal comes from the north by train."""
from s17_order import *
def coal_now(r):
    power.seam_split(r); r.go(90 * SEC); r.say(power.state(r)); r.save("s19a")
if __name__ == "__main__":
    r, sp, w, g = begin17(sys.argv[1])
    if sys.argv[2] == "split": coal_now(r)
