"""close-in weapons behind a flat railgun bow. words: AT THR SPD variants..."""
import sys; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/home/runner/factorio-toolkit/challenge/bench"); from rigs import *
def bow(name, at, w=40, thr=3, fill=1, close="G", side=2, extra=14, tq="legendary", mag="uranium-rounds-magazine", aim=None, gaim=("medium", "small"), raim=("medium", "big"), **hold):
    """close: a letter a row behind the railguns' hands: G guns, L lasers, W walls"""
    s = Ship(name, at, **hold); x0, x1 = -(w // 2), w - w // 2 - 1
    deep = sum({"G": 5, "L": 2, "W": 1, "R": 6}[c] for c in close); F = -(5 + 2 + 8 + deep + 1)
    s.floor(x0, F, x1, 14); k = w // 3; c = x0 + (w - 3 * k) // 2
    for i in range(k): s.rail(c + 3 * i + 1.5, F + 2.5, aim=aim)
    y = F + 8
    for c_ in close:
        for i in range(w // 2):
            X = x0 + 1 + 2 * i
            if c_ == "G" and i % 7 != 3: s.gun(X, y + 1, mag=mag, aim=gaim)
            if c_ == "L" and i % 7 != 3: s.put("laser-turret", X, y + 1, 0, "legendary", aim=["small", "medium"])
            if i % 7 == 3 and c_ in "GL": s.put("substation", X, y + 1, 0, "legendary")
        if c_ == "R":
            for i in range(w // 3):
                X = x0 + 1.5 + 3 * i
                if i % 5 != 2:
                    s.put("rocket-turret", X, y + 1.5, 0, "legendary", aim=list(raim)); s.put("bulk-inserter", X, y + 3.5, 8); s.put("steel-chest", X, y + 4.5, item="explosive-rocket")
                else: s.put("substation", X + .5, y + 2, 0, "legendary")
        y += {"G": 5, "L": 2, "W": 1, "R": 6}[c_]
    for i in range(side): s.rail(x0 + 2.5, y + 2.5 + 3 * i, W); s.rail(x1 + 1 - 2.5, y + 2.5 + 3 * i, E)
    for X in (x0 + 7, x1 - 6): s.put("substation", X, y + 2, 0, "legendary"); s.put("substation", X, 5, 0, "legendary")
    s.power(-6, 6); s.engines(thr, x0, x1, 10, fill=fill, q=tq)
    return s.data()
def know(spd=10, dmg=1, phys=7, las=7, expl=7): return {"railgun-damage-1": dmg, "railgun-shooting-speed-1": spd, "physical-projectile-damage-7": phys, "laser-weapons-damage-7": las, "stronger-explosives-7": expl}
def run(jobs, k, secs=60, step=20):
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: fly(j[0], j[1], k, secs, step), jobs): print("\n".join(r), flush=True)
if __name__ == "__main__":
    at = float(sys.argv[1]); thr = int(sys.argv[2]); k = know(int(sys.argv[3])); v = sys.argv[4:]
    ships = [bow(f"{c} d{at} t{thr}", at, thr=thr, close=c) for c in v]
    run([(b, ships[i::3]) for i, b in enumerate(("rig", "rig2", "rig3")) if ships[i::3]], k)
