"""Network, phase 2: on from the tee to the east, round the cliffs, north to the far copper."""
from railkit import *
import net1
E2, W2, XN, XS = 49, 45, 477, 473
def draw(top=-50):
    s = Sheet(); N = {}
    t = Turtle(s, 246, 25, 4); t.fwd(4); N["drop"] = layby(t); assert t.x == 308
    t.signal(); shift(t, 1, 6); t.signal(); t.fwd(4)
    J = tee(s, t.x, t.y, 4); N["tee"] = J; t = J["on"]                    # the southern district will hang here
    lane(t, XN - 13 - t.x); t.left(4); assert (t.x, t.y) == (XN, 36), t
    t.signal(); lane(t, t.y - top); N["load"] = layby(t); t.fwd(2); r = loop(t); r.signal()
    back(r, (XS, -46))
    N["depot"] = layby(r, 2, names=[DEPOT] * 2); back(r, (XS, 32)); r.signal(); r.right(4); assert (r.x, r.y) == (XN - 17, W2), r
    r.signal(); lane(r, 64); back(r, J["in_far"][:2]); r = J["back"]; back(r, (362, W2)); r.signal(); shift(r, 1, 6); assert (r.x, r.y) == (308, 21), r
    N["back"] = layby(r); back(r, (246, 21)); return s, N
if __name__ == "__main__":
    import checks
    s, N = draw(); print({k: v for k, v in N.items() if k != "tee"}, "clashes", checks.clashes(s)[:4], s.bill()); xs = [k[1] for k in s.e]; ys = [k[2] for k in s.e]; print(min(xs), max(xs), min(ys), max(ys))
