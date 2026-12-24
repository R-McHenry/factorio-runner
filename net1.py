"""Network, phase 1: the main line east of home, its west loop, a depot, the smelter's two stations, and the branch to the eastern iron.

    west loop | depot (2) | Drop ore | tee ===== (goes on east later)
              |  spare    | Load plate | branch north -> Load ore -> loop
"""
from railkit import *
E, WB = 25, 21                                     # rows of the eastbound and the westbound lane
X0 = 80
def draw():
    s = Sheet(); N = {}
    t = Turtle(s, X0, E, 4)
    n = layby(t, 2, names=[DEPOT, None]); N["depot"] = n[:1]; N["fuel"] = n[1:]; t.fwd(2)
    N["drop_ore"] = layby(t); t.fwd(2)
    xt = t.x + 30                                  # the tee is seen from the westbound lane: its branch goes north
    J = tee(s, xt, WB, 12, short_exit=True)
    assert J["in_far"][:2] == (t.x, E), (J["in_far"], t)
    w = J["on"]; w.fwd(2); N["load_plate"] = layby(w); w.fwd(4); N["depot"] = N["depot"] + layby(w, 1, names=[DEPOT]); back(w, (X0, WB)); w.signal()
    L = loop(w); assert (L.x, L.y, L.h) == (X0, E, 4), L
    b = J["branch"]; b.fwd(12); N["load_ore"] = layby(b)
    b.fwd(2); r = loop(b); r.signal(); lane(r, 64); back(r, J["in_branch"][:2])
    N["tee"] = J; N["end"] = (t.x, b.x, b.y); return s, N
if __name__ == "__main__":
    import checks
    s, N = draw(); print({k: v for k, v in N.items() if k != "tee"}); print("clashes", checks.clashes(s)[:5]); print(s.bill())
    xs = [k[1] for k in s.e]; ys = [k[2] for k in s.e]; print(min(xs), max(xs), min(ys), max(ys))
