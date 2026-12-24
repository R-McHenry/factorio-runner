"""Build where it fits. Site("s04") knows what stands and what the ground is; fit() gives the free place nearest to where a thing is wanted."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
from fk.api import *
from grow import CAT, P, KIT, cells, rect
class Site:
    def __init__(self, step, trees=True):
        l = read_layout(P(f"out/{step}.fkp")); g = read_terrain(P("ground12.txt" if int(step.strip("s")) >= 11 else "ground.txt"))
        self.taken = cells(l) | KIT | set(g.blocking()) | set(g.cliffs); self.trees = set(g.trees) | {tuple(c) for v in g.rocks.values() for c in v}
        self.ore = {k: {tuple(c): n for c, n in v.items()} for k, v in g.resources.items()}; self.oils = set(self.ore.get("crude-oil", {}))
        self.allore = set().union(*(set(v) for v in self.ore.values()))
        self.ports = [l.xy(e) for e in l.entities.values() if e.name == "roboport"]
    def free(self, x, y, b, m, ore_ok):
        c = rect(x + b[0] - m, y + b[1] - m, x + b[2] + m, y + b[3] + m)
        inner = rect(x + b[0], y + b[1], x + b[2], y + b[3])
        return not (c & self.taken) and not (inner & self.trees) and (ore_ok or not (inner & self.allore)) and all(any(px - 53 <= a < px + 53 and py - 53 <= q < py + 53 for px, py in self.ports) for a, q in ((x, y),))
    def fit(self, box, near, m=1, ore_ok=False, r=90, take=True, net=False):
        nx, ny = near
        for x, y in sorted(rect(nx - r, ny - r, nx + r, ny + r), key=lambda c: abs(c[0] - nx) + abs(c[1] - ny)):
            if self.free(x, y, box, m, ore_ok) and (not net or any(px - 24 <= x < px + 24 and py - 24 <= y < py + 24 for px, py in self.ports)):
                if take: self.taken |= rect(x + box[0], y + box[1], x + box[2], y + box[3])
                return x, y
        raise SystemExit(f"no room for {box} near {near}")
    def mine(self, name, ore, k, near, flip=False, r=70, least=22):
        """k pairs of drills over a belt row (or column, flip); every drill has at least `least` ore cells of the 25 it reaches."""
        nx, ny = near; o = self.ore[ore]
        def drills(x, y): return [((x + 3 * i, y - 2) if not flip else (x - 2, y + 3 * i), (x + 3 * i, y + 2) if not flip else (x + 2, y + 3 * i)) for i in range(k)]
        for x, y in sorted(rect(nx - r, ny - r, nx + r, ny + r), key=lambda c: abs(c[0] - nx) + abs(c[1] - ny)):
            b = (-1, -3, 3 * k - 2, 3) if not flip else (-3, -1, 3, 3 * k - 2)
            if not self.free(x, y, b, 0, True): continue
            ds = drills(x, y)
            if any(sum((a, q) in o for a in range(c[0] - 2, c[0] + 3) for q in range(c[1] - 2, c[1] + 3)) < least for p in ds for c in p): continue
            self.taken |= rect(x + b[0], y + b[1], x + b[2], y + b[3]); out, names = [], []
            for i, (a, c) in enumerate(ds):
                ra, rc = (", rot 2", "") if not flip else (", rot 1", ", rot 3")
                out += [f"{name}{2*i} = Drill<item={ore}> @({a[0]}, {a[1]}{ra})", f"{name}{2*i+1} = Drill<item={ore}> @({c[0]}, {c[1]}{rc})"]; names += [f"{name}{2*i}.out", f"{name}{2*i+1}.out"]
            print("\n".join(out)); return ", ".join(names)
        raise SystemExit(f"no {ore} for {k} pairs near {near}")
    def stack(self, n, near, turn=0, cell="smelt", m=1):
        """Place of a Stack of n furnace cells: its origin, for `rot turn`."""
        w = 2 if cell == "smelt" else 3; b0 = {"smelt": (-1, -3, 0, 2), "asm": (-1, -3, 1, 3), "lab": (-1, -4, 1, 4)}[cell]
        b = (b0[0], b0[1], b0[2] + w * (n - 1), b0[3])
        for _ in range(turn): b = (-b[3], b[0], -b[1], b[2])
        return self.fit(b, near, m)
    def am(self, near, m=1): return self.fit((-1, -1, 1, 1), near, m)
    def knot(self, near, m=1): return self.fit((-4, -4, 4, 4), near, m, net=True)
