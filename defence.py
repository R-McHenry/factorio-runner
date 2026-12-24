"""defence: posts of six turrets round home, in reach of its robots, which build them and keep them in rounds."""
from mend import *
from power import taken
HOME = (-80, -120, 185, 125)
POSTS = [(-28, 62), (12, 62), (-6, 64), (-52, 44), (36, 68), (-54, 4), (18, -54), (64, -78), (100, -106), (48, -54), (-44, 60), (58, 68), (140, -104), (176, -58), (-30, -12)]
FIRST = [(-28, 62), (-44, 60), (12, 62), (36, 68), (18, -54), (-30, -12), (64, -86), (100, -108), (134, -106)]          # where the first raids came from: south-west and north
def near(no, x, y, w=8, h=6):
    """The free ground nearest to a wanted spot: a border of one tile stays open round the turrets."""
    c = sorted(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-14, 15) for dy in range(-14, 15)))
    for _, a, b in c:
        if all((i, j) not in no for i in range(a - w // 2, a + w // 2) for j in range(b - h // 2, b + h // 2)): return a, b
def posts(r, at=POSTS, n=6):
    no = taken(r, *HOME); S = Sheet2()
    for x, y in at:
        q = near(no, x, y)
        if not q: r.say("no ground for a post at", x, y); continue
        S.merge(turrets(cluster(q[0], q[1] - 1, n, 3)))
    return S
def fill(r):
    """Home turrets low on rounds ask the robots for more."""
    return rounds(r, low=7, n=15, area=HOME)
