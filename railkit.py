"""railkit: reusable railway modules, drawn by a turtle on rail geometry measured in the game (lab/railtable.json).

Right-hand traffic, two lanes 4 apart. A heading is 16-way (0 north, 4 east, 8 south, 12 west).
A turtle stands on a rail END; every module takes a turtle and leaves it where the lane goes on.

  lane(t, n)            n tiles of track, with a block signal every BLOCK tiles
  layby(t, k)           k parallel stopping tracks beside a lane (stations, depots, fuel stops)
  loop(o)               turns a double line's outgoing lane back into its incoming one
  tee(...)              three-way junction of double lines
"""
from __future__ import annotations
import json, os, zlib, base64
from dataclasses import dataclass
HERE = os.path.dirname(os.path.abspath(__file__))
_T = {r["dir"]: r for r in json.load(open(os.path.join(HERE, "lab", "railtable.json")))}
CARS = 3                 # one locomotive, two wagons
TRAIN = CARS * 7         # tiles a standing train takes
BLOCK = 32

class Sheet:
    """Entities by (name, x, y, dir) in game positions, so a piece laid twice stands once."""
    def __init__(s): s.e = {}; s.wires = []; s.trains = []
    def put(s, name, x, y, d=0, **kw):
        k = (name, x, y, d % 16)
        s.e.setdefault(k, {}).update(kw); return k
    def merge(s, o):
        for k, v in o.e.items(): s.e.setdefault(k, {}).update(v)
        s.wires += o.wires; s.trains += o.trains; return s
    def bill(s):
        b = {}
        for (n, *_), _v in s.e.items():
            i, c = {"straight-rail": ("rail", 1), "curved-rail-a": ("rail", 3), "curved-rail-b": ("rail", 3), "half-diagonal-rail": ("rail", 2)}.get(n, (n, 1))
            b[i] = b.get(i, 0) + c
        return b
    def blueprint(s):
        ids = {k: i + 1 for i, k in enumerate(sorted(s.e))}
        ents = [dict(entity_number=ids[k], name=k[0], position={"x": k[1], "y": k[2]}, **({"direction": k[3]} if k[3] else {}), **s.e[k]) for k in sorted(s.e)]
        bp = {"item": "blueprint", "entities": ents, "version": 562949954076673}
        if s.wires: bp["wires"] = [[ids[a], ca, ids[b], cb] for a, ca, b, cb in s.wires]
        sch = [dict(locomotives=[ids[l] for l in locos], schedule=sc) for locos, sc in s.trains]
        if sch: bp["schedules"] = sch
        return bp
    def string(s): return "0" + base64.b64encode(zlib.compress(json.dumps({"blueprint": s.blueprint()}).encode(), 9)).decode()

@dataclass
class Turtle:
    s: Sheet; x: float; y: float; h: int
    def copy(t): return Turtle(t.s, t.x, t.y, t.h)
    def step(t, dh=0):
        """One piece: straight on, or a sixteenth to the left (-1) or right (+1)."""
        g = (t.h + dh) % 16
        opts = [e for e in _T[t.h]["ext"] if e["gd"] == g and "ramp" not in e["name"]]
        e = opts[0]
        t.s.put(e["name"], t.x + e["dx"], t.y + e["dy"], e["d"])
        t.x += e["gx"]; t.y += e["gy"]; t.h = g; return t
    def fwd(t, tiles):
        assert t.h % 4 == 0 and tiles % 2 == 0, (t.h, tiles)
        for _ in range(tiles // 2): t.step()
        return t
    def right(t, n=1):
        for _ in range(n): t.step(1)
        return t
    def left(t, n=1):
        for _ in range(n): t.step(-1)
        return t
    def signal(t, chain=False):
        """A signal for trains running this way, at this rail end, on their right."""
        o = _T[t.h]["out"]
        t.s.put("rail-chain-signal" if chain else "rail-signal", t.x + o[0], t.y + o[1], o[2]); return t
    def stop(t, name, **kw):
        """A stop whose train's nose stands at this rail end."""
        dx, dy = {0: (2, 1), 4: (-1, 2), 8: (-2, -1), 12: (1, -2)}[t.h]
        return t.s.put("train-stop", t.x + dx, t.y + dy, t.h, station=name, **kw)

def unit(h): return {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}[h % 16]

def lane(t, n, signals=True, block=BLOCK):
    done = 0
    while done < n:
        m = min(block, n - done); t.fwd(m); done += m
        if signals and m == block: t.signal()
    return t

def shift(t, side, rows):
    """Moves over by 4 * rows tiles sideways: a sixteenth out, half diagonals, a sixteenth back. 6 + 8 * rows tiles long."""
    t.step(side)
    for _ in range(2 * rows - 1): t.step()
    t.step(-side); return t

LAYBY = 2 * 14 + 2 * 4 + TRAIN + 1       # tiles along the lane that a layby of one track takes
def layby(t, k=1, side=1, length=TRAIN + 1, names=(), stop_kw=None):
    """k stopping tracks beside the lane, the i-th 4*(i+1) tiles off it. Returns the noses' positions [(x, y, h), ...]
    and leaves the turtle on the lane past the merge. Total length along the lane: 14+8*(k-1), length+8, the same again."""
    s = t.s; noses = []
    ramp = 6 + 8 * k; plat = length + 8 - (length % 2)
    t.signal(chain=True)
    main = t.copy()
    for i in range(k):
        b = t.copy(); shift(b, side, i + 1)
        off = ramp - (6 + 8 * (i + 1))
        b.fwd(off + 2); b.signal(); b.fwd(plat - 4)
        b.signal(chain=True); noses.append((b.x, b.y, b.h))
        if i < len(names) and names[i]: b.stop(names[i], **(stop_kw or {}))
        b.fwd(off + 2); shift(b, -side, i + 1)
    main.fwd(ramp + 2); main.signal(); main.fwd(plat - 4); main.signal(chain=True); main.fwd(ramp + 2); main.signal()
    t.x, t.y = main.x, main.y
    return noses

def back(t, other):
    """Lays straight track from t until it meets the point other."""
    dx, dy = unit(t.h); n = (other[0] - t.x) * dx + (other[1] - t.y) * dy
    assert n >= 0 and abs((other[0] - t.x) * dy) + abs((other[1] - t.y) * dx) < .01, (t, other)
    return t.fwd(int(n))
