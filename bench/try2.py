"""the same bow, slower and slower, along the way"""
from try1 import *
know = {"railgun-damage-1": 1, "railgun-shooting-speed-1": 5}
def pair(at, fills): return [flat(f"w40 d{at} fill{f}", at, 40, 2, fill=f) for f in fills]
jobs = [("rig", pair(.02, (1, .5, .2))), ("rig2", pair(.2, (.5, .2, .1))), ("rig3", pair(.5, (.2, .1, .05)))]
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(lambda j: fly(j[0], j[1], know, 80, 20), jobs): print("\n".join(r))
