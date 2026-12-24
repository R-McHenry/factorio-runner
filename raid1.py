"""raid1.py: four clumps within range of the six spawners south of the oil field, to end the raids that took it (39 h)."""
from fuel3 import *
from defence import guard2
def raid1(w): g = guard2(w, "raid1", [(188, 264), (198, 266), (207, 263), (215, 259)]); print(g[::4]); return w
def all_raid1(): return raid1(all_fuel3())
if __name__ == "__main__": w = all_raid1(); w.write(only=["raid1"])
