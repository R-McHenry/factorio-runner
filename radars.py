"""radars.py: nine radars at the ends of the net, to find copper: the home field is spent."""
from feed import *
SPOTS = [(300, -50), (280, -44), (24, -196), (30, -170), (180, 230), (176, 246), (-140, 76), (-120, 66), (150, 60)]
def radars(w):
    ps = [p for v in w.nets.values() for p in v]
    with w.stage("radars"):
        for x, y in SPOTS:
            c = sorted(((a - x) ** 2 + (b - y) ** 2, a, b) for p in ps if abs(p.x - x) + abs(p.y - y) < 70 for a in range(p.x - 4, p.x + 5) for b in range(p.y - 4, p.y + 5) if p.name.startswith("medium") and all((a + i, b + j) not in w.at and (a + i, b + j) not in w.hard for i in (-1, 0, 1) for j in (-1, 0, 1)))
            if c: w.put("radar", c[0][1], c[0][2]); print("radar", c[0][1:])
            else: print("none for", x, y)
    return w
if __name__ == "__main__": w = radars(all_feed()); w.write(only=["radars"])
