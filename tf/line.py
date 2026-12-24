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
