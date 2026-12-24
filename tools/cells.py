"""Cells drawn in Python and turned into blueprint strings: entities on tiles, wires between them.

A Cell holds entities by name; tile (x, y) is the entity's north-west tile. `page(label, origin)` gives the
blueprint with `origin` (the cell's own deployer tile) as its 0,0, so a deployer lays it X,Y tiles from itself.
"""
import base64, json, os, sys, zlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from fk.api import Catalog
CAT = Catalog.load()
VERSION = 562954248978432
N, E, S, W = 0, 4, 8, 12
OWN = {"blueprint-deployer": (1, 1), "area-scanner": (1, 1)}
RED, GREEN, ORED, OGREEN, COPPER = 1, 2, 3, 4, 5


def size(name, d=0):
    w, h = OWN.get(name) or CAT.size(name)
    return (h, w) if d in (E, W) else (w, h)


def sig(name):
    """X -> signal-X, anything longer an item."""
    if len(name) == 1 or name.startswith("signal-"):
        return {"type": "virtual", "name": name if len(name) > 1 else "signal-" + name}
    return {"type": "item", "name": name}


def section(i, values, active=True):
    f = [{"index": k + 1, **sig(n), "quality": "normal", "comparator": "=", "count": v}
         for k, (n, v) in enumerate(values.items())]
    for x in f:
        if x["type"] == "item":
            del x["type"]
    return {"index": i, "filters": f, **({} if active else {"active": False})}


class Cell:
    def __init__(self):
        self.ents, self.wires, self.taken = {}, [], {}
        self.floor = {}      # tiles to lay: (x, y) -> name

    def add(self, key, name, x, y, d=0, ghost_ok=False, **kw):
        w, h = size(name, d)
        for i in range(w):
            for j in range(h):
                c = (x + i, y + j)
                assert c not in self.taken, f"{key}: {c} is {self.taken.get(c)}"
                self.taken[c] = key
        assert key not in self.ents, key
        self.ents[key] = dict(name=name, x=x, y=y, d=d, kw=kw)
        return key

    def belt(self, key, x0, y0, x1, y1, d, name="transport-belt", **kw):
        """a straight run of belts, both ends included; keys key0, key1 ... from the first tile"""
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        n = max(abs(x1 - x0), abs(y1 - y0)) + 1
        return [self.add(f"{key}{i}", name, x0 + dx * i, y0 + dy * i, d, **kw) for i in range(n)]

    def wire(self, a, ca, b, cb):
        self.wires.append((a, ca, b, cb))

    def green(self, *keys):
        for a, b in zip(keys, keys[1:]):
            self.wire(a, GREEN, b, GREEN)

    def red(self, *keys):
        for a, b in zip(keys, keys[1:]):
            self.wire(a, RED, b, RED)

    def copper(self, *keys):
        for a, b in zip(keys, keys[1:]):
            self.wire(a, COPPER, b, COPPER)

    def merge(self, other, dx=0, dy=0, pre="", join=True):
        """another cell's things at an offset; what stands on the same tile with the same name is the same thing"""
        names = {}
        at = {(e["x"], e["y"], e["name"]): k for k, e in self.ents.items()}
        for k, e in other.ents.items():
            same = at.get((e["x"] + dx, e["y"] + dy, e["name"]))
            if same and join:
                names[k] = same
                continue
            names[k] = pre + k
            self.add(pre + k, e["name"], e["x"] + dx, e["y"] + dy, e["d"], **e["kw"])
        for a, ca, b, cb in other.wires:
            w = (names[a], ca, names[b], cb)
            if w not in self.wires and (w[2], w[3], w[0], w[1]) not in self.wires:
                self.wires.append(w)
        return self

    def page(self, label, origin=(0, 0)):
        num = {k: i + 1 for i, k in enumerate(self.ents)}
        ents = []
        for k, e in self.ents.items():
            w, h = size(e["name"], e["d"])
            o = {"entity_number": num[k], "name": e["name"],
                 "position": {"x": e["x"] - origin[0] + w / 2, "y": e["y"] - origin[1] + h / 2}}
            if e["d"]:
                o["direction"] = e["d"]
            o.update(e["kw"])
            ents.append(o)
        more = {"tiles": [{"position": {"x": x - origin[0], "y": y - origin[1]}, "name": n} for (x, y), n in self.floor.items()]} if self.floor else {}
        return {"blueprint": {**more, "item": "blueprint", "label": label, "version": VERSION,
                              "icons": [{"index": 1, "signal": {"name": "blueprint-deployer"}}],
                              "snap-to-grid": {"x": 1, "y": 1}, "absolute-snapping": True,
                              "entities": ents,
                              "wires": [[num[a], ca, num[b], cb] for a, ca, b, cb in self.wires]}}

    def bill(self):
        b = {}
        for e in self.ents.values():
            b[e["name"]] = b.get(e["name"], 0) + 1
        return b


# -- the parts of a brain ---------------------------------------------------------------------------------
def constant(values):
    return {"control_behavior": {"sections": {"sections": [section(1, values)]}}}


def scanner(x, y, w, h, m=0, probe=None, nests=False):
    """nests: look for nests only, for a box too wide to count tiles in"""
    return {"control_behavior": {"sections": {"sections": [section(1, dict(X=x, Y=y, W=w, H=h, **({'M': m} if m else {}), **({'E': 1} if nests else {}), **(dict(U=probe[0], V=probe[1]) if probe else {})), active=False)]}}}


def decider(conds, out="construction-robot", n=1, count=False):
    """conds: (signal, comparator, number or signal), all of them true together; a leading "or" starts another group"""
    c = []
    for q in conds:
        kind = "and"
        if q[0] == "or":
            kind, q = "or", q[1:]
        o = {"first_signal": sig(q[0]), "comparator": q[1], "compare_type": kind}
        if len(q) > 3:   # look at one wire only
            o["first_signal_networks"] = {"red": q[3] == "red", "green": q[3] == "green"}
        if isinstance(q[2], str):
            o["second_signal"] = sig(q[2])
        else:
            o["constant"] = q[2]
        c.append(o)
    outs = out if isinstance(out, list) else [(out, n)]
    if count:   # its own output comes back in: one more every tick while the conditions hold
        return {"control_behavior": {"decider_conditions": {"conditions": c, "outputs": [
            {"signal": sig(out), "copy_count_from_input": True}, {"signal": sig(out), "copy_count_from_input": False, "constant": 1}]}}}
    return {"control_behavior": {"decider_conditions": {"conditions": c, "outputs": [
        {"signal": sig(s), "copy_count_from_input": False, "constant": v} for s, v in outs]}}}


READ = {"control_behavior": {"circuit_read_hand_contents": True, "circuit_contents_read_mode": 1}}


def encode(o):
    return "0" + base64.b64encode(zlib.compress(json.dumps(o, separators=(",", ":")).encode(), 9)).decode()


def book(pages, label="genome"):
    return {"blueprint_book": {"item": "blueprint-book", "label": label, "active_index": 0, "version": VERSION,
                               "blueprints": [dict(p, index=i) for i, p in enumerate(pages)]}}
