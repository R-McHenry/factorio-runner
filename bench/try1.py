"""flat bows of several widths, how fast can each go?"""
import sys; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/home/runner/factorio-toolkit/challenge/bench"); from rigs import *
def flat(name, at, w, thr, fill=1, guns=True, side=2, h=18, aim=None):
    s = Ship(name, at); x0, x1 = -(w // 2), w - w // 2 - 1; F = -h - 5
    s.floor(x0, F, x1, 14)
    k = w // 3; c = x0 + (w - 3 * k) // 2
    for i in range(k): s.rail(c + 3 * i + 1.5, F + 2.5, aim=aim)
    if guns:
        for i in range(w // 2 - 1): s.gun(x0 + 1 + 2 * i, F + 9)
    for i in range(side): s.rail(x0 + 2.5, F + 14.5 + 3 * i, W); s.rail(x1 + .5 - 2, F + 14.5 + 3 * i, E)
    s.put("substation", x0 + 6, -5, 0, "legendary"); s.put("substation", x1 - 5, -5, 0, "legendary"); s.put("substation", 7, 4, 0, "legendary"); s.put("substation", x0 + 3, F + 13, 0, "legendary"); s.put("substation", x1 - 2, F + 13, 0, "legendary"); s.put("substation", 1, F + 13, 0, "legendary")
    s.power(-6, 6); s.engines(thr, x0, x1, 10, fill=fill)
    return s.data()
if __name__ == "__main__":
    know = {"railgun-damage-1": 1, "railgun-shooting-speed-1": 5}
    jobs = [("rig", [flat("w40 d.5 thr3", .5, 40, 3), flat("w40 d.5 thr5", .5, 40, 5)]), ("rig2", [flat("w20 d.5 thr1", .5, 20, 1), flat("w20 d.5 thr2", .5, 20, 2)]), ("rig3", [flat("w40 d.98 thr2", .98, 40, 2), flat("w60 d.5 thr5", .5, 60, 5)])]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: fly(j[0], j[1], know, 60, 20), jobs): print("\n".join(r))
