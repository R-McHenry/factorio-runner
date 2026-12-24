"""The Line: a one-way ring drawn as two parallel tracks (east on y=55, west on y=51) with a teardrop at each end, and stub
stations on its outer sides. South stubs hang off the eastbound track, north stubs off the westbound one."""
from bp import *
YE, YW = 55, 51
def main(p, x0, x1, east=True):
    """straight double track between even x0 < x1"""
    n = (x1 - x0)//2
    if east in (True, "both", "e"): p.track(x0, YE, 4, f"S{n}")
    if east in (True, "both", "w"): p.track(x1, YW, 12, f"S{n}")
def east_end(p, x):
    """teardrop from the eastbound track at even x back to the westbound one, which it meets at x+32"""
    e = p.track(x, YE, 4, "R2S7L10")
    p.signal(e[0]); p.signal(e[12])
    assert e[-1][1:] == (YW, 12), e[-1]
    p.track(e[-1][0], YW, 12, f"S{(e[-1][0]-x)//2}")
def west_end(p, x):
    e = p.track(x, YW, 12, "R2S7L10")
    p.signal(e[0]); p.signal(e[12])
    assert e[-1][1:] == (YE, 4), e[-1]
    p.track(e[-1][0], YE, 4, f"S{(x-e[-1][0])//2}")
def stub(p, c, side, name, n=15, limit=1, color=None, signals=True, prio=None):
    """a dead end at odd column c. side 's' or 'n'. Returns the platform: dict(c, y0, y1, side) where the cars stand"""
    if side == "s":
        i = p.track(c-13, YE, 4, "R4"); q = p.track(c, YE+13, 8, f"S{n}"); o = p.track(c, YE+13, 0, "R4")
        m1, m2 = (c-13, YE, 4), (c-1, YE, 4)
        yend = YE + 13 + 2*n; stop = (c-3, yend-2, 8)
    else:
        i = p.track(c+13, YW, 12, "R4"); q = p.track(c, YW-13, 0, f"S{n}"); o = p.track(c, YW-13, 8, "R4")
        m1, m2 = (c+13, YW, 12), (c+1, YW, 12)
        yend = YW - 13 - 2*n; stop = (c+1, yend, 0)
    if signals:
        p.signal(m1); p.signal(m2); p.signal(i[2]); p.signal(o[2])
    k = dict(station=name, manual_trains_limit=limit)
    if color: k["color"] = color
    p.add("train-stop", stop[0], stop[1], stop[2], **k)
    return dict(c=c, side=side, end=yend, name=name)
def cars(st):
    """y of the middle of each car of a standing 1-2-1 train, from the dead end back: loco, wagon, wagon, loco"""
    s = -1 if st["side"] == "s" else 1
    return [st["end"] + s*(4 + 7*i) for i in range(4)]
def train(p, st, item, load, unload, fuel=("coal", 20), cond=None, wagon="cargo-wagon", group=None, first=None):
    """a 1-2-1 train as ghosts, standing in stub st"""
    ys = cars(st); c = st["c"]; heads = (0.5, 0) if st["side"] == "s" else (0, 0.5)
    ids = []
    for i, y in enumerate(ys):
        loco = i in (0, 3)
        k = dict(orientation=(heads[0] if i == 0 else heads[1]) if loco else 0)
        if loco: k["items"] = [{"id": {"name": fuel[0]}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": fuel[1]}]}}]
        ids.append(p.raw("locomotive" if loco else wagon, c, y, 0, **k))
    rec = [{"station": load, "wait_conditions": cond or [{"type": "full", "compare_type": "and"}]},
           {"station": unload, "wait_conditions": [{"type": "empty", "compare_type": "and"}]}]
    p.sched.append({"locomotives": [ids[0], ids[3]], "schedule": {"records": rec, **({"group": group} if group else {})}})
# ---------------- platforms. o counts tiles out from the rail (1 hand, 2 chest, 3 hand, 4 belt), t counts tiles back from the
# dead end: front loco 1..7, wagon one 8..13, wagon two 15..20, rear loco 22..28
import ground
class Plat:
    def __init__(s, st, west):
        s.c, s.end, s.south, s.west = st["c"], st["end"], st["side"] == "s", west
        s.out, s.inn = (W, E) if west else (E, W)
        s.fwd, s.back = (S, N) if s.south else (N, S)       # fwd: toward the dead end
    def x(s, o): return s.c-1-o if s.west else s.c+o
    def y(s, t): return s.end-1-t if s.south else s.end+t
    def at(s, o, t): return s.x(o), s.y(t)
W1, W2 = (8, 9, 10, 12, 13), (15, 16, 17, 19, 20)
def fl(*n): return dict(filters=[{"index": i+1, "name": q, "quality": "normal", "comparator": "="} for i, q in enumerate(n)], use_filters=True) if n else {}
def unload(p, st, west, item=None, coal=False, hand="inserter", chest="wooden-chest", belt_from=21, belt_to=0, hand2=None):
    """wagons -> chests -> a belt that runs toward the dead end and on. With coal=True the outermost slots take coal, feed both
    locomotives, and lay coal on the belt's near lane"""
    q = Plat(st, west); f = fl(item) if item else {}
    for slots, pole in ((W1, 11), (W2, 18)):
        for t in slots:
            c = coal and t in (8, 20)
            p.ins(*q.at(1, t), q.out, hand, **(fl("coal") if c else f)); p.chest(*q.at(2, t), chest, bar=4 if c else None)
            if not c: p.ins(*q.at(3, t), q.out, hand2 or hand)
        p.add("medium-electric-pole", *q.at(2, pole))
    p.belt([q.at(4, belt_from), q.at(4, belt_to)])
    if coal:
        p.ins(*q.at(2, 7), q.fwd); p.chest(*q.at(2, 6), chest, bar=4); p.ins(*q.at(1, 6), q.inn); p.ins(*q.at(2, 5), q.fwd)
        p.belt([q.at(2, 4), q.at(3, 4)]); p.add("medium-electric-pole", *q.at(3, 6))
        p.ins(*q.at(2, 21), q.back); p.chest(*q.at(2, 22), chest, bar=4); p.ins(*q.at(1, 22), q.inn); p.add("medium-electric-pole", *q.at(3, 22))
    return q
def load(p, st, west, hand="inserter", chest="wooden-chest", belt=True, item=None, hand2=None, ends=(21, 8), toward=False):
    """a belt along the platform -> chests -> wagons. The belt runs away from the dead end (toward=False) or to it"""
    q = Plat(st, west); f = fl(item) if item else {}
    for slots, pole in ((W1, 11), (W2, 18)):
        for t in slots: p.ins(*q.at(3, t), q.inn, hand, **f); p.chest(*q.at(2, t), chest); p.ins(*q.at(1, t), q.inn, hand2 or hand)
        p.add("medium-electric-pole", *q.at(2, pole))
    return q
def check_ground(p, verbose=True):
    """pieces of a plan that would stand on water or a cliff"""
    bad = []
    for e in p.ents:
        w, h = SZ.get(e["name"], (3, 3))[:2]
        if "rail" in e["name"] and "signal" not in e["name"]: w = h = 3
        x, y = e["position"]["x"], e["position"]["y"]
        for i in range(math.floor(x-w/2), math.ceil(x+w/2)):
            for j in range(math.floor(y-h/2), math.ceil(y+h/2)):
                if ground.at(i, j) in (1, 2): bad.append((e["name"], x, y))
    if bad and verbose: print(f"  ! {p.name}: {len(bad)} cells on water or cliff", sorted(set(bad))[:5])
    return bad
def smelter(p, st, ore_belts=("w", "e"), rows=12, y0=None, furnace="stone-furnace"):
    """behind a south stub's dead end: each platform belt runs down between two columns of furnaces; plates run south on x c-10, c, c+10"""
    c, y0 = st["c"], st["end"]
    A = {"w": c-5, "e": c+5}
    if "e" in ore_belts: p.belt([(c+4, y0), (c+5, y0), (c+5, y0+1)])
    if "w" in ore_belts: p.belt([(c-5, y0), (c-5, y0+1)])
    yb = y0+2*rows+3
    for k in ore_belts:
        b = A[k]
        p.belt([(b, y0+2), (b, y0+1+2*rows)])
        for r in range(rows):
            y = y0+2+2*r
            for s_ in (-1, 1):
                d = W if s_ < 0 else E
                p.ins(b+s_, y, d); p.add(furnace, b+2 if s_ > 0 else b-3, y); p.ins(b+4*s_, y, d)
        for r in range(1, rows, 3):
            y = y0+3+2*r
            p.add("medium-electric-pole", b+(-1 if k == "w" else 1), y); p.add("medium-electric-pole", b+(4 if k == "w" else -4), y)
    return yb
