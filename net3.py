"""Network, phase 3: the southern stub becomes a district line (chemistry by the lake, crude from the far field), and a new tee gives
the coal in the north a stop of its own. Same pieces as before; nothing new but their places."""
from railkit import *
import net2
def north():
    """A tee on the line at 430..460 and a branch north: Load steel on the way up, loop, Load coal on the way back."""
    s = Sheet(); J = tee(s, 460, net2.W2, 12); t = J["branch"]; t.fwd(2); N = {"steel": layby(t)}; t.fwd(2); r = loop(t); r.signal(); r.fwd(2); N["coal"] = layby(r)
    r.fwd(2); back(r, J["in_branch"][:2]); N["J"] = J; N["top"] = (r.x, r.y); return s, N
GONE_N = [("rail-signal", 460.5, 43.5, 4)]                          # the tee's chain signal takes its place
def south(y_turn=226, x_end=286, bays=3):
    """From the stub: Drop coal, Load (plastic), then west to the oil: Load crude, loop. On the way back north: Drop crude, a depot."""
    s = Sheet(); N = {}; J = net2.draw()[1]["tee"]; b = J["branch"]; t = Turtle(s, b.x, b.y, b.h); t.fwd(2); N["drop_coal"] = layby(t); t.fwd(2); N["load_a"] = layby(t)
    t.signal(); lane(t, y_turn - t.y); t.right(4); t.signal(); lane(t, int(t.x) - x_end); N["load_crude"] = layby(t); t.fwd(2); r = loop(t); r.signal()
    lane(r, 370 - int(r.x)); r.left(4); r.signal(); r.fwd(6); N["drop_crude"] = layby(r); r.fwd(2); N["depot"] = layby(r, bays, names=[DEPOT] * bays); back(r, J["in_branch"][:2]); return s, N
def depots(k=4, up=0):
    """The southern stub as a parking place: k bays on the way down, a loop, k bays on the way back. No power, no guns: a Depot is only a name and a limit of one.
    There must be more Depots than trains less busy stations, or an empty train rests in a Drop and the loaded one behind it waits for ever."""
    s = Sheet(); N = {}; J = net2.draw()[1]["tee"]; b = J["branch"]; t = Turtle(s, b.x, b.y, b.h); t.fwd(2); N["down"] = layby(t, k, names=[DEPOT] * k); t.fwd(2); r = loop(t); r.signal(); r.fwd(2)
    N["up"] = layby(r, up, names=[DEPOT] * up) if up else []; back(r, J["in_branch"][:2]); return s, N
def yard(stops=2):
    """The home yard: a double line south out of the western loop, with stops that empty into provider chests: what the trains bring is
    then the robots' to carry. The way out leaves the loop where it heads south, the way back joins it where it heads home."""
    s = Sheet(); N = {}; t = Turtle(s, 37, 24, 8); t.signal(chain=True); t.fwd(10); t.signal(); t.fwd(30); N["drops"] = []
    for _ in range(stops): N["drops"] += layby(t); t.fwd(2)
    N["depot"] = layby(t, 2, names=[DEPOT] * 2); t.fwd(2); r = loop(t); r.signal(); lane(r, int(r.y) - 52, block=48); r.signal(chain=True); r.right(2); r.step(); r.right(1); r.step(); assert (r.x, r.y, r.h) == (55, 36, 3), r     # the loop's own node
    return s, N
if __name__ == "__main__":
    import checks
    for f in (north, south, yard):
        s, N = f(); xs = [k[1] for k in s.e]; ys = [k[2] for k in s.e]; print(f.__name__, {k: v for k, v in N.items() if k != "J"}, "clash", checks.clashes(s)[:4], min(xs), max(xs), min(ys), max(ys), s.bill())
